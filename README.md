# IRIQODE for Android Studio

A dual-variant JetBrains theme port of the IRIQODE VS Code theme.

- **IRIQODE Dark** — layered neutral-black workbench, original spectral syntax palette.
- **IRIQODE Light** — soft neutral-light workbench based on the existing IRIQODE VS Code Light palette, same syntax mappings.

The [IRIQODE VS Code implementation](https://github.com/icrmahin/IRIQODE) is the visual source of truth.

Dark base: editor `#121111`, chrome `#131211`, panels `#141414`, elevated controls `#181818`, text `#FCFCFC`.

Light base: editor `#E9E8E2`, chrome `#E0DFD9`, panels `#E2E1DB`, sidebar `#E1E0DA`, controls `#F0EFEA`, text `#292925`.

Both theme JSON files use named-color aliases and `icons.ColorPalette`. Each theme links its own XML color scheme; both are registered using `com.intellij.bundledColorScheme`.

The bundled editor schemes explicitly define IntelliJ's `DEFAULT_*` syntax attributes instead of relying on Darcula/Default fallbacks. They cover the shared editor tokens plus Java, Kotlin, XML, HTML and CSS highlighting, and include matching run-console ANSI colors, diff/VCS marks, caret, selection, gutter, indent guides and diagnostics. The Flutter-specific `DART_CONSTRUCTOR` attribute is explicitly mapped to IRIQODE class teal. Dark and light variants keep the same IRIQODE syntax palette while using their own source-derived workbench and terminal colors.

## Resources

```text
src/main/resources/
├── META-INF/plugin.xml
├── themes/IRIQODE Dark.theme.json
├── themes/IRIQODE Light.theme.json
├── colors/IRIQODE Dark.xml
└── colors/IRIQODE Light.xml
```

## Build and test

Requirements: JDK 21+ and Gradle 9.0+.

```bash
gradle clean buildPlugin
python scripts/validate.py
python scripts/validate_package.py
```

CI targets Android Studio `2026.2.3.6` / IntelliJ Platform `262.10968.63`. It checks supported UI keys, canonical IRIQODE palette membership, aliases, theme/scheme registrations, editor canvases, required IntelliJ syntax tokens, console/root color options, dark/light syntax parity and ZIP contents.

## Install

1. Uninstall the previous IRIQODE plugin and restart Android Studio.
2. Install the new ZIP using **Settings → Plugins → Gear → Install Plugin from Disk…**.
3. Restart Android Studio.
4. Open **Settings → Appearance & Behavior → Appearance → Theme** and select **IRIQODE Dark** or **IRIQODE Light**.
5. If the editor colors do not switch with the theme, select the corresponding entry under **Settings → Editor → Color Scheme**.

Minimum build `262`. Plugin version remains `0.1.0`.
