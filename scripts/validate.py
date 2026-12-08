#!/usr/bin/env python3
"""Validate IRIQODE's Android Studio theme resources and UI color keys."""
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
THEME_PATH = ROOT / "src/main/resources/IRIQODE.theme.json"
SCHEME_PATH = ROOT / "src/main/resources/IRIQODE.xml"
PLUGIN_PATH = ROOT / "src/main/resources/META-INF/plugin.xml"
METADATA_PLATFORM = "262.10968.63"  # Android Studio 2026.2.3.6

# Non-deprecated UI keys confirmed against IntelliJPlatform + JDK theme metadata
# at the exact Android Studio platform build above. Keep this allowlist explicit.
SUPPORTED_UI_KEYS = {
    "Button.background",
    "Button.default.endBackground",
    "Button.default.focusColor",
    "Button.default.focusedBorderColor",
    "Button.default.foreground",
    "Button.default.startBackground",
    "Button.endBackground",
    "Button.focusedBorderColor",
    "Button.foreground",
    "Button.startBackground",
    "CheckBox.background",
    "CheckBox.disabledText",
    "CheckBox.foreground",
    "CheckBox.select",
    "ComboBox.background",
    "ComboBox.foreground",
    "CompletionPopup.selectionBackground",
    "CompletionPopup.selectionInactiveBackground",
    "Component.borderColor",
    "Component.focusedBorderColor",
    "DefaultTabs.background",
    "DefaultTabs.borderColor",
    "DefaultTabs.hoverBackground",
    "DefaultTabs.inactiveUnderlineColor",
    "DefaultTabs.underlineColor",
    "DefaultTabs.underlinedTabBackground",
    "DefaultTabs.underlinedTabForeground",
    "Editor.background",
    "Editor.foreground",
    "EditorTabs.background",
    "EditorTabs.borderColor",
    "EditorTabs.hoverBackground",
    "EditorTabs.hoverInactiveBackground",
    "EditorTabs.hoverSelectedBackground",
    "EditorTabs.hoverSelectedInactiveBackground",
    "EditorTabs.inactiveUnderlineColor",
    "EditorTabs.inactiveUnderlinedTabBackground",
    "EditorTabs.inactiveUnderlinedTabBorderColor",
    "EditorTabs.underTabsBorderColor",
    "EditorTabs.underlineColor",
    "EditorTabs.underlinedTabBackground",
    "EditorTabs.underlinedTabForeground",
    "Label.disabledForeground",
    "Label.foreground",
    "Link.activeForeground",
    "Link.hoverForeground",
    "Link.visitedForeground",
    "List.background",
    "List.foreground",
    "List.hoverBackground",
    "List.hoverInactiveBackground",
    "List.selectionBackground",
    "List.selectionForeground",
    "List.selectionInactiveBackground",
    "List.selectionInactiveForeground",
    "MainToolbar.Dropdown.pressedBackground",
    "MainToolbar.Dropdown.transparentHoverBackground",
    "MainToolbar.Icon.background",
    "MainToolbar.Icon.pressedBackground",
    "MainToolbar.background",
    "MainToolbar.borderColor",
    "MainToolbar.separatorColor",
    "MainWindow.background",
    "Menu.background",
    "Menu.foreground",
    "Menu.selectionBackground",
    "Menu.selectionForeground",
    "NavBar.borderColor",
    "Notification.background",
    "Notification.borderColor",
    "Panel.background",
    "Panel.foreground",
    "Popup.background",
    "Popup.borderColor",
    "ProgressBar.background",
    "ProgressBar.progressColor",
    "RadioButton.background",
    "RadioButton.foreground",
    "ScrollBar.thumb",
    "ScrollBar.track",
    "StatusBar.Widget.foreground",
    "StatusBar.Widget.hoverBackground",
    "StatusBar.Widget.hoverForeground",
    "StatusBar.Widget.pressedBackground",
    "StatusBar.background",
    "StatusBar.borderColor",
    "TabbedPane.background",
    "TabbedPane.contentAreaColor",
    "TabbedPane.foreground",
    "TabbedPane.underlineColor",
    "Table.background",
    "Table.foreground",
    "Table.gridColor",
    "Table.hoverBackground",
    "Table.selectionBackground",
    "Table.selectionForeground",
    "Table.selectionInactiveBackground",
    "Table.selectionInactiveForeground",
    "TextArea.background",
    "TextArea.foreground",
    "TextField.background",
    "TextField.foreground",
    "ToolWindow.Button.foreground",
    "ToolWindow.Button.hoverBackground",
    "ToolWindow.Button.selectedBackground",
    "ToolWindow.Button.selectedForeground",
    "ToolWindow.Header.background",
    "ToolWindow.Header.borderColor",
    "ToolWindow.Header.inactiveBackground",
    "ToolWindow.HeaderTab.hoverBackground",
    "ToolWindow.HeaderTab.hoverInactiveBackground",
    "ToolWindow.HeaderTab.inactiveUnderlineColor",
    "ToolWindow.HeaderTab.selectedInactiveBackground",
    "ToolWindow.HeaderTab.underlineColor",
    "ToolWindow.HeaderTab.underlinedTabBackground",
    "ToolWindow.HeaderTab.underlinedTabInactiveBackground",
    "ToolWindow.Stripe.background",
    "ToolWindow.Stripe.borderColor",
    "ToolWindow.Stripe.separatorColor",
    "ToolWindow.background",
    "ToolWindow.borderColor",
    "Tree.background",
    "Tree.foreground",
    "Tree.hoverBackground",
    "Tree.hoverInactiveBackground",
    "Tree.selectionBackground",
    "Tree.selectionForeground",
    "Tree.selectionInactiveBackground",
    "WelcomeScreen.Projects.background",
    "WelcomeScreen.Projects.selectionBackground",
    "WelcomeScreen.Projects.selectionInactiveBackground",
    "WelcomeScreen.SidePanel.background",
    "WelcomeScreen.background",
    "WelcomeScreen.captionBackground",
    "WelcomeScreen.captionForeground",
    "WelcomeScreen.footerBackground",
    "WelcomeScreen.footerForeground",
    "WelcomeScreen.headerBackground",
    "WelcomeScreen.headerForeground",
}

EXPECTED_UI = {
    "MainWindow.background": "#131211",
    "Panel.foreground": "#FCFCFC",
    "NavBar.borderColor": "#FCFCFC3D",
    "ToolWindow.borderColor": "#FCFCFC3D",
    "ToolWindow.Header.inactiveBackground": "#141414",
    "ToolWindow.Stripe.background": "#131211",
    "ToolWindow.Stripe.borderColor": "#FCFCFC3D",
    "ToolWindow.Stripe.separatorColor": "#FCFCFC33",
    "ToolWindow.Button.foreground": "#FCFCFC99",
    "ToolWindow.Button.hoverBackground": "#201F1D",
    "ToolWindow.Button.selectedBackground": "#2A2926",
    "ToolWindow.Button.selectedForeground": "#FCFCFC",
    "MainToolbar.separatorColor": "#FCFCFC33",
    "MainToolbar.borderColor": "#FCFCFC3D",
    "MainToolbar.Dropdown.transparentHoverBackground": "#201F1D",
    "MainToolbar.Dropdown.pressedBackground": "#292825",
    "MainToolbar.Icon.background": "#131211",
    "MainToolbar.Icon.pressedBackground": "#292825",
    "DefaultTabs.borderColor": "#FCFCFC3D",
    "EditorTabs.borderColor": "#FCFCFC3D",
    "EditorTabs.underTabsBorderColor": "#FCFCFC33",
    "EditorTabs.inactiveUnderlinedTabBackground": "#141414",
    "EditorTabs.inactiveUnderlinedTabBorderColor": "#FCFCFC55",
    "EditorTabs.hoverInactiveBackground": "#201F1D",
    "EditorTabs.hoverSelectedInactiveBackground": "#201F1D",
    "ToolWindow.HeaderTab.selectedInactiveBackground": "#141414",
}

EXPECTED_COLORS = {
    "CARET_COLOR": "FF806B",
    "GUTTER_BACKGROUND": "121111",
    "EDITOR_GUTTER_BACKGROUND": "121111",
    "DOCUMENTATION_COLOR": "181818",
    "CARET_ROW_COLOR": "141414",
    "SELECTION_BACKGROUND": "302F2C",
    "SELECTION_FOREGROUND": "FCFCFC",
    "LINE_NUMBERS_COLOR": "FCFCFC66",
    "INDENT_GUIDE": "4A4949",
    "SELECTED_INDENT_GUIDE": "8A8A8A",
}

EXPECTED_SYNTAX = {
    "KEYWORD": "A58BFF",
    "NUMBER": "F2B879",
    "STRING": "E6A5C7",
    "FUNCTION_DECLARATION": "72C9FF",
    "CLASS_NAME": "64D9DC",
    "PARAMETER": "F39A86",
    "LOCAL_VARIABLE": "FF806B",
    "INSTANCE_FIELD": "E995B9",
    "CONSTANT": "C18BDF",
    "OPERATION_SIGN": "C5CAD6",
}


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


try:
    theme = json.loads(THEME_PATH.read_text(encoding="utf-8"))
    scheme = ET.parse(SCHEME_PATH).getroot()
    plugin = ET.parse(PLUGIN_PATH).getroot()
except (OSError, json.JSONDecodeError, ET.ParseError) as exc:
    fail(f"Invalid theme resource: {exc}")

if theme.get("name") != "IRIQODE" or theme.get("dark") is not True:
    fail("Theme must be named IRIQODE and use a dark base.")
if theme.get("editorScheme") != "/IRIQODE.xml":
    fail("Theme must reference /IRIQODE.xml.")

ui = theme.get("ui")
if not isinstance(ui, dict) or not ui:
    fail("Theme UI color map is missing.")

unknown = sorted(set(ui) - SUPPORTED_UI_KEYS)
if unknown:
    fail(f"UI keys are not verified for Android Studio {METADATA_PLATFORM}: {', '.join(unknown)}")
for key, value in ui.items():
    if not isinstance(value, str) or not re.fullmatch(r"#[0-9A-Fa-f]{6}(?:[0-9A-Fa-f]{2})?", value):
        fail(f"Invalid UI color value for {key}: {value!r}")
for key, expected in EXPECTED_UI.items():
    if ui.get(key) != expected:
        fail(f"{key} must be {expected}, got {ui.get(key)!r}")

for forbidden in ("#090B10", "#11151D", "#171C26", "#252936", "#303747", "#30344A"):
    if forbidden in ui.values():
        fail(f"Legacy dark UI palette value remains: {forbidden}")

if scheme.tag != "scheme" or scheme.attrib.get("name") != "IRIQODE":
    fail("Editor scheme root/name is invalid.")
if scheme.attrib.get("parent_scheme") != "Darcula":
    fail("Editor scheme must inherit from Darcula.")

attributes = scheme.find("attributes")
colors = scheme.find("colors")
if attributes is None or colors is None:
    fail("Editor scheme attributes/colors are missing.")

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

for option_name, expected in EXPECTED_COLORS.items():
    option = colors.find(f"./option[@name='{option_name}']")
    if option is None or option.attrib.get("value") != expected:
        fail(f"{option_name} must be {expected}.")
for option in colors.findall("./option"):
    value = option.attrib.get("value", "")
    if not re.fullmatch(r"[0-9A-Fa-f]{6}(?:[0-9A-Fa-f]{2})?", value):
        fail(
            f"Editor scheme color {option.attrib.get('name')} must use "
            f"unprefixed RGB/RGBA hex, got {value!r}."
        )

for option_name, expected in EXPECTED_SYNTAX.items():
    option = attributes.find(f"./option[@name='{option_name}']/value/option[@name='FOREGROUND']")
    if option is None or option.attrib.get("value") != expected:
        fail(f"Syntax color {option_name} changed; expected {expected}.")

if plugin.findtext("id") != "com.icrmahin.iriqode":
    fail("Plugin ID does not match the project.")
provider = plugin.find("./extensions/themeProvider")
if provider is None or provider.attrib.get("path") != "/IRIQODE.theme.json":
    fail("Theme provider registration is missing or incorrect.")

print(
    f"Validated {len(ui)} verified UI color keys for Android Studio {METADATA_PLATFORM}, "
    "dark editor canvas, classic/New UI gutters, documentation popup, selections, "
    "unprefixed XML colors, unchanged syntax colors, and plugin registration."
)
