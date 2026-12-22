"""Create a reproducible Typora 2 archive using only validated files."""
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from validate import ROOT, THEME, validate


def package():
    version, files = validate()
    output = ROOT / "dist" / f"vue-{version}.typora-theme"
    output.parent.mkdir(exist_ok=True)
    temp = output.with_suffix(".tmp")
    with ZipFile(temp, "w") as archive:
        for path in files:
            entry = ZipInfo(path.relative_to(THEME.parent).as_posix())
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, path.read_bytes(), compress_type=ZIP_DEFLATED)
    with ZipFile(temp) as archive:
        corrupt = archive.testzip()
        if corrupt:
            raise ValueError(f"Corrupt file: {corrupt}")
    temp.replace(output)
    print(output)


if __name__ == "__main__":
    package()
