# Vue for Typora 2

[中文](README_CN.md) · [Changelog](CHANGELOG.md) · [Sample document](examples/preview.md) · [Typora 1.x](https://github.com/Zzhanp/typora-vue-theme-v2/tree/master)

This project is a fork of [blinkfox/typora-vue-theme](https://github.com/blinkfox/typora-vue-theme). [Zzhanp](https://github.com/Zzhanp) ported the theme to Typora 2’s native theme format and added automatic light and dark mode switching.

Vue keeps the green links, quote bars and orange inline code of the classic Vue documentation. Select **Vue** once and the document, sidebar and syntax highlighting follow Typora’s appearance.

## Install

Choose either option in Typora 2. Neither requires Python.

- **Package** — Open `vue-2.0.0.typora-theme` in Typora and confirm installation.
- **Source** — Choose **Settings → View → Open Folder**. Find or create `Themes` there and copy the entire [themes/vue](themes/vue) folder into it. Check that `Themes/vue/theme.toml` exists alongside the bundled fonts and syntax files.

Select **Vue** in **Settings → View**. Set Appearance to Auto to follow the system, or choose Light or Dark. Switch appearance with the [sample document](examples/preview.md) open to check the tables, quotes and code blocks.

## Upgrade from Typora 1.x

| Previous choice | Typora 2 settings |
| --- | --- |
| Vue | Vue with Light appearance |
| Vue Dark | Vue with Dark appearance |
| Follow the system | Vue with Auto appearance |

Your Markdown files need no conversion. Keep `vue.css`, `vue-dark.css` and `vue/` for Typora 1.x. If the destination already contains a folder named `vue`, back it up and replace it as a unit to avoid mixing versions.

Port personal CSS with the [Typora migration guide](https://docs.typora.io/extensions/themes#converting-a-typora-1-theme). If the font, size, line spacing or column width looks unexpected, check your overrides in **Settings → View**. They take precedence over theme defaults.

## Develop and package

Run from the repository root with Python 3.11 or newer. On Windows activate the environment with `.venv\Scripts\activate`.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r scripts/requirements.txt
python scripts/validate.py
python scripts/test_release.py
python scripts/package.py
```

Packaging validates the configuration, palette references, fonts and syntax files before writing `dist/vue-2.0.0.typora-theme`. The validator uses a local snapshot of the [official schema](https://docs.typora.io/schema/theme-1.json) and works offline after dependency installation.

- Edit [theme.toml](themes/vue/theme.toml) for typography, light and dark palettes, window colours and font declarations. Switch back to Typora to reload a local theme.
- Keep [theme.css](themes/vue/theme.css) for decorative rules. Typora measures block geometry for long documents.
- The [syntax files](themes/vue/syntax) map the original CodeMirror colours to TextMate scopes. Token colours may vary by language.
- Before release, check appearance switching, long documents, mixed CJK text and code, and HTML, PDF and Word exports. Word omits the supplemental CSS.

## GitHub Actions and releases

The [workflow](.github/workflows/release.yml) validates the theme, runs regression tests and builds a package on branch pushes and pull requests. On a fork, check that workflows are enabled in the **Actions** tab.

Before releasing, update the version in `themes/vue/theme.toml`, the installation instructions and the [changelog](CHANGELOG.md). Commit and push to `feat_v2`. Once CI passes, tag that same commit. For example, to publish 2.0.0, run the following commands.

```sh
git tag v2.0.0
git push origin v2.0.0
```

Pushing a tag starting with `v` reruns the checks. The tag must match the theme version exactly. On success, the workflow creates a [GitHub Release](https://github.com/Zzhanp/typora-vue-theme-v2/releases) with the tested package attached. Branch pushes never publish releases.

## Credits and licences

- [blinkfox/typora-vue-theme](https://github.com/blinkfox/typora-vue-theme) — Original Vue theme design and implementation
- [MamoruDS/typora-vue-dark-theme](https://github.com/MamoruDS/typora-vue-dark-theme) — Dark theme design
- [Zzhanp](https://github.com/Zzhanp) — Typora 2 port, automatic appearance switching and packaging tools

The project uses [Apache 2.0](LICENSE). Bundled [Source Sans Pro](themes/vue/fonts/source-sans-pro/OFL.txt) and [Roboto Mono](themes/vue/fonts/roboto-mono/NOTICE.txt) retain their respective licences. Ubuntu and Fira Code are used only when available locally.
