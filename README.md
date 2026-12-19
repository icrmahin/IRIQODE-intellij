# IRIQODE for IntelliJ-based IDEs

IRIQODE is a dark-only IDE theme built around a neutral-black workbench, the original IRIQODE spectral syntax palette, and full-color IRIQODE file and folder icons.

## Included

- **Workbench:** editor `#121111`, main chrome `#131211`, panels `#141414`, elevated controls `#181818`, neutral text `#FCFCFC`.
- **Editor:** the original IRIQODE syntax color scheme.
- **Project view:** full-color IRIQODE file icons and purpose-colored folder icons.
- **One theme:** a single dark theme named **IRIQODE**.

The [IRIQODE VS Code implementation](https://github.com/icrmahin/IRIQODE) is the visual source of truth. Original SVG artwork is loaded from the pinned `vendor/iriqode-icons` Git submodule and bundled into this plugin.

## Compatibility

The current build targets Android Studio `2026.2.3.6` / IntelliJ Platform build `262` and declares `sinceBuild=262`. Compatibility with other IDE products and versions must be verified before release.

## Build from source

Requirements:

- JDK 21 or newer
- Gradle (the project wrapper will be added before the first public release)
- Python 3
- Git with submodule support

Clone the repository and initialize its icon source:

```bash
git clone --recurse-submodules https://github.com/icrmahin/IRIQODE-intellij.git
cd IRIQODE-intellij
python scripts/prepare_icons.py
python scripts/validate.py
gradle clean buildPlugin
python scripts/validate_package.py
```

On Windows, use `py` instead of `python` if that is how Python is registered. If needed, set the Gradle property `-PpythonExecutable=py`.

## Install a local build

1. Build the plugin with `buildPlugin`.
2. Locate the ZIP in `build/distributions/`.
3. In the target IDE, open **Settings → Plugins → Gear → Install Plugin from Disk…**.
4. Select the ZIP and restart the IDE.
5. Select **IRIQODE** under **Settings → Appearance & Behavior → Appearance → Theme**.

The bundled file and folder icons are provided by this plugin; no separate icon theme is required.

## Marketplace status

This repository is being prepared for JetBrains Marketplace publication. A successful local build, package validation, Plugin Verifier run, signing, and Marketplace review are required before publication. Do not treat this source repository as a published Marketplace release.

## License

IRIQODE is proprietary. The included [LICENSE](LICENSE) grants authorized users permission to install and use an unmodified copy, while restricting modification, redistribution, republication, sublicensing, and resale without prior written permission from the copyright holder.

For permissions: **icrmahin@gmail.com**.

## Source

- Theme source: [IRIQODE for VS Code](https://github.com/icrmahin/IRIQODE)
- Author: [icrmahin](https://github.com/icrmahin)
