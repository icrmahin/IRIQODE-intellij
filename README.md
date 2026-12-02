# IRIQODE for JetBrains IDEs

A neutral-black dark theme for IntelliJ IDEA and other IntelliJ Platform-based IDEs.

IRIQODE follows the current VS Code 0.3.0 workbench palette: editor `#121111`, activity/base `#131211`, panels `#141414`, and elevated controls `#181818`. UI text uses `#FCFCFC`; borders use neutral white-blended gray. The existing spectral syntax palette is preserved.

## Visual system

| Foundation | Spectrum |
| --- | --- |
| Editor | `#121111` | Coral | `#FF806B` |
| Base / activity | `#131211` | Pink | `#E995B9` |
| Panels / tabs | `#141414` | Violet | `#C18BDF` |
| Elevated UI | `#181818` | Indigo | `#9294F5` |
| Borders | `#494848` | Blue · Cyan | `#73AFFF` · `#64D3DB` |
| UI foreground | `#FCFCFC` | | |

The editor scheme explicitly pins both `TEXT` and `DEFAULT_TEXT` to `#121111` with `#FCFCFC` foreground. Popup, menu, list, tree, table, selection, caret-row and gutter colors are independently defined. Syntax colors are unchanged.

## Development

Requirements: JDK 21+ and Gradle 9.0+.

```bash
gradle buildPlugin
gradle runIde
```

The packaged plugin ZIP is written to `build/distributions/`.

## Install locally

1. Build with `gradle buildPlugin`.
2. Open **Settings → Plugins** in IntelliJ IDEA.
3. Select the gear menu → **Install Plugin from Disk…**.
4. Choose the ZIP from `build/distributions/`.
5. Select **IRIQODE** under **Settings → Appearance & Behavior → Appearance**.

## Project structure

```text
src/main/resources/
├── META-INF/plugin.xml
├── IRIQODE.theme.json
└── IRIQODE.xml
```

The theme descriptor defines the UI palette and links the editor color scheme. The editor scheme provides syntax and caret/selection colors.

## Scope

This repository contains only the JetBrains implementation. The original VS Code repository is not modified.

## Status

Dark 0.3.0 palette port implemented. Descriptor validation and plugin packaging run in CI; final appearance still needs a visual check inside the target JetBrains IDE.
