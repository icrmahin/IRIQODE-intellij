# IRIQODE for JetBrains IDEs

A spectral dark theme for IntelliJ IDEA and other IntelliJ Platform-based IDEs.

IRIQODE carries the same visual system as the original [VS Code theme](https://github.com/icrmahin/IRIQODE): a deep near-black foundation, restrained charcoal surfaces, and expressive syntax colors spanning coral, rose, violet, indigo, blue, and cyan.

## Visual system

| Foundation | Spectrum |
| --- | --- |
| Editor: `#090B10` | Coral: `#FF806B` |
| Base surface: `#11151D` | Pink: `#E995B9` |
| Elevated surface: `#171C26` | Violet: `#C18BDF` |
| Borders: `#252936` | Indigo: `#9294F5` |
| Foreground: `#E8EAF0` | Blue: `#73AFFF` · Cyan: `#64D3DB` |

The UI stays neutral. Syntax color carries semantic meaning.

## Development

Requirements: JDK 21+ and Gradle 8.13+.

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

Initial scaffold. Descriptor and editor scheme are implemented; visual validation in a running JetBrains IDE is still required before release.
