"""Check Vue's theme schema, palette references and package resources offline."""
import json
from collections import Counter
import re
import tomllib
from pathlib import Path

from jsonschema import Draft7Validator

ROOT = Path(__file__).resolve().parents[1]
THEME = ROOT / "themes/vue"
SCHEMA = Path(__file__).with_name("theme-1.json")


def validate():
    files = set()

    def resource(name):
        path = THEME / name
        if Path(name).is_absolute() or path != path.resolve():
            raise ValueError(f"Expected a local theme path: {name}")
        if not path.is_relative_to(THEME) or not path.is_file():
            raise ValueError(f"Missing or external theme file: {name}")
        files.add(path)
        return path

    config = tomllib.loads(resource("theme.toml").read_text("utf-8"))
    schema = json.loads(SCHEMA.read_text("utf-8"))
    Draft7Validator(schema).validate(config)
    if config.get("color-scheme") != "auto":
        raise ValueError("Expected a single automatic light/dark theme")
    if not re.fullmatch(r"\d+\.\d+\.\d+", config["version"]):
        raise ValueError("Expected a numeric major.minor.patch version")

    variables = config["vars"]
    common = {k: v for k, v in variables.items() if k not in ("light", "dark")}
    for mode in ("light", "dark"):
        palette = common | variables[mode]
        for ref in re.findall(r"\$([\w-]+)", json.dumps(
                [palette, config["elements"], config["chrome"][mode]])):
            if ref not in palette:
                raise ValueError(f"Undefined {mode} variable: ${ref}")

        syntax = json.loads(resource(config["syntax"][mode]).read_text("utf-8"))
        if syntax["type"] != mode or not syntax["tokenColors"]:
            raise ValueError(f"Invalid {mode} syntax theme")
        if syntax["colors"]["editor.foreground"] != palette["code-text"]:
            raise ValueError(f"Code foreground mismatch in {mode}")
        if syntax["colors"]["editor.background"] != palette["code-bg"]:
            raise ValueError(f"Code background mismatch in {mode}")
        for rule in syntax["tokenColors"]:
            if not rule["scope"] or not re.fullmatch(
                    r"#[0-9A-Fa-f]{6}", rule["settings"]["foreground"]):
                raise ValueError(f"Invalid {mode} token: {rule}")

    # Check the original subset coverage even if a file and its declaration
    # are both accidentally removed.
    expected = Counter({("Roboto Mono", 400): 7, ("Source Sans Pro", 300): 7,
                        ("Source Sans Pro", 400): 7, ("Source Sans Pro", 600): 7})
    faces = Counter((f["family"], f["weight"]) for f in config["fonts"])
    if faces != expected:
        raise ValueError(f"Unexpected font family/weight coverage: {faces}")
    fonts = set()
    for face in config["fonts"]:
        path = resource(face["src"])
        if path in fonts or path.read_bytes()[:4] != b"wOF2":
            raise ValueError(f"Duplicate or invalid WOFF2: {path}")
        fonts.add(path)
    if fonts != set((THEME / "fonts").rglob("*.woff2")) or not fonts:
        raise ValueError("Font declarations do not match bundled files")

    css = resource(config["css"]).read_text("utf-8")
    if re.search(r"@import|url\s*\(|#write\b|\.CodeMirror", css, re.I):
        raise ValueError("Unexpected CSS dependency or legacy selector")
    for name in ("LICENSE", "fonts/source-sans-pro/OFL.txt",
                 "fonts/roboto-mono/NOTICE.txt"):
        resource(name)
    print(f"Vue {config['version']} OK (light + dark, {len(fonts)} fonts)")
    return config["version"], sorted(files)


if __name__ == "__main__":
    validate()
