# Vue · Typora 2 主题

[English](README.md) · [更新记录](CHANGELOG.md) · [示例文档](examples/preview.md) · [Typora 1.x 版本](https://github.com/Zzhanp/typora-vue-theme-v2/tree/master)

本项目 Fork 自 [blinkfox/typora-vue-theme](https://github.com/blinkfox/typora-vue-theme)。[Zzhanp](https://github.com/Zzhanp) 将原主题迁移到 Typora 2 的原生主题架构，并加入自动明暗切换。

Vue 保留了经典 Vue 文档的绿色链接、引用竖线和橙色行内代码。选择一次 **Vue**，正文、侧栏和代码高亮就会随 Typora 外观一起切换。

## 安装

使用 Typora 2，任选一种方式安装。普通用户无需安装 Python。

- **安装包**　用 Typora 打开 `vue-2.0.0.typora-theme`，确认安装。
- **从源码安装**　在 Typora 中选择「设置 → 视图 → 打开文件夹」。在打开的目录中找到或新建 `Themes`，把本仓库的整个 [themes/vue](themes/vue) 文件夹复制进去。最终路径应为 `Themes/vue/theme.toml`，字体和语法高亮文件也要一起保留。

在「设置 → 视图」中选择 **Vue**。外观设为「自动」时跟随系统，也可以固定为浅色或深色。打开[示例文档](examples/preview.md)，切换外观，检查表格、引用和代码块。

## 从 Typora 1.x 升级

| 原来的选择 | Typora 2 中的设置 |
| --- | --- |
| Vue | 主题选 Vue，外观选浅色 |
| Vue Dark | 主题选 Vue，外观选深色 |
| 随系统切换 | 主题选 Vue，外观选自动 |

Markdown 文件无需转换。保留旧版的 `vue.css`、`vue-dark.css` 和 `vue/`，以便继续在 Typora 1.x 中使用。若目标目录已有同名文件夹，先备份，再整体替换，避免混用两代资源。

旧版自定义 CSS 需要按 [Typora 迁移指南](https://docs.typora.io/extensions/themes#converting-a-typora-1-theme) 重新适配。若字体、字号、行高或正文宽度与预期不同，先检查「设置 → 视图」里的个人设置。它们优先于主题默认值。

## 开发与打包

使用 Python 3.11 或更高版本。在仓库根目录运行以下命令。Windows 下可将激活命令换成 `.venv\Scripts\activate`。

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r scripts/requirements.txt
python scripts/validate.py
python scripts/test_release.py
python scripts/package.py
```

打包前会自动校验配置、配色引用、字体和语法高亮资源，生成 `dist/vue-2.0.0.typora-theme`。脚本使用随仓库保存的 [官方 Schema](https://docs.typora.io/schema/theme-1.json) 快照，安装依赖后可以离线运行。

- [theme.toml](themes/vue/theme.toml) 管理排版、明暗配色、界面和字体。装入本地主题目录后，切回 Typora 可重新加载。
- [theme.css](themes/vue/theme.css) 仅补充链接和高亮装饰。长文档布局交给 Typora 管理。
- [syntax](themes/vue/syntax) 包含两份 TextMate 配色。旧版 CodeMirror 规则按语义迁移，不同语言的着色可能略有差异。
- 发布前在 Typora 中检查明暗切换、长文档滚动、中文与代码混排、HTML、PDF 和 Word 导出。Word 不应用补充 CSS。

## GitHub Actions 与发布

[工作流](.github/workflows/release.yml) 在分支推送和拉取请求时校验主题、运行回归测试并打包。首次使用 Fork 时，先在 GitHub 的 **Actions** 页面确认工作流已启用。

发布前更新 `themes/vue/theme.toml` 中的版本号、安装说明和 [CHANGELOG](CHANGELOG.md)，提交并推送到 `feat_v2`。确认该提交的 CI 通过后，从同一提交创建并推送标签。例如，发布 2.0.0 时执行以下命令。

```sh
git tag v2.0.0
git push origin v2.0.0
```

推送以 `v` 开头的标签会重新运行检查。标签必须与主题版本完全匹配。检查通过后，工作流自动创建 [GitHub Release](https://github.com/Zzhanp/typora-vue-theme-v2/releases)，并附上本次构建的安装包。普通分支推送不会发布。

## 来源与许可

- [blinkfox/typora-vue-theme](https://github.com/blinkfox/typora-vue-theme) — 原版 Vue 主题设计与实现
- [MamoruDS/typora-vue-dark-theme](https://github.com/MamoruDS/typora-vue-dark-theme) — 深色主题设计
- [Zzhanp](https://github.com/Zzhanp) — Typora 2 适配、自动明暗切换与打包工具

项目采用 [Apache 2.0](LICENSE)。内置的 [Source Sans Pro](themes/vue/fonts/source-sans-pro/OFL.txt) 和 [Roboto Mono](themes/vue/fonts/roboto-mono/NOTICE.txt) 保留原字体授权。Ubuntu 和 Fira Code 仅在本机已安装时使用。
