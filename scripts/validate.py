#!/usr/bin/env python3
"""Validate the IRIQODE theme descriptors without requiring an IDE download."""
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
theme_path = ROOT / "src/main/resources/IRIQODE.theme.json"
scheme_path = ROOT / "src/main/resources/IRIQODE.xml"
plugin_path = ROOT / "src/main/resources/META-INF/plugin.xml"


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


try:
    theme = json.loads(theme_path.read_text(encoding="utf-8"))
except (OSError, json.JSONDecodeError) as exc:
    fail(f"Invalid theme JSON: {exc}")

if theme.get("name") != "IRIQODE" or theme.get("dark") is not True:
    fail("Theme must be named IRIQODE and use a dark base.")
if theme.get("editorScheme") != "/IRIQODE.xml":
    fail("Theme must reference /IRIQODE.xml.")
ui = theme.get("ui")
if not isinstance(ui, dict) or not ui:
    fail("Theme UI color map is missing.")
for key, value in ui.items():
    if not isinstance(value, str) or not re.fullmatch(r"#[0-9A-Fa-f]{6}(?:[0-9A-Fa-f]{2})?", value):
        fail(f"Invalid UI color value for {key}: {value!r}")

expected_ui = {
    "Editor.background": "#121111",
    "Editor.foreground": "#FCFCFC",
    "Editor.caretRowBackground": "#141414",
    "Editor.selectionBackground": "#302F2C",
    "Editor.selectionForeground": "#FCFCFC",
    "Panel.background": "#141414",
    "ToolWindow.background": "#181818",
    "MainToolbar.background": "#131211",
    "Component.background": "#181818",
    "Component.borderColor": "#FCFCFC3D",
    "Component.focusedBorderColor": "#FCFCFC88",
    "Menu.selectionBackground": "#2A2926",
    "Menu.selectionForeground": "#FCFCFC",
    "List.selectionBackground": "#2A2926",
    "List.selectionForeground": "#FCFCFC",
    "List.focusBackground": "#242321",
    "Tree.selectionBackground": "#2A2926",
    "Tree.selectionForeground": "#FCFCFC",
    "Table.selectionBackground": "#2A2926",
    "Table.selectionForeground": "#FCFCFC",
    "EditorTabs.background": "#141414",
    "EditorTabs.selectedBackground": "#121111",
    "StatusBar.background": "#181818",
    "Button.hoverBackground": "#292825",
    "Popup.background": "#181818",
    "CompletionPopup.selectionBackground": "#2A2926",
}
for key, expected in expected_ui.items():
    if ui.get(key) != expected:
        fail(f"{key} must be {expected}, got {ui.get(key)!r}")

for forbidden in ("#090B10", "#11151D", "#171C26", "#252936", "#303747", "#30344A"):
    if forbidden in ui.values():
        fail(f"Legacy dark UI palette value remains: {forbidden}")

try:
    scheme = ET.parse(scheme_path).getroot()
    plugin = ET.parse(plugin_path).getroot()
except (OSError, ET.ParseError) as exc:
    fail(f"Invalid XML descriptor: {exc}")

if scheme.tag != "scheme" or scheme.attrib.get("name") != "IRIQODE":
    fail("Editor scheme root/name is invalid.")

# A dark UI theme does not guarantee a dark code editor. The editor canvas
# must be declared as the TEXT/DEFAULT_TEXT background in the color scheme.
attributes = scheme.find("attributes")
if attributes is None:
    fail("Editor scheme attributes are missing.")
for attribute_name in ("TEXT", "DEFAULT_TEXT"):
    definitions = attributes.findall(f"./option[@name='{attribute_name}']")
    if len(definitions) != 1:
        fail(f"{attribute_name} must be defined exactly once.")
    value = definitions[0].find("./value")
    background = None if value is None else value.find("./option[@name='BACKGROUND']")
    foreground = None if value is None else value.find("./option[@name='FOREGROUND']")
    if background is None or background.attrib.get("value") != "121111":
        fail(f"{attribute_name} must explicitly set editor background to 121111.")
    if foreground is None or foreground.attrib.get("value") != "FCFCFC":
        fail(f"{attribute_name} must explicitly set editor foreground to FCFCFC.")
    for editor_color in (background.attrib["value"], foreground.attrib["value"]):
        if not re.fullmatch(r"[0-9A-Fa-f]{6}(?:[0-9A-Fa-f]{2})?", editor_color):
            fail(f"{attribute_name} editor colors must use unprefixed RGB/RGBA hex values.")

colors = scheme.find("colors")
if colors is None:
    fail("Editor scheme colors are missing.")
for option_name, expected in {
    "CARET_COLOR": "FF806B",
    "GUTTER_BACKGROUND": "121111",
    "CARET_ROW_COLOR": "141414",
    "SELECTION_BACKGROUND": "302F2C",
    "SELECTION_FOREGROUND": "FCFCFC",
    "LINE_NUMBERS_COLOR": "FCFCFC66",
    "INDENT_GUIDE": "4A4949",
    "SELECTED_INDENT_GUIDE": "8A8A8A",
}.items():
    option = colors.find(f"./option[@name='{option_name}']")
    if option is None or option.attrib.get("value") != expected:
        fail(f"{option_name} must be {expected}.")

for option in colors.findall("./option"):
    value = option.attrib.get("value", "")
    if not re.fullmatch(r"[0-9A-Fa-f]{6}(?:[0-9A-Fa-f]{2})?", value):
        fail(f"Editor scheme color {option.attrib.get('name')} must use unprefixed RGB/RGBA hex, got {value!r}.")

if plugin.findtext("id") != "com.icrmahin.iriqode":
    fail("Plugin ID does not match the project.")
provider = plugin.find("./extensions/themeProvider")
if provider is None or provider.attrib.get("path") != "/IRIQODE.theme.json":
    fail("Theme provider registration is missing or incorrect.")

expected_syntax = {
    "KEYWORD": "A58BFF",
    "NUMBER": "F2B879",
    "STRING": "E6A5C7",
    "FUNCTION_DECLARATION": "72C9FF",
    "CLASS_NAME": "64D9DC",
    "PARAMETER": "F39A86",
    "LOCAL_VARIABLE": "FF806B",
    "INSTANCE_FIELD": "E995B9",
    "CONSTANT": "C18BDF",
    "INSTANCE_FIELD": "E995B9",
    "OPERATION_SIGN": "C5CAD6",
}
for option_name, expected in expected_syntax.items():
    option = attributes.find(f"./option[@name='{option_name}']/value/option[@name='FOREGROUND']")
    if option is None or option.attrib.get("value") != expected:
        fail(f"Syntax color {option_name} changed; expected {expected}.")

print(f"Validated {len(ui)} UI RGB/RGBA colors, editor canvas and selection states, unprefixed editor XML colors, unchanged syntax colors, and plugin registration.")
