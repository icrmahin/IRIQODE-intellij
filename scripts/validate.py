#!/usr/bin/env python3
"""Validate the single dark-only IRIQODE theme, original syntax, workbench and SVG icon pack."""
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

R=Path(__file__).resolve().parents[1]/"src/main/resources"
THEME=R/"themes/IRIQODE.theme.json"
SCHEME=R/"colors/IRIQODE.xml"
PLUGIN=R/"META-INF/plugin.xml"
CANONICAL_COLORS=set(["00000000","121111","131211","141414","181818","1D6267","201F1D","242321","244B75","252936","26757B","284D7A","292825","292925","29292518","29292520","29292540","29292560","2A2926","2B6748","2D2C28","2E735D","302F2C","315E91","347553","34755324","35342F","3D3C37","41413D","426F9F","4B4A45","4D4C47","50504A","55544F","595852","5B5A54","5F5E58","62615B","64D3DB","64D9DC","66655F","696861","6A6963","70407F","716F69","72C9FF","737C8D","73AFFF","77766F","77766F66","79500E","79541A","854A92","8796A520","8796A526","8796A540","898881","8BE3D8","8C5C13","8E8D86","91E7EA","9294F5","973340","98651A","986B1C88","9CC8FF","A09F98","A58BFF","A93645","A9364524","AAA99F","AEB6C5","B64A55","B7B6AE","C18BDF","C3C2BB","C5CAD6","C7C6BF","CFCEC7","D0CFC9","D1D0CA","D2D1CB","D2D7DD","D5D3CD","D5D4CE","D7D6D0","D8A8F0","D9D8D2","DAD9D3","DEDDD8","DFE6F0","DFEAE1","E0DFD9","E1E0DA","E2E1DB","E2E1DC","E4E3DD","E6A5C7","E6EDF4","E7E6E0","E8EAF0","E995B9","E9E8E2","EAD28F","F0E4C2","F0EFEA","F1F0EC","F2B879","F2E8D7","F39A86","F4EDDE","F7E8E8","FCFCFC","FCFCFC18","FCFCFC1A","FCFCFC22","FCFCFC24","FCFCFC2E","FCFCFC30","FCFCFC33","FCFCFC3D","FCFCFC40","FCFCFC44","FCFCFC48","FCFCFC55","FCFCFC66","FCFCFC70","FCFCFC77","FCFCFC88","FCFCFC99","FCFCFCBB","FCFCFCCB","FF6B78","FF806B","FF8B75","FF9A91","FFD09A","FFFFFF"])
S={"DEFAULT_ATTRIBUTE":"E995B9","DEFAULT_BLOCK_COMMENT":"737C8D","DEFAULT_BRACES":"AEB6C5","DEFAULT_BRACKETS":"AEB6C5","DEFAULT_CLASS_NAME":"64D9DC","DEFAULT_CLASS_REFERENCE":"64D9DC","DEFAULT_COMMA":"AEB6C5","DEFAULT_CONSTANT":"C18BDF","DEFAULT_DOC_COMMENT":"737C8D","DEFAULT_DOC_COMMENT_TAG":"9294F5","DEFAULT_DOC_COMMENT_TAG_VALUE":"9294F5","DEFAULT_DOC_MARKUP":"9294F5","DEFAULT_DOT":"AEB6C5","DEFAULT_ENTITY":"FF8B75","DEFAULT_FUNCTION_CALL":"72C9FF","DEFAULT_FUNCTION_DECLARATION":"72C9FF","DEFAULT_IDENTIFIER":"FF806B","DEFAULT_INSTANCE_FIELD":"E995B9","DEFAULT_INSTANCE_METHOD":"73AFFF","DEFAULT_INTERFACE_NAME":"64D9DC","DEFAULT_INVALID_STRING_ESCAPE":"FF6B78","DEFAULT_KEYWORD":"A58BFF","DEFAULT_LINE_COMMENT":"737C8D","DEFAULT_LOCAL_VARIABLE":"FF806B","DEFAULT_METADATA":"9294F5","DEFAULT_NUMBER":"F2B879","DEFAULT_OPERATION_SIGN":"C5CAD6","DEFAULT_PARAMETER":"F39A86","DEFAULT_PARENTHS":"AEB6C5","DEFAULT_PREDEFINED_SYMBOL":"C18BDF","DEFAULT_REASSIGNED_LOCAL_VARIABLE":"FF806B","DEFAULT_REASSIGNED_PARAMETER":"F39A86","DEFAULT_SEMICOLON":"AEB6C5","DEFAULT_STATIC_FIELD":"C18BDF","DEFAULT_STATIC_METHOD":"73AFFF","DEFAULT_STRING":"E6A5C7","DEFAULT_TAG":"FF8B75","DEFAULT_TEMPLATE_LANGUAGE_COLOR":"FCFCFC","DEFAULT_VALID_STRING_ESCAPE":"64D3DB","DEFAULT_HIGHLIGHTED_REFERENCE":"73AFFF","JAVA_KEYWORD":"A58BFF","JAVA_VALID_STRING_ESCAPE":"64D3DB","KOTLIN_ANNOTATION":"C18BDF","KOTLIN_ARROW":"C5CAD6","KOTLIN_BACKING_FIELD_VARIABLE":"E995B9","KOTLIN_CLOSURE_DEFAULT_PARAMETER":"F39A86","KOTLIN_COLON":"AEB6C5","KOTLIN_DOUBLE_COLON":"AEB6C5","KOTLIN_DYNAMIC_FUNCTION_CALL":"72C9FF","KOTLIN_DYNAMIC_PROPERTY_CALL":"E995B9","KOTLIN_EXCLEXCL":"C5CAD6","KOTLIN_FUNCTION_LITERAL_BRACES_AND_ARROW":"AEB6C5","KOTLIN_IMPLICIT_EXHAUSTIVE_WHEN":"C18BDF","KOTLIN_KEYWORD":"A58BFF","KOTLIN_LABEL":"9294F5","KOTLIN_MUTABLE_VARIABLE":"FF806B","KOTLIN_NAMED_ARGUMENT":"F39A86","KOTLIN_PACKAGE_FUNCTION_CALL":"72C9FF","KOTLIN_PROPERTY_WITH_BACKING_FIELD":"E995B9","KOTLIN_QUEST":"C5CAD6","KOTLIN_SMART_CAST_RECEIVER":"64D9DC","KOTLIN_SMART_CAST_VALUE":"FF806B","KOTLIN_SMART_CONSTANT":"C18BDF","KOTLIN_STRING_ESCAPE":"64D3DB","KOTLIN_TYPE_PARAMETER":"64D9DC","KOTLIN_VARIABLE_AS_FUNCTION":"72C9FF","KOTLIN_VARIABLE_AS_FUNCTION_LIKE":"72C9FF","XML_ATTRIBUTE_NAME":"E995B9","XML_ENTITY_REFERENCE":"64D3DB","XML_PROLOGUE":"9294F5","XML_TAG":"FF8B75","XML_TAG_DATA":"FCFCFC","XML_TAG_NAME":"FF8B75","HTML_ATTRIBUTE_NAME":"E995B9","HTML_ATTRIBUTE_VALUE":"E6A5C7","HTML_CODE":"FCFCFC","HTML_ENTITY_REFERENCE":"64D3DB","HTML_TAG":"FF8B75","HTML_TAG_NAME":"FF8B75","CSS.CLASS_NAME":"64D9DC","CSS.COLOR":"F2B879","CSS.FUNCTION":"72C9FF","CSS.HASH":"9294F5","CSS.IDENT":"FF806B","CSS.IMPORTANT":"FF6B78","CSS.KEYWORD":"A58BFF","CSS.PROPERTY_NAME":"E995B9","CSS.PROPERTY_VALUE":"F39A86","CSS.PSEUDO":"C18BDF","CSS.TAG_NAME":"FF8B75","CSS.URL":"64D3DB","KEYWORD":"A58BFF","NUMBER":"F2B879","STRING":"E6A5C7","VALID_STRING_ESCAPE":"64D3DB","INVALID_STRING_ESCAPE":"FF6B78","LINE_COMMENT":"737C8D","BLOCK_COMMENT":"737C8D","DOC_COMMENT":"737C8D","FUNCTION_DECLARATION":"72C9FF","FUNCTION_CALL":"72C9FF","METHOD_DECLARATION":"73AFFF","METHOD_CALL":"73AFFF","CLASS_NAME":"64D9DC","INTERFACE_NAME":"64D9DC","PARAMETER":"F39A86","LOCAL_VARIABLE":"FF806B","INSTANCE_FIELD":"E995B9","STATIC_FIELD":"C18BDF","CONSTANT":"C18BDF","ANNOTATION_NAME_ATTRIBUTES":"C18BDF","METADATA":"9294F5","OPERATION_SIGN":"C5CAD6","PARENTHS":"AEB6C5","BRACES":"AEB6C5","BRACKETS":"AEB6C5","COMMA":"AEB6C5","DOT":"AEB6C5","BAD_CHARACTER":"FCFCFC","DART_CONSTRUCTOR":"64D9DC"}
K=set(["Button.background","Button.default.endBackground","Button.default.focusColor","Button.default.focusedBorderColor","Button.default.foreground","Button.default.startBackground","Button.endBackground","Button.focusedBorderColor","Button.foreground","Button.startBackground","CheckBox.background","CheckBox.disabledText","CheckBox.foreground","CheckBox.select","ComboBox.background","ComboBox.foreground","CompletionPopup.selectionBackground","CompletionPopup.selectionInactiveBackground","Component.borderColor","Component.focusedBorderColor","DefaultTabs.background","DefaultTabs.borderColor","DefaultTabs.hoverBackground","DefaultTabs.inactiveUnderlineColor","DefaultTabs.underlineColor","DefaultTabs.underlinedTabBackground","DefaultTabs.underlinedTabForeground","Editor.background","Editor.foreground","EditorTabs.background","EditorTabs.borderColor","EditorTabs.hoverBackground","EditorTabs.hoverInactiveBackground","EditorTabs.hoverSelectedBackground","EditorTabs.hoverSelectedInactiveBackground","EditorTabs.inactiveUnderlineColor","EditorTabs.inactiveUnderlinedTabBackground","EditorTabs.inactiveUnderlinedTabBorderColor","EditorTabs.underTabsBorderColor","EditorTabs.underlineColor","EditorTabs.underlinedTabBackground","EditorTabs.underlinedTabForeground","Label.disabledForeground","Label.foreground","Link.activeForeground","Link.hoverForeground","Link.visitedForeground","List.background","List.foreground","List.hoverBackground","List.hoverInactiveBackground","List.selectionBackground","List.selectionForeground","List.selectionInactiveBackground","List.selectionInactiveForeground","MainToolbar.Dropdown.pressedBackground","MainToolbar.Dropdown.transparentHoverBackground","MainToolbar.Icon.background","MainToolbar.Icon.pressedBackground","MainToolbar.background","MainToolbar.borderColor","MainToolbar.separatorColor","MainWindow.background","Menu.background","Menu.foreground","Menu.selectionBackground","Menu.selectionForeground","NavBar.borderColor","Notification.background","Notification.borderColor","Panel.background","Panel.foreground","Popup.background","Popup.borderColor","ProgressBar.background","ProgressBar.progressColor","RadioButton.background","RadioButton.foreground","ScrollBar.thumb","ScrollBar.track","StatusBar.Widget.foreground","StatusBar.Widget.hoverBackground","StatusBar.Widget.hoverForeground","StatusBar.Widget.pressedBackground","StatusBar.background","StatusBar.borderColor","TabbedPane.background","TabbedPane.contentAreaColor","TabbedPane.foreground","TabbedPane.underlineColor","Table.background","Table.foreground","Table.gridColor","Table.hoverBackground","Table.selectionBackground","Table.selectionForeground","Table.selectionInactiveBackground","Table.selectionInactiveForeground","TextArea.background","TextArea.foreground","TextField.background","TextField.foreground","ToolWindow.Button.foreground","ToolWindow.Button.hoverBackground","ToolWindow.Button.selectedBackground","ToolWindow.Button.selectedForeground","ToolWindow.Header.background","ToolWindow.Header.borderColor","ToolWindow.Header.inactiveBackground","ToolWindow.HeaderTab.hoverBackground","ToolWindow.HeaderTab.hoverInactiveBackground","ToolWindow.HeaderTab.inactiveUnderlineColor","ToolWindow.HeaderTab.selectedInactiveBackground","ToolWindow.HeaderTab.underlineColor","ToolWindow.HeaderTab.underlinedTabBackground","ToolWindow.HeaderTab.underlinedTabInactiveBackground","ToolWindow.Stripe.background","ToolWindow.Stripe.borderColor","ToolWindow.Stripe.separatorColor","ToolWindow.background","ToolWindow.borderColor","Tree.background","Tree.foreground","Tree.hoverBackground","Tree.hoverInactiveBackground","Tree.selectionBackground","Tree.selectionForeground","Tree.selectionInactiveBackground","WelcomeScreen.Projects.background","WelcomeScreen.Projects.selectionBackground","WelcomeScreen.Projects.selectionInactiveBackground","WelcomeScreen.SidePanel.background","WelcomeScreen.background","WelcomeScreen.captionBackground","WelcomeScreen.captionForeground","WelcomeScreen.footerBackground","WelcomeScreen.footerForeground","WelcomeScreen.headerBackground","WelcomeScreen.headerForeground","ActionButton.focusedBorderColor","ActionButton.hoverSeparatorColor","ActionButton.separatorColor","AlertDialog.background","CompletionPopup.background","EditorPane.splitBorder","Editor.Toolbar.borderColor","Editor.SearchField.background","Editor.SearchField.borderColor","Editor.ToolTip.background","Editor.ToolTip.errorBackground","Editor.ToolTip.errorBorder","Editor.ToolTip.selectionBackground","Editor.ToolTip.successBackground","Editor.ToolTip.successBorder","Editor.ToolTip.warningBackground","Editor.ToolTip.warningBorder","FileColor.Blue","FileColor.Green","FileColor.Orange","FileColor.Rose","FileColor.Violet","FileColor.Yellow","FileColor.Gray","MainMenu.selectionBackground","MainMenu.selectionForeground","MainWindow.Tab.background","MainWindow.Tab.foreground","MainWindow.Tab.selectedBackground","MainWindow.Tab.selectedForeground","MainWindow.Tab.selectedInactiveBackground","MainWindow.Tab.hoverBackground","MainWindow.Tab.hoverForeground","MainWindow.Tab.separatorColor","MainWindow.Tab.borderColor","Notification.errorBackground","Notification.errorBorderColor","Notification.errorForeground","Notification.foreground","Notification.linkForeground","Notification.ToolWindow.errorBackground","Notification.ToolWindow.errorBorderColor","Notification.ToolWindow.errorForeground","Notification.ToolWindow.informativeBackground","Notification.ToolWindow.informativeBorderColor","Notification.ToolWindow.informativeForeground","Notification.ToolWindow.warningBackground","Notification.ToolWindow.warningBorderColor","Notification.ToolWindow.warningForeground","Panel.mouseShortcutBackground","Popup.innerBorderColor","Popup.separatorColor","RunToolbar.Run.activeBackground","RunToolbar.Debug.activeBackground","RunToolbar.Profile.activeBackground","SidePanel.background","ToolBar.separatorColor","ToolWindow.DragAndDrop.areaBackground","ToolWindow.DragAndDrop.hintBackground","ToolWindow.HeaderCloseButton.background","ToolWindow.HeaderTab.selectedBackground","UiDesigner.Panel.background","WelcomeScreen.borderColor","WelcomeScreen.groupIconBorderColor","WelcomeScreen.separatorColor","WelcomeScreen.Details.background","WelcomeScreen.Projects.actions.background","WelcomeScreen.Projects.actions.selectionBackground","WelcomeScreen.Projects.actions.selectionBorderColor","EditorTabs.selectedBackground","EditorTabs.underlinedBorderColor"])
ROOT_COLORS={"CONSOLE_BACKGROUND_KEY":"121111","CONSOLE_NORMAL_OUTPUT":"FCFCFC","CONSOLE_ERROR_OUTPUT":"FF6B78","CONSOLE_SYSTEM_OUTPUT":"737C8D","CONSOLE_USER_INPUT":"FCFCFC","CONSOLE_RANGE_TO_EXECUTE":"302F2C","CONSOLE_BLACK_OUTPUT":"252936","CONSOLE_RED_OUTPUT":"FF806B","CONSOLE_GREEN_OUTPUT":"64D3DB","CONSOLE_YELLOW_OUTPUT":"F2B879","CONSOLE_BLUE_OUTPUT":"73AFFF","CONSOLE_MAGENTA_OUTPUT":"C18BDF","CONSOLE_CYAN_OUTPUT":"64D3DB","CONSOLE_WHITE_OUTPUT":"E8EAF0","CONSOLE_GRAY_OUTPUT":"737C8D","ADDED_LINES_COLOR":"64D3DB","MODIFIED_LINES_COLOR":"F2B879","DELETED_LINES_COLOR":"FF6B78","DOC_COMMENT_GUIDE":"737C8D","DOC_COMMENT_LINK":"64D3DB","ERROR_STRIPE_COLOR":"FF6B78","LINE_NUMBER_ON_CARET_ROW_COLOR":"FCFCFC","SOFT_WRAP_SIGN_COLOR":"FCFCFC66","VISUAL_INDENT_GUIDE":"FCFCFC2E","NOTIFICATION_BACKGROUND":"181818","TOOLTIP":"181818","DIFF_SEPARATORS_BACKGROUND":"141414","DIFF_SEPARATORS_TOP_BORDER":"FCFCFC33","RECENT_LOCATIONS_SELECTION":"2A2926","TAB_UNDERLINE":"FCFCFC88","TAB_UNDERLINE_INACTIVE":"FCFCFC55","SELECTED_TEARLINE_COLOR":"FCFCFC88","TEARLINE_COLOR":"FCFCFC33","SEPARATOR_BELOW_COLOR":"FCFCFC33","METHOD_SEPARATORS_COLOR":"FCFCFC33","FILESTATUS_ADDED":"64D3DB","FILESTATUS_MODIFIED":"F2B879","FILESTATUS_DELETED":"FF6B78","FILESTATUS_COPIED":"73AFFF","FILESTATUS_RENAMED":"73AFFF","FILESTATUS_MERGED":"C18BDF","FILESTATUS_UNKNOWN":"737C8D"}

def fail(message):
    print("ERROR: "+message,file=sys.stderr)
    raise SystemExit(1)

def read_json(path):
    try: return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc: fail(str(exc))

def read_xml(path):
    try: return ET.parse(path).getroot()
    except Exception as exc: fail(str(exc))

def hex_values(value):
    if isinstance(value,dict):
        for item in value.values(): yield from hex_values(item)
    elif isinstance(value,list):
        for item in value: yield from hex_values(item)
    elif isinstance(value,str) and re.fullmatch(r"#[0-9A-Fa-f]{6}(?:[0-9A-Fa-f]{2})?",value):
        yield value.upper()

if not all(path.is_file() for path in (THEME,SCHEME,PLUGIN)):
    fail("The single IRIQODE theme resources are incomplete")
for obsolete in (
    R/"themes/IRIQODE Dark.theme.json",
    R/"themes/IRIQODE Light.theme.json",
    R/"colors/IRIQODE Dark.xml",
    R/"colors/IRIQODE Light.xml",
):
    if obsolete.exists(): fail("Legacy theme resource remains: "+obsolete.name)

theme=read_json(THEME)
if theme.get("name")!="IRIQODE" or theme.get("dark") is not True:
    fail("IRIQODE must be the only dark theme")
if theme.get("editorScheme")!="/colors/IRIQODE.xml":
    fail("Editor scheme reference mismatch")
colors,ui=theme.get("colors"),theme.get("ui")
if not isinstance(colors,dict) or not isinstance(ui,dict):
    fail("Theme is missing named colors or UI mappings")
if set(ui)-K:
    fail("Unsupported JetBrains UI keys: "+", ".join(sorted(set(ui)-K)))
for key,alias in ui.items():
    if alias not in colors or not re.fullmatch(r"#[0-9A-Fa-f]{6}(?:[0-9A-Fa-f]{2})?",colors[alias]):
        fail(key+": invalid named-color alias")
for color in hex_values(theme):
    if color[1:] not in CANONICAL_COLORS:
        fail("Theme contains a non-IRIQODE color: "+color)

# Prevent Darcula's category-specific olive file-color tints in Project View.
for key in ("FileColor.Blue","FileColor.Green","FileColor.Orange","FileColor.Rose","FileColor.Violet","FileColor.Yellow","FileColor.Gray"):
    if ui.get(key)!="hover":
        fail(key+": file-color overlay is not neutralized")

plugin=read_xml(PLUGIN)
if plugin.findtext("id")!="com.icrmahin.iriqode" or plugin.findtext("depends")!="com.intellij.modules.platform":
    fail("Plugin identity or platform dependency mismatch")
extensions=plugin.find("./extensions[@defaultExtensionNs='com.intellij']")
if extensions is None: fail("IntelliJ extension registrations are missing")
themes=extensions.findall("./themeProvider")
schemes=extensions.findall("./bundledColorScheme")
file_providers=extensions.findall("./fileIconProvider")
folder_providers=extensions.findall("./iconProvider")
if len(themes)!=1 or themes[0].attrib!={"id":"com.icrmahin.iriqode","path":"/themes/IRIQODE.theme.json"}:
    fail("Exactly one IRIQODE theme provider must be registered")
if len(schemes)!=1 or schemes[0].attrib!={"id":"IRIQODE","path":"/colors/IRIQODE"}:
    fail("Exactly one IRIQODE bundled editor scheme must be registered")
if len(file_providers)!=1 or file_providers[0].attrib.get("implementation")!="com.icrmahin.iriqode.icons.IriqodeFileIconProvider":
    fail("IRIQODE file icon provider is not registered")
if len(folder_providers)!=1 or folder_providers[0].attrib.get("implementation")!="com.icrmahin.iriqode.icons.IriqodeFolderIconProvider":
    fail("IRIQODE folder icon provider is not registered")

scheme=read_xml(SCHEME)
if scheme.attrib.get("name")!="IRIQODE" or scheme.attrib.get("parent_scheme")!="Darcula":
    fail("Editor scheme identity/base mismatch")
attributes,scheme_colors=scheme.find("attributes"),scheme.find("colors")
if attributes is None or scheme_colors is None:
    fail("Editor scheme sections are missing")

for attribute in ("TEXT","DEFAULT_TEXT"):
    matches=attributes.findall("./option[@name='"+attribute+"']")
    if len(matches)!=1: fail("Missing or duplicate editor canvas attribute: "+attribute)
    value=matches[0].find("./value")
    foreground=None if value is None else value.find("./option[@name='FOREGROUND']")
    background=None if value is None else value.find("./option[@name='BACKGROUND']")
    if foreground is None or foreground.attrib.get("value")!="FCFCFC" or background is None or background.attrib.get("value")!="121111":
        fail("Editor canvas mismatch: "+attribute)

expected={
    "CARET_COLOR":"FF806B","CARET_ROW_COLOR":"141414","SELECTION_BACKGROUND":"302F2C",
    "SELECTION_FOREGROUND":"FCFCFC","LINE_NUMBERS_COLOR":"FCFCFC66","GUTTER_BACKGROUND":"121111",
    "EDITOR_GUTTER_BACKGROUND":"121111","DOCUMENTATION_COLOR":"181818","INDENT_GUIDE":"FCFCFC2E",
    "SELECTED_INDENT_GUIDE":"FCFCFC88","RIGHT_MARGIN_COLOR":"FCFCFC33","WHITESPACES":"FCFCFC24"
}
expected.update(ROOT_COLORS)
for name,value in expected.items():
    matches=scheme_colors.findall("./option[@name='"+name+"']")
    if len(matches)!=1 or matches[0].attrib.get("value")!=value:
        fail("Missing or incorrect editor root color: "+name)

for name,value in S.items():
    matches=attributes.findall("./option[@name='"+name+"']")
    if len(matches)!=1: fail("Missing or duplicate syntax mapping: "+name)
    foreground=matches[0].find("./value/option[@name='FOREGROUND']")
    if foreground is None or foreground.attrib.get("value")!=value:
        fail("Original IRIQODE syntax color changed: "+name)

bad=attributes.find("./option[@name='BAD_CHARACTER']/value/option[@name='BACKGROUND']")
if bad is None or bad.attrib.get("value")!="FF6B78":
    fail("Invalid-character background is missing")
for name in ("LINE_COMMENT","BLOCK_COMMENT","DOC_COMMENT","DEFAULT_LINE_COMMENT","DEFAULT_BLOCK_COMMENT","DEFAULT_DOC_COMMENT"):
    font=attributes.find("./option[@name='"+name+"']/value/option[@name='FONT_TYPE']")
    if font is None or font.attrib.get("value")!="2":
        fail("Comment italic style changed: "+name)
for node in scheme.iter("option"):
    value=node.attrib.get("value","").upper()
    if re.fullmatch(r"[0-9A-F]{6}(?:[0-9A-F]{2})?",value) and value not in CANONICAL_COLORS:
        fail("Editor scheme contains a non-IRIQODE color: "+value)

icon_map=R/"icons/iriqode-icon-map.tsv"
if not icon_map.is_file(): fail("Generated IRIQODE icon map is missing")
counts={"I":0,"N":0,"E":0,"D":0,"X":0,"Z":0}
for line in icon_map.read_text(encoding="utf-8").splitlines():
    parts=line.split("\t")
    if not parts: continue
    kind=parts[0]
    if kind not in counts: fail("Unknown IRIQODE icon-map row type: "+kind)
    counts[kind]+=1
    if kind=="I":
        if len(parts)!=3: fail("Malformed icon-definition row")
        if not (R/parts[2].lstrip("/")).is_file():
            fail("Referenced icon asset is missing: "+parts[2])
if counts["I"]<350 or counts["N"]<350 or counts["E"]<400 or counts["D"]<140 or counts["X"]<130 or counts["Z"]!=5:
    fail("The full-color IRIQODE icon map is incomplete: "+str(counts))

svg_files=list((R/"icons"/"files").rglob("*.svg"))
svg_folders=list((R/"icons"/"folders").rglob("*.svg"))
if len(svg_files)<200 or len(svg_folders)<150:
    fail(f"SVG artwork incomplete: {len(svg_files)} file and {len(svg_folders)} folder icons")

print(f"Validated one dark IRIQODE theme, {len(ui)} JetBrains UI keys, {len(S)} unchanged syntax mappings, {counts['I']} icon definitions, {len(svg_files)} file SVGs and {len(svg_folders)} folder SVGs.")
