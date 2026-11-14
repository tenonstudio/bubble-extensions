# Writing a Bubble extension

A Bubble extension is a directory ending in `.bubbleext`:

```text
MyExtension.bubbleext/
├── BubbleExtension.json
├── main.js
└── README.md
```

## Minimal manifest

```json
{
  "manifestVersion": 1,
  "apiVersion": 1,
  "id": "com.example.bubble.my-extension",
  "name": "My Extension",
  "version": "1.0.0",
  "description": "What this extension does.",
  "author": { "name": "Your Name" },
  "icon": "textformat",
  "minBubbleVersion": "0.3.0",
  "permissions": ["clipboard.write"],
  "actions": [
    {
      "id": "transform",
      "title": "Transform",
      "input": ["text"],
      "run": { "type": "javascript", "entry": "main.js", "function": "transform" },
      "output": "paste"
    }
  ]
}
```

## JavaScript entry

```js
function transform({ input, options, context, bubble }) {
  return input.text.toUpperCase();
}

module.exports = { transform };
```

`input.text` is the selected text. Return a string to have Bubble handle it according to the action's `output`:

- `paste` — replace the selection
- `copy` — put the result on the clipboard
- `show` — display a HUD
- `none` — no automatic output

See the [manifest schema](../schema/bubble-extension.schema.json) and the Bubble extension specification for the full action, option, and permission surface.

## Validation

```bash
Scripts/validate.py
```
