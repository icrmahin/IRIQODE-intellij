# IRIQODE for JetBrains IDEs

A neutral-black dark theme for IntelliJ IDEA and other IntelliJ Platform-based IDEs.

IRIQODE follows the current VS Code 0.3.0 workbench palette: editor `#121111`, activity/base `#131211`, panels `#141414`, and elevated controls `#181818`. UI text uses `#FCFCFC`; borders use neutral white-blended gray. The existing spectral syntax palette is preserved.

## Visual system

| UI layer | Color | Syntax role | Color |
| --- | --- | --- | --- |
| Editor / gutter | `#121111` | Coral | `#FF806B` |
| Main toolbar | `#131211` | Pink | `#E995B9` |
| Panels / tool-window headers | `#141414` | Violet | `#C18BDF` |
| Elevated controls / tool windows | `#181818` | Indigo | `#9294F5` |
| UI foreground | `#FCFCFC` | Blue / Cyan | `#73AFFF` / `#64D3DB` |
| UI border | `#FCFCFC3D` | Selection foreground | `#FCFCFC` |
| Editor selection | `#302F2C` | Popup / list selection | `#2A2926` |
| UI hover | `#292825` | | |

The editor scheme explicitly pins both `TEXT` and `DEFAULT_TEXT` to `#121111` with `#FCFCFC` foreground. Its exported color values use JetBrains' unprefixed RGB/RGBA XML format. Popup, menu, list, tree, table, selection, caret-row, indent-guide and gutter colors are independently defined. Syntax attributes are preserved unchanged.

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

The theme descriptor maps the VS Code IRIQODE surface palette across the IDE shell, active and inactive tool-window headers, tool-window stripes/buttons, toolbar widgets, tabs, panels and status bar, using UI keys verified against the target IntelliJ Platform metadata. It links the editor color scheme. The editor scheme sets the code canvas, classic and New UI gutters, documentation/completion popup surface, syntax, caret, and selection colors. Both active and inactive chrome use the neutral-black IRIQODE layers instead of falling back to Darcula blue-gray surfaces.

## Scope

This repository contains only the JetBrains implementation. The original VS Code repository is not modified.

## Status

Dark 0.3.0 palette port. CI targets Android Studio 2026.2.3.6 (IntelliJ Platform 262.10968.63), rejects unverified UI keys, validates the editor scheme, builds the plugin, and checks the packaged resources. Final appearance still requires visual confirmation inside Android Studio.
