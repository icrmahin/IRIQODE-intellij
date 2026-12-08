# IRIQODE for Android Studio

A single dark-only Android Studio theme using the exact IRIQODE VS Code neutral-black workbench palette, original spectral syntax colors, and full-color IRIQODE file/folder icons.

- **Workbench:** editor `#121111`, main chrome `#131211`, panels `#141414`, elevated controls `#181818`, neutral text `#FCFCFC`.
- **Project view:** the native IRIQODE full-color file icons and purpose-coloured folder icons, including open-folder variants.
- **Syntax:** the original IRIQODE mappings remain unchanged.

The [IRIQODE VS Code implementation](https://github.com/icrmahin/IRIQODE) remains the visual source of truth. The original SVGs are loaded from the pinned `vendor/iriqode-icons` submodule and bundled into this plugin. File-color overlays are neutralized to prevent inherited Darcula olive/khaki project-row tints.

## Build

Requirements: JDK 21+, Gradle 9.9.1+, Python 3.

```bash
git submodule update --init --recursive
python scripts/prepare_icons.py
python scripts/validate.py
gradle clean buildPlugin
python scripts/validate_package.py
```

CI targets Android Studio `2026.2.3.6` / IntelliJ Platform `262.10968.63`. The package validator verifies the single dark theme, editor scheme, providers and every referenced SVG inside the plugin JAR.

## Install

1. Uninstall the previous IRIQODE plugin and restart Android Studio.
2. Install `IRIQODE-intellij-0.1.0.zip` via **Settings → Plugins → Gear → Install Plugin from Disk…**
3. Restart Android Studio.
4. Select **IRIQODE** under **Settings → Appearance & Behavior → Appearance → Theme**.

The full-color file and folder icons are provided by this plugin; no separate icon theme is required. Plugin version remains `0.1.0`.
