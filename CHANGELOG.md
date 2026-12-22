# Changelog / 更新记录

## 2.0.0 — Unreleased / 尚未发布

### 中文

- **项目来源**　[Zzhanp](https://github.com/Zzhanp) 基于 [blinkfox/typora-vue-theme](https://github.com/blinkfox/typora-vue-theme) 的 Fork 完成 Typora 2 迁移，沿用 [MamoruDS/typora-vue-dark-theme](https://github.com/MamoruDS/typora-vue-dark-theme) 的深色设计。
- **兼容性**　此版本面向 Typora 2。Typora 1.x 用户请继续使用 [master 分支](https://github.com/Zzhanp/typora-vue-theme-v2/tree/master)。详见[升级说明](README_CN.md#从-typora-1x-升级)。
- **外观**　Vue 和 Vue Dark 合并为一个主题。正文、侧栏与代码高亮支持自动、浅色、深色三种外观设置。
- **排版**　使用原生主题配置重新实现标题层级、绿色引用竖线、隔行表格和橙色行内代码。保留 28 个本地字体分片及授权说明。
- **代码高亮**　从 CodeMirror 样式迁移至两套 TextMate 配色。不同语言对代码片段的分类可能与旧版略有差异。
- **安装**　支持直接打开 `.typora-theme` 文件或复制完整主题目录。新增离线校验和打包脚本。

### English

- **Origins** — [Zzhanp](https://github.com/Zzhanp) ported this fork of [blinkfox/typora-vue-theme](https://github.com/blinkfox/typora-vue-theme) to Typora 2, retaining the dark design from [MamoruDS/typora-vue-dark-theme](https://github.com/MamoruDS/typora-vue-dark-theme).
- **Compatibility** — This version targets Typora 2. Keep using [master](https://github.com/Zzhanp/typora-vue-theme-v2/tree/master) for Typora 1.x. See the [upgrade guide](README.md#upgrade-from-typora-1x).
- **Appearance** — Vue and Vue Dark now share one theme. Auto, Light and Dark apply to the document, sidebar and syntax highlighting.
- **Typography** — Native theme settings recreate heading levels, green quote bars, striped tables and orange inline code. All 28 local font subsets ship with licence information.
- **Syntax** — Two TextMate palettes replace the CodeMirror rules. Token colours can differ from the original in some languages.
- **Installation** — Open the `.typora-theme` package or copy the full theme folder. Offline validation and packaging scripts are included.
