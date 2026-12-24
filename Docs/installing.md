# Installing an extension

1. Download or clone this repository.
2. Open Bubble → **Actions**.
3. Click **Install…** and select a `.bubbleext` directory.
4. Review the extension, enable the actions you want, and configure any options.

A `.bubbleext` is a directory, not a single file. If you received a `.bubbleextz` archive, Bubble can install it directly.

## Permissions

Bubble asks for the permissions declared in `BubbleExtension.json`. A text transformation that writes results back to the selection normally needs only:

```json
"permissions": ["clipboard.write"]
```

Do not grant Shell, Automation, or network access to an extension you have not reviewed.
