# Bubble 扩展仓库

[Bubble](https://tenonstudio.github.io/apps/bubble/) 的社区原生扩展集合。

> **警告**
> 扩展会以声明的权限在本机执行代码。安装前请先阅读扩展内容。不要安装来源不明的扩展，也不要在扩展中填写密码、token 或 cookie。

## 状态

这是一个经过审核的扩展集合，不是应用商店。每个扩展合并前都会经过检查。Bubble App 本身闭源；本仓库只包含扩展包和文档。

## 目录

```text
extensions/
├── text/          文本大小写、行处理、编码、Markdown
├── web/           URL 与网页辅助
├── developer/     JSON 与开发工具
└── productivity/  计数与日常工具
schema/            BubbleExtension.json JSON Schema
docs/              扩展编写与安装说明
Scripts/           本地校验脚本
```

每个扩展是一个 `.bubbleext` 目录，包含 `BubbleExtension.json`、可选的 `main.js` 和简短的 `README.md`。

## 安装

1. 安装 [Bubble](https://tenonstudio.github.io/apps/bubble/)。
2. 打开 Bubble 设置中的 **操作** 页。
3. 点击 **安装…**，选择类似 `extensions/text/case-converter.bubbleext` 的扩展目录。
4. 也可以把 `.bubbleext` 目录直接拖到 Bubble 上。

扩展可以在操作页启用、停用、排序和配置。

## 包含的扩展

| 扩展 | 操作 |
| --- | --- |
| [大小写转换](extensions/text/case-converter.bubbleext/README.md) | 大写、小写、标题格式 |
| [Slugify](extensions/text/slugify.bubbleext/README.md) | 把文本转换为 URL slug |
| [行工具](extensions/text/line-tools.bubbleext/README.md) | 排序、去重、反转行 |
| [Base64](extensions/text/base64.bubbleext/README.md) | UTF-8 Base64 编码和解码 |
| [Markdown 工具](extensions/text/markdown-tools.bubbleext/README.md) | 引用、代码块、无序列表 |
| [URL 编码](extensions/web/url-codec.bubbleext/README.md) | URL 编码和解码 |
| [JSON 美化](extensions/developer/json-pretty.bubbleext/README.md) | 格式化 JSON |
| [字数统计](extensions/productivity/word-count.bubbleext/README.md) | 显示字数和字符数 |

## 贡献

提交 PR 前请阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 和 [SECURITY.md](SECURITY.md)。

## 许可证

除扩展内另有说明外，文档和扩展包采用 MIT 许可证。见 [LICENSE](LICENSE)。
