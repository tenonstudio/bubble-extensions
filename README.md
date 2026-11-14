# Bubble Extensions

Community-maintained native extensions for [Bubble](https://tenonstudio.github.io/apps/bubble/).

> **Warning**
> Extensions run local code with the permissions they declare. Review every extension before installing it. Never install extensions from an untrusted source, and never share passwords, tokens, or cookies in an extension package.

## Status

This repository is a curated collection, not a marketplace. Every contribution is reviewed before it is merged. Bubble itself is closed source; this repository only contains extension packages and their documentation.

## Layout

```text
extensions/
├── text/          # case conversion, lines, encoding, Markdown
├── web/           # URL and web-adjacent helpers
├── developer/     # JSON and developer utilities
└── productivity/  # counting and everyday helpers
schema/            # BubbleExtension.json JSON Schema
docs/              # authoring and installation notes
Scripts/           # local validation
```

Each extension is a `.bubbleext` directory containing a `BubbleExtension.json`, an optional `main.js`, and a short `README.md`.

## Install

1. Install [Bubble](https://tenonstudio.github.io/apps/bubble/).
2. Open **Actions** in Bubble settings.
3. Choose **Install…**, then select an extension folder such as `extensions/text/case-converter.bubbleext`.
4. Alternatively, drag the `.bubbleext` folder onto Bubble.

Extensions can be enabled, disabled, reordered, and configured from the Actions page.

## Included extensions

| Extension | Actions |
| --- | --- |
| [Case Converter](extensions/text/case-converter.bubbleext/README.md) | UPPERCASE, lowercase, Title Case |
| [Slugify](extensions/text/slugify.bubbleext/README.md) | Turn text into a URL slug |
| [Line Tools](extensions/text/line-tools.bubbleext/README.md) | Sort, deduplicate, reverse lines |
| [Base64](extensions/text/base64.bubbleext/README.md) | Encode and decode UTF-8 Base64 |
| [Markdown Tools](extensions/text/markdown-tools.bubbleext/README.md) | Blockquote, fenced code block, bullet list |
| [URL Codec](extensions/web/url-codec.bubbleext/README.md) | URL encode and decode |
| [JSON Pretty](extensions/developer/json-pretty.bubbleext/README.md) | Pretty-print JSON |
| [Word Count](extensions/productivity/word-count.bubbleext/README.md) | Show word and character counts |

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md) before opening a pull request.

## License

Repository documentation and extension packages are released under the MIT license unless a package says otherwise. See [LICENSE](LICENSE).
