# Contributing

## Rules

- One extension per pull request.
- Every package must include `BubbleExtension.json`, the entry file referenced by every JavaScript action, and a short `README.md`.
- Use a stable reverse-domain ID: `com.tenonstudio.bubble.<name>` or your own domain.
- Request only the permissions the extension actually needs. Text transformations should normally need only `clipboard.write`.
- No `sudo`, password prompts, telemetry, analytics, or hidden network callbacks.
- No destructive defaults. Do not delete files, change system security, or install software without an explicit warning and confirmation.
- Do not include personal data, API keys, cookies, or absolute paths to your home directory.
- Explain what the extension changes and how to undo it in its README.
- Prefer small, auditable JavaScript over bundled dependencies.

## Package layout

```text
extensions/<category>/<name>.bubbleext/
├── BubbleExtension.json
├── main.js              # required for JavaScript actions
└── README.md
```

## Before opening a pull request

```bash
Scripts/validate.py
```

The validator checks the manifest, package layout, action IDs, and JavaScript syntax. It does not execute third-party code.

## Review

A maintainer will inspect the manifest and source, test the extension in a disposable macOS account where possible, and either merge it or request changes. Extensions that need Accessibility, Automation, Shell, or network access receive additional scrutiny.
