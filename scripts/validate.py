#!/usr/bin/env python3
"""Validate both IRIQODE theme variants, UI keys, registrations and syntax parity."""
import json,re,sys,xml.etree.ElementTree as ET
from pathlib import Path
R=Path(__file__).resolve().parents[1]/"src/main/resources"
V={
"IRIQODE Dark":{"json":R/"themes/IRIQODE Dark.theme.json","xml":R/"colors/IRIQODE Dark.xml","dark":True,"parent":"Darcula","bg":"121111","fg":"FCFCFC","gutter":"121111","caret":"FF806B","sel":"302F2C","selfg":"FCFCFC","row":"141414","line":"FCFCFC66","doc":"181818","indent":"FCFCFC2E","is":"FCFCFC88","margin":"FCFCFC33","ws":"FCFCFC24","pid":"com.icrmahin.iriqode.dark","pp":"/themes/IRIQODE Dark.theme.json","sp":"/colors/IRIQODE Dark"},
"IRIQODE Light":{"json":R/"themes/IRIQODE Light.theme.json","xml":R/"colors/IRIQODE Light.xml","dark":False,"parent":"Default","bg":"E9E8E2","fg":"292925","gutter":"E9E8E2","caret":"292925","sel":"D2D7DD","selfg":"292925","row":"E1E0DA","line":"6A6963","doc":"F0EFEA","indent":"D1D0CA","is":"8E8D86","margin":"D0CFC9","ws":"C3C2BB","pid":"com.icrmahin.iriqode.light","pp":"/themes/IRIQODE Light.theme.json","sp":"/colors/IRIQODE Light"}}
K={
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
S={"DEFAULT_ATTRIBUTE":"E995B9","DEFAULT_BLOCK_COMMENT":"737C8D","DEFAULT_BRACES":"AEB6C5","DEFAULT_BRACKETS":"AEB6C5","DEFAULT_CLASS_NAME":"64D9DC","DEFAULT_CLASS_REFERENCE":"64D9DC","DEFAULT_COMMA":"AEB6C5","DEFAULT_CONSTANT":"C18BDF","DEFAULT_DOC_COMMENT":"737C8D","DEFAULT_DOC_COMMENT_TAG":"9294F5","DEFAULT_DOC_COMMENT_TAG_VALUE":"9294F5","DEFAULT_DOC_MARKUP":"9294F5","DEFAULT_DOT":"AEB6C5","DEFAULT_ENTITY":"FF8B75","DEFAULT_FUNCTION_CALL":"72C9FF","DEFAULT_FUNCTION_DECLARATION":"72C9FF","DEFAULT_IDENTIFIER":"FF806B","DEFAULT_INSTANCE_FIELD":"E995B9","DEFAULT_INSTANCE_METHOD":"73AFFF","DEFAULT_INTERFACE_NAME":"64D9DC","DEFAULT_INVALID_STRING_ESCAPE":"FF6B78","DEFAULT_KEYWORD":"A58BFF","DEFAULT_LINE_COMMENT":"737C8D","DEFAULT_LOCAL_VARIABLE":"FF806B","DEFAULT_METADATA":"9294F5","DEFAULT_NUMBER":"F2B879","DEFAULT_OPERATION_SIGN":"C5CAD6","DEFAULT_PARAMETER":"F39A86","DEFAULT_PARENTHS":"AEB6C5","DEFAULT_PREDEFINED_SYMBOL":"C18BDF","DEFAULT_REASSIGNED_LOCAL_VARIABLE":"FF806B","DEFAULT_REASSIGNED_PARAMETER":"F39A86","DEFAULT_SEMICOLON":"AEB6C5","DEFAULT_STATIC_FIELD":"C18BDF","DEFAULT_STATIC_METHOD":"73AFFF","DEFAULT_STRING":"E6A5C7","DEFAULT_TAG":"FF8B75","DEFAULT_TEMPLATE_LANGUAGE_COLOR":"FCFCFC","DEFAULT_VALID_STRING_ESCAPE":"64D3DB","DEFAULT_HIGHLIGHTED_REFERENCE":"73AFFF","JAVA_KEYWORD":"A58BFF","JAVA_VALID_STRING_ESCAPE":"64D3DB","KOTLIN_ANNOTATION":"C18BDF","KOTLIN_ARROW":"C5CAD6","KOTLIN_BACKING_FIELD_VARIABLE":"E995B9","KOTLIN_CLOSURE_DEFAULT_PARAMETER":"F39A86","KOTLIN_COLON":"AEB6C5","KOTLIN_DOUBLE_COLON":"AEB6C5","KOTLIN_DYNAMIC_FUNCTION_CALL":"72C9FF","KOTLIN_DYNAMIC_PROPERTY_CALL":"E995B9","KOTLIN_EXCLEXCL":"C5CAD6","KOTLIN_FUNCTION_LITERAL_BRACES_AND_ARROW":"AEB6C5","KOTLIN_IMPLICIT_EXHAUSTIVE_WHEN":"C18BDF","KOTLIN_KEYWORD":"A58BFF","KOTLIN_LABEL":"9294F5","KOTLIN_MUTABLE_VARIABLE":"FF806B","KOTLIN_NAMED_ARGUMENT":"F39A86","KOTLIN_PACKAGE_FUNCTION_CALL":"72C9FF","KOTLIN_PROPERTY_WITH_BACKING_FIELD":"E995B9","KOTLIN_QUEST":"C5CAD6","KOTLIN_SMART_CAST_RECEIVER":"64D9DC","KOTLIN_SMART_CAST_VALUE":"FF806B","KOTLIN_SMART_CONSTANT":"C18BDF","KOTLIN_STRING_ESCAPE":"64D3DB","KOTLIN_TYPE_PARAMETER":"64D9DC","KOTLIN_VARIABLE_AS_FUNCTION":"72C9FF","KOTLIN_VARIABLE_AS_FUNCTION_LIKE":"72C9FF","XML_ATTRIBUTE_NAME":"E995B9","XML_ENTITY_REFERENCE":"64D3DB","XML_PROLOGUE":"9294F5","XML_TAG":"FF8B75","XML_TAG_DATA":"FCFCFC","XML_TAG_NAME":"FF8B75","HTML_ATTRIBUTE_NAME":"E995B9","HTML_ATTRIBUTE_VALUE":"E6A5C7","HTML_CODE":"FCFCFC","HTML_ENTITY_REFERENCE":"64D3DB","HTML_TAG":"FF8B75","HTML_TAG_NAME":"FF8B75","CSS.CLASS_NAME":"64D9DC","CSS.COLOR":"F2B879","CSS.FUNCTION":"72C9FF","CSS.HASH":"9294F5","CSS.IDENT":"FF806B","CSS.IMPORTANT":"FF6B78","CSS.KEYWORD":"A58BFF","CSS.PROPERTY_NAME":"E995B9","CSS.PROPERTY_VALUE":"F39A86","CSS.PSEUDO":"C18BDF","CSS.TAG_NAME":"FF8B75","CSS.URL":"64D3DB","KEYWORD":"A58BFF","NUMBER":"F2B879","STRING":"E6A5C7","VALID_STRING_ESCAPE":"64D3DB","INVALID_STRING_ESCAPE":"FF6B78","LINE_COMMENT":"737C8D","BLOCK_COMMENT":"737C8D","DOC_COMMENT":"737C8D","FUNCTION_DECLARATION":"72C9FF","FUNCTION_CALL":"72C9FF","METHOD_DECLARATION":"73AFFF","METHOD_CALL":"73AFFF","CLASS_NAME":"64D9DC","INTERFACE_NAME":"64D9DC","PARAMETER":"F39A86","LOCAL_VARIABLE":"FF806B","INSTANCE_FIELD":"E995B9","STATIC_FIELD":"C18BDF","CONSTANT":"C18BDF","ANNOTATION_NAME_ATTRIBUTES":"C18BDF","METADATA":"9294F5","OPERATION_SIGN":"C5CAD6","PARENTHS":"AEB6C5","BRACES":"AEB6C5","BRACKETS":"AEB6C5","COMMA":"AEB6C5","DOT":"AEB6C5","BAD_CHARACTER":"FCFCFC","DART_CONSTRUCTOR":"64D9DC"}
SN=list(S)

CANONICAL_COLORS={"00000000","121111","131211","141414","181818","1D6267","201F1D","242321","244B75","252936","26757B","284D7A","292825","292925","29292518","29292520","29292540","29292560","2A2926","2B6748","2D2C28","2E735D","302F2C","315E91","347553","34755324","35342F","3D3C37","41413D","426F9F","4B4A45","4D4C47","50504A","55544F","595852","5B5A54","5F5E58","62615B","64D3DB","64D9DC","66655F","696861","6A6963","70407F","716F69","72C9FF","737C8D","73AFFF","77766F","77766F66","79500E","79541A","854A92","8796A520","8796A526","8796A540","898881","8BE3D8","8C5C13","8E8D86","91E7EA","9294F5","973340","98651A","986B1C88","9CC8FF","A09F98","A58BFF","A93645","A9364524","AAA99F","AEB6C5","B64A55","B7B6AE","C18BDF","C3C2BB","C5CAD6","C7C6BF","CFCEC7","D0CFC9","D1D0CA","D2D1CB","D2D7DD","D5D3CD","D5D4CE","D7D6D0","D8A8F0","D9D8D2","DAD9D3","DEDDD8","DFE6F0","DFEAE1","E0DFD9","E1E0DA","E2E1DB","E2E1DC","E4E3DD","E6A5C7","E6EDF4","E7E6E0","E8EAF0","E995B9","E9E8E2","EAD28F","F0E4C2","F0EFEA","F1F0EC","F2B879","F2E8D7","F39A86","F4EDDE","F7E8E8","FCFCFC","FCFCFC18","FCFCFC1A","FCFCFC22","FCFCFC24","FCFCFC2E","FCFCFC30","FCFCFC33","FCFCFC3D","FCFCFC40","FCFCFC44","FCFCFC48","FCFCFC55","FCFCFC66","FCFCFC70","FCFCFC77","FCFCFC88","FCFCFC99","FCFCFCBB","FCFCFCCB","FF6B78","FF806B","FF8B75","FF9A91","FFD09A","FFFFFF"}
ROOT_COLORS={
 "IRIQODE Dark":{"CONSOLE_BACKGROUND_KEY":"121111","CONSOLE_NORMAL_OUTPUT":"FCFCFC","CONSOLE_ERROR_OUTPUT":"FF6B78","CONSOLE_SYSTEM_OUTPUT":"737C8D","CONSOLE_USER_INPUT":"FCFCFC","CONSOLE_RANGE_TO_EXECUTE":"302F2C","CONSOLE_BLACK_OUTPUT":"252936","CONSOLE_RED_OUTPUT":"FF806B","CONSOLE_GREEN_OUTPUT":"64D3DB","CONSOLE_YELLOW_OUTPUT":"F2B879","CONSOLE_BLUE_OUTPUT":"73AFFF","CONSOLE_MAGENTA_OUTPUT":"C18BDF","CONSOLE_CYAN_OUTPUT":"64D3DB","CONSOLE_WHITE_OUTPUT":"E8EAF0","CONSOLE_GRAY_OUTPUT":"737C8D","ADDED_LINES_COLOR":"64D3DB","MODIFIED_LINES_COLOR":"F2B879","DELETED_LINES_COLOR":"FF6B78","DOC_COMMENT_GUIDE":"737C8D","DOC_COMMENT_LINK":"64D3DB","ERROR_STRIPE_COLOR":"FF6B78","LINE_NUMBER_ON_CARET_ROW_COLOR":"FCFCFC","SOFT_WRAP_SIGN_COLOR":"FCFCFC66","VISUAL_INDENT_GUIDE":"FCFCFC2E","NOTIFICATION_BACKGROUND":"181818","TOOLTIP":"181818","DIFF_SEPARATORS_BACKGROUND":"141414","DIFF_SEPARATORS_TOP_BORDER":"FCFCFC33","RECENT_LOCATIONS_SELECTION":"2A2926","TAB_UNDERLINE":"FCFCFC88","TAB_UNDERLINE_INACTIVE":"FCFCFC55","SELECTED_TEARLINE_COLOR":"FCFCFC88","TEARLINE_COLOR":"FCFCFC33","SEPARATOR_BELOW_COLOR":"FCFCFC33","METHOD_SEPARATORS_COLOR":"FCFCFC33","FILESTATUS_ADDED":"64D3DB","FILESTATUS_MODIFIED":"F2B879","FILESTATUS_DELETED":"FF6B78","FILESTATUS_COPIED":"73AFFF","FILESTATUS_RENAMED":"73AFFF","FILESTATUS_MERGED":"C18BDF","FILESTATUS_UNKNOWN":"737C8D"},
 "IRIQODE Light":{"CONSOLE_BACKGROUND_KEY":"E9E8E2","CONSOLE_NORMAL_OUTPUT":"292925","CONSOLE_ERROR_OUTPUT":"A93645","CONSOLE_SYSTEM_OUTPUT":"62615B","CONSOLE_USER_INPUT":"292925","CONSOLE_RANGE_TO_EXECUTE":"D2D7DD","CONSOLE_BLACK_OUTPUT":"292925","CONSOLE_RED_OUTPUT":"A93645","CONSOLE_GREEN_OUTPUT":"347553","CONSOLE_YELLOW_OUTPUT":"8C5C13","CONSOLE_BLUE_OUTPUT":"315E91","CONSOLE_MAGENTA_OUTPUT":"854A92","CONSOLE_CYAN_OUTPUT":"26757B","CONSOLE_WHITE_OUTPUT":"292925","CONSOLE_GRAY_OUTPUT":"716F69","ADDED_LINES_COLOR":"2B6748","MODIFIED_LINES_COLOR":"8C5C13","DELETED_LINES_COLOR":"A93645","DOC_COMMENT_GUIDE":"62615B","DOC_COMMENT_LINK":"315E91","ERROR_STRIPE_COLOR":"A93645","LINE_NUMBER_ON_CARET_ROW_COLOR":"3D3C37","SOFT_WRAP_SIGN_COLOR":"898881","VISUAL_INDENT_GUIDE":"D1D0CA","NOTIFICATION_BACKGROUND":"F0EFEA","TOOLTIP":"F0EFEA","DIFF_SEPARATORS_BACKGROUND":"E2E1DB","DIFF_SEPARATORS_TOP_BORDER":"B7B6AE","RECENT_LOCATIONS_SELECTION":"D5D4CE","TAB_UNDERLINE":"55544F","TAB_UNDERLINE_INACTIVE":"A09F98","SELECTED_TEARLINE_COLOR":"55544F","TEARLINE_COLOR":"B7B6AE","SEPARATOR_BELOW_COLOR":"B7B6AE","METHOD_SEPARATORS_COLOR":"D0CFC9","FILESTATUS_ADDED":"2B6748","FILESTATUS_MODIFIED":"8C5C13","FILESTATUS_DELETED":"A93645","FILESTATUS_COPIED":"315E91","FILESTATUS_RENAMED":"315E91","FILESTATUS_MERGED":"854A92","FILESTATUS_UNKNOWN":"62615B"}
}
def explicit_hex_values(value):
 if isinstance(value,dict):
  for v in value.values(): yield from explicit_hex_values(v)
 elif isinstance(value,list):
  for v in value: yield from explicit_hex_values(v)
 elif isinstance(value,str) and re.fullmatch(r"#[0-9A-Fa-f]{6}(?:[0-9A-Fa-f]{2})?",value):
  yield value.upper()

def fail(s):print("ERROR: "+s,file=sys.stderr);raise SystemExit(1)
def js(p):
 try:return json.loads(p.read_text())
 except Exception as e:fail(str(e))
def xs(p):
 try:return ET.parse(p).getroot()
 except Exception as e:fail(str(e))
p=xs(R/"META-INF/plugin.xml")
if p.findtext("id")!="com.icrmahin.iriqode" or p.findtext("depends")!="com.intellij.modules.platform":fail("Plugin ID/dependency wrong")
e=p.find("./extensions[@defaultExtensionNs='com.intellij']")
if e is None:fail("com.intellij registrations missing")
providers={x.attrib.get("id"):x.attrib.get("path") for x in e.findall("./themeProvider")}
bundled={x.attrib.get("id"):x.attrib.get("path") for x in e.findall("./bundledColorScheme")}
allkeys=None;snaps={}
for n,s in V.items():
 t=js(s["json"])
 if t.get("name")!=n or t.get("dark") is not s["dark"]:fail(n+": name/dark mismatch")
 ep="/"+str(s["xml"].relative_to(R)).replace("\\","/")
 if t.get("editorScheme")!=ep:fail(n+": editorScheme path wrong")
 c,u=t.get("colors"),t.get("ui")
 for hx in explicit_hex_values(t):
  if hx[1:] not in CANONICAL_COLORS:fail(n+": non-IRIQODE color "+hx)
 if not isinstance(c,dict) or not isinstance(u,dict):fail(n+": missing named colors/UI")
 if set(u)-K:fail(n+": unsupported theme keys")
 if allkeys is None:allkeys=set(u)
 elif allkeys!=set(u):fail("Dark/light UI keys differ")
 for key,a in u.items():
  if a not in c or not re.fullmatch(r"#[0-9A-Fa-f]{6}(?:[0-9A-Fa-f]{2})?",c[a]):fail(n+": invalid color alias at "+key)
 if providers.get(s["pid"])!=s["pp"] or bundled.get(n)!=s["sp"]:fail(n+": provider or bundled scheme registration mismatch")
 x=xs(s["xml"])
 if x.attrib.get("name")!=n or x.attrib.get("parent_scheme")!=s["parent"]:fail(n+": scheme name/base incorrect")
 a,cols=x.find("attributes"),x.find("colors")
 if a is None or cols is None:fail(n+": missing scheme elements")
 for g in ("TEXT","DEFAULT_TEXT"):
  d=a.findall(f"./option[@name='{g}']")
  if len(d)!=1:fail(n+": duplicate/missing "+g)
  v=d[0].find("./value")
  bg=None if v is None else v.find("./option[@name='BACKGROUND']")
  fg=None if v is None else v.find("./option[@name='FOREGROUND']")
  if bg is None or bg.attrib.get("value")!=s["bg"] or fg is None or fg.attrib.get("value")!=s["fg"]:fail(n+": editor canvas mismatch")
 ex={"CARET_COLOR":s["caret"],"CARET_ROW_COLOR":s["row"],"SELECTION_BACKGROUND":s["sel"],"SELECTION_FOREGROUND":s["selfg"],"LINE_NUMBERS_COLOR":s["line"],"GUTTER_BACKGROUND":s["gutter"],"EDITOR_GUTTER_BACKGROUND":s["gutter"],"DOCUMENTATION_COLOR":s["doc"],"INDENT_GUIDE":s["indent"],"SELECTED_INDENT_GUIDE":s["is"],"RIGHT_MARGIN_COLOR":s["margin"],"WHITESPACES":s["ws"]}
 for k,v in ex.items():
  o=cols.find(f"./option[@name='{k}']")
  if o is None or o.attrib.get("value")!=v:fail(n+": "+k+" mismatch")
 for k,v in ROOT_COLORS[n].items():
  o=cols.find(f"./option[@name='{k}']")
  if o is None or o.attrib.get("value")!=v:fail(n+": missing or incorrect root color "+k)
 for o in x.iter("option"):
  value=o.attrib.get("value","").upper()
  if re.fullmatch(r"[0-9A-F]{6}(?:[0-9A-F]{2})?",value) and value not in CANONICAL_COLORS:
   fail(n+": XML contains non-IRIQODE color "+value)
 for k,v in S.items():
  matches=a.findall(f"./option[@name='{k}']")
  if len(matches)!=1:fail(n+": missing or duplicate syntax token "+k)
  o=matches[0].find("./value/option[@name='FOREGROUND']")
  if o is None or o.attrib.get("value")!=v:fail(n+": syntax color "+k+" changed")
  bad=a.find("./option[@name='BAD_CHARACTER']/value")
  badbg=None if bad is None else bad.find("./option[@name='BACKGROUND']")
  if badbg is None or badbg.attrib.get("value")!="FF6B78":fail(n+": bad-character background missing")
 for name in ("LINE_COMMENT","BLOCK_COMMENT","DOC_COMMENT","DEFAULT_LINE_COMMENT","DEFAULT_BLOCK_COMMENT","DEFAULT_DOC_COMMENT"):
  f=a.find(f"./option[@name='{name}']/value/option[@name='FONT_TYPE']")
  if f is None or f.attrib.get("value")!="2":fail(n+": comments must remain italic: "+name)
 snaps[n]={z:ET.tostring(o,encoding="unicode") for z in SN for o in a.findall(f"./option[@name='{z}']")}
if snaps["IRIQODE Dark"]!=snaps["IRIQODE Light"]:fail("Dark/light syntax maps differ")
print(f"Validated both variants, {len(allkeys)} supported UI keys, named colors, provider/scheme registrations, editor canvases and syntax parity.")
