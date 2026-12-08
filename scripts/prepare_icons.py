#!/usr/bin/env python3
"""Prepare the pinned IRIQODE SVG source for the Android Studio plugin."""
from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VENDOR = ROOT / "vendor" / "iriqode-icons"
MANIFEST = VENDOR / "themes" / "nacre-file-icons.json"
SOURCE_ICONS = VENDOR / "icons"
OUTPUT = ROOT / "src" / "main" / "resources" / "icons"

def fail(message: str) -> None:
    raise SystemExit("ERROR: " + message)

def rename_identifier(value: str) -> str:
    return re.sub(r"nacre", "iriqode", value, flags=re.IGNORECASE)

def css_channel(value: str) -> float:
    value = value.strip()
    return float(value[:-1]) / 100.0 if value.endswith("%") else float(value)

def decode_srgb(value: float) -> float:
    return value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4

def encode_srgb(value: float) -> int:
    value = max(0.0, min(1.0, value))
    encoded = value * 12.92 if value <= 0.0031308 else 1.055 * (value ** (1.0 / 2.4)) - 0.055
    return max(0, min(255, round(encoded * 255)))

P3_PATTERN = re.compile(
    r"color\(\s*display-p3\s+([+-]?(?:\d*\.)?\d+%?)\s+"
    r"([+-]?(?:\d*\.)?\d+%?)\s+([+-]?(?:\d*\.)?\d+%?)"
    r"(?:\s*/\s*([+-]?(?:\d*\.)?\d+%?))?\s*\)",
    re.IGNORECASE,
)

def normalize_display_p3(svg: str) -> str:
    def convert(match: re.Match[str]) -> str:
        r, g, b = (decode_srgb(css_channel(match.group(i))) for i in (1, 2, 3))
        x = 0.4865709486482162 * r + 0.26566769316909306 * g + 0.1982172852343625 * b
        y = 0.2289745640697488 * r + 0.6917385218365064 * g + 0.079286914093745 * b
        z = 0.04511338185890264 * g + 1.043944368900976 * b
        sr = 3.2409699419045226 * x - 1.537383177570094 * y - 0.498610760293 * z
        sg = -0.96924363628087 * x + 1.87596750150772 * y + 0.041555057407 * z
        sb = 0.05563007969699366 * x - 0.20397695888897 * y + 1.0569715142428786 * z
        result = "#" + "".join(f"{encode_srgb(value):02X}" for value in (sr, sg, sb))
        if match.group(4) is not None:
            alpha = max(0.0, min(1.0, css_channel(match.group(4))))
            if alpha < 1.0:
                result += f"{round(alpha * 255):02X}"
        return result
    return P3_PATTERN.sub(convert, svg)

def rename_svg_tree(directory: Path) -> None:
    entries = sorted((path for path in directory.rglob("*") if path.is_file()),
                     key=lambda path: len(path.parts), reverse=True)
    for source in entries:
        target = source
        name = rename_identifier(source.name)
        if name != source.name:
            target = source.with_name(name)
            source.rename(target)
        if target.suffix.lower() == ".svg":
            text = target.read_text(encoding="utf-8")
            target.write_text(normalize_display_p3(rename_identifier(text)), encoding="utf-8")

FOLDER_PURPOSE_COLORS = [
    (re.compile(r"(^|[_\-.])(components|widgets|fragments|ui)([_\-.]|$)"), "#A251CF"),
    (re.compile(r"(^|[_\-.])(test|tests|jest|cypress|playwright|coverage|spec)([_\-.]|$)"), "#AE6311"),
    (re.compile(r"(^|[_\-.])(docs|documentation|storybook|wiki)([_\-.]|$)"), "#D53479"),
    (re.compile(r"(^|[_\-.])(asset|assets|image|images|media|font|fonts|svg|static|public)([_\-.]|$)"), "#208289"),
    (re.compile(r"(^|[_\-.])(config|configs|setting|settings|env|vscode|idea|webpack|babel|eslint|prettier|lint)([_\-.]|$)"), "#6164F1"),
    (re.compile(r"(^|[_\-.])(database|db|data|sql|prisma|migration)([_\-.]|$)"), "#006DFD"),
    (re.compile(r"(^|[_\-.])(git|github|gitlab|ci|workflow|workflows|docker|kubernetes|deploy|infra|cloud)([_\-.]|$)"), "#208289"),
    (re.compile(r"(^|[_\-.])(security|auth|permission|credential|key|secret)([_\-.]|$)"), "#3C853E"),
    (re.compile(r"(^|[_\-.])(locale|locales|i18n|translation|language)([_\-.]|$)"), "#D53479"),
    (re.compile(r"(^|[_\-.])(package|packages|dependency|dependencies|node|vendor|third.party)([_\-.]|$)"), "#DA3A16"),
    (re.compile(r"(^|[_\-.])(script|scripts|command|task|automation)([_\-.]|$)"), "#AE6311"),
    (re.compile(r"(^|[_\-.])(route|routes|router|navigation|api|server|backend|controller|middleware|service|provider|handler)([_\-.]|$)"), "#006DFD"),
    (re.compile(r"(^|[_\-.])(src|source|app|page|pages|web|client|frontend|module|modules|plugin|extension|function|class|code)([_\-.]|$)"), "#E72100"),
]

def folder_color(filename: str) -> str:
    name = re.sub(r"^folder[_-]", "", Path(filename).stem.lower())
    for pattern, color in FOLDER_PURPOSE_COLORS:
        if pattern.search(name):
            return color
    return "#6D7877"

PATH_PATTERN = re.compile(r"<path\b[^>]*>", re.IGNORECASE)

def recolor_folder_shell(svg: str, color: str, filename: str) -> str:
    paths = list(PATH_PATTERN.finditer(svg))
    if not paths:
        return svg
    special_open = re.search(r"folder_iriqode_open\.accent\.white\.svg$", filename, re.IGNORECASE)
    target = paths[1] if special_open and len(paths) > 1 else paths[0]
    tag = target.group(0)
    fill = re.search(r"\bfill\s*=\s*([\"']).*?\1", tag, re.IGNORECASE)
    if fill:
        updated = tag[:fill.start()] + f'fill="{color}"' + tag[fill.end():]
    elif tag.endswith("/>"):
        updated = tag[:-2] + f' fill="{color}"/>'
    else:
        updated = tag[:-1] + f' fill="{color}">'
    return svg[:target.start()] + updated + svg[target.end():]

def clean(value: object) -> str:
    return str(value).replace("\t", " ").replace("\r", " ").replace("\n", " ")

def row(kind: str, *values: object) -> str:
    return "\t".join([kind, *(clean(value) for value in values)])

def main() -> None:
    if not MANIFEST.is_file() or not (SOURCE_ICONS / "files").is_dir() or not (SOURCE_ICONS / "folders").is_dir():
        fail("The pinned IRIQODE icon submodule is missing. Run: git submodule update --init --recursive")

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    shutil.copytree(SOURCE_ICONS / "files", OUTPUT / "files")
    shutil.copytree(SOURCE_ICONS / "folders", OUTPUT / "folders")

    rename_svg_tree(OUTPUT / "files")
    rename_svg_tree(OUTPUT / "folders")

    folder_svgs = list((OUTPUT / "folders").rglob("*.svg"))
    for svg_file in folder_svgs:
        original = svg_file.read_text(encoding="utf-8")
        colored = recolor_folder_shell(original, folder_color(svg_file.name), svg_file.name)
        if colored != original:
            svg_file.write_text(colored, encoding="utf-8")

    rows: list[str] = []
    definitions = manifest.get("iconDefinitions", {})
    for icon_id, definition in definitions.items():
        icon_path = definition.get("iconPath")
        if not icon_path:
            continue
        relative = Path(icon_path)
        if relative.parts[:2] != ("..", "icons") or len(relative.parts) < 3:
            fail(f"Unexpected icon path in IRIQODE manifest: {icon_path}")
        normalized = rename_identifier(Path(*relative.parts[1:]).as_posix())
        resource = "/" + normalized
        if not (OUTPUT.parent / normalized).is_file():
            fail(f"Referenced SVG is missing: {normalized}")
        rows.append(row("I", rename_identifier(icon_id), resource))

    for name, icon_id in manifest.get("fileNames", {}).items():
        rows.append(row("N", name, rename_identifier(icon_id)))
    for extension, icon_id in manifest.get("fileExtensions", {}).items():
        rows.append(row("E", extension.lower(), rename_identifier(icon_id)))
    for name, icon_id in manifest.get("folderNames", {}).items():
        rows.append(row("D", name, rename_identifier(icon_id)))
    for name, icon_id in manifest.get("folderNamesExpanded", {}).items():
        rows.append(row("X", name, rename_identifier(icon_id)))
    for key in ("file", "folder", "folderExpanded", "rootFolder", "rootFolderExpanded"):
        rows.append(row("Z", key, rename_identifier(manifest.get(key, ""))))

    icon_map = OUTPUT / "iriqode-icon-map.tsv"
    icon_map.write_text("\n".join(rows) + "\n", encoding="utf-8")

    file_count = len(list((OUTPUT / "files").rglob("*.svg")))
    folder_count = len(folder_svgs)
    print(f"Prepared {file_count} file SVGs, {folder_count} folder SVGs and {len(definitions)} icon definitions.")

if __name__ == "__main__":
    main()
