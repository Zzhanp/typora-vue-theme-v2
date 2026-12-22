"""Exercise the release scripts on a disposable copy of the theme."""
import shutil
import tempfile
import tomllib
import unittest
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

import package
import validate


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.theme = self.root / "themes/vue"
        shutil.copytree(validate.THEME, self.theme)
        self.config = self.theme / "theme.toml"
        self.enterContext(patch.object(validate, "THEME", self.theme))
        self.enterContext(patch.multiple(package, THEME=self.theme, ROOT=self.root))

    def test_reproducible_installable_layout(self):
        package.package()
        path, = (self.root / "dist").glob("*.typora-theme")
        first = path.read_bytes()
        package.package()
        self.assertEqual(first, path.read_bytes())
        with ZipFile(path) as archive:
            self.assertIn("vue/theme.toml", archive.namelist())
            expected = {p.relative_to(self.theme.parent).as_posix(): p.read_bytes()
                        for p in self.theme.rglob("*")
                        if p.is_file() and p.name != ".DS_Store"}
            self.assertCountEqual(archive.namelist(), expected.keys())
            for name, data in expected.items():
                self.assertEqual(archive.read(name), data)

    def test_missing_font_and_declaration(self):
        text = self.config.read_text("utf-8")
        self.config.write_text(text.rsplit("[[fonts]]", 1)[0], "utf-8")
        last = tomllib.loads(text)["fonts"][-1]
        (self.theme / last["src"]).unlink()
        with self.assertRaisesRegex(ValueError, "coverage"):
            validate.validate()

    def test_bad_input_does_not_replace_package(self):
        package.package()
        path, = (self.root / "dist").glob("*.typora-theme")
        first = path.read_bytes()
        text = self.config.read_text("utf-8")
        for old, new in [("$quote-fg", "$missing"),
                         ("syntax/vue-dark.json", "../external.json"),
                         ('color-scheme = "auto"', 'color-scheme = "dark"')]:
            with self.subTest(value=new):
                self.config.write_text(text.replace(old, new), "utf-8")
                with self.assertRaises(ValueError):
                    package.package()
                self.assertEqual(path.read_bytes(), first)


if __name__ == "__main__":
    unittest.main()
