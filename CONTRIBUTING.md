# Contributing

## Before submitting changes

Run the descriptor validation:

```bash
python scripts/validate.py
```

Build the plugin:

```bash
gradle buildPlugin
```

For UI changes, also run the development IDE and inspect the theme:

```bash
gradle runIde
```

Keep the UI surfaces neutral and preserve the IRIQODE syntax color roles. Do not change the original VS Code theme as part of this repository.
