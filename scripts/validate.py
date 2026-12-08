#!/usr/bin/env python3
"""Validate both IRIQODE theme variants, UI keys, registrations and syntax parity."""
import json,re,sys,xml.etree.ElementTree as ET
from pathlib import Path
R=Path(__file__).resolve().parents[1]/"src/main/resources"
V={
"IRIQODE Dark":{"json":R/"themes/IRIQODE Dark.theme.json","xml":R/"colors/IRIQODE Dark.xml","dark":True,"parent":"Darcula","bg":"121111","fg":"FCFCFC","gutter":"121111","caret":"FF806B","sel":"302F2C","selfg":"FCFCFC","row":"141414","line":"FCFCFC66","doc":"181818","indent":"4A4949","is":"8A8A8A","margin":"FCFCFC33","ws":"FCFCFC24","pid":"com.icrmahin.iriqode.dark","pp":"/themes/IRIQODE Dark.theme.json","sp":"/colors/IRIQODE Dark"},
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
S={"KEYWORD":"A58BFF","NUMBER":"F2B879","STRING":"E6A5C7","FUNCTION_DECLARATION":"72C9FF","CLASS_NAME":"64D9DC","PARAMETER":"F39A86","LOCAL_VARIABLE":"FF806B","INSTANCE_FIELD":"E995B9","CONSTANT":"C18BDF","OPERATION_SIGN":"C5CAD6"}
SN=["KEYWORD","NUMBER","STRING","VALID_STRING_ESCAPE","INVALID_STRING_ESCAPE","LINE_COMMENT","BLOCK_COMMENT","DOC_COMMENT","FUNCTION_DECLARATION","FUNCTION_CALL","METHOD_DECLARATION","METHOD_CALL","CLASS_NAME","INTERFACE_NAME","PARAMETER","LOCAL_VARIABLE","INSTANCE_FIELD","STATIC_FIELD","CONSTANT","ANNOTATION_NAME_ATTRIBUTES","METADATA","OPERATION_SIGN","PARENTHS","BRACES","BRACKETS","COMMA","DOT"]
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
 for k,v in S.items():
  o=a.find(f"./option[@name='{k}']/value/option[@name='FOREGROUND']")
  if o is None or o.attrib.get("value")!=v:fail(n+": syntax color "+k+" changed")
 snaps[n]={z:ET.tostring(o,encoding="unicode") for z in SN for o in a.findall(f"./option[@name='{z}']")}
if snaps["IRIQODE Dark"]!=snaps["IRIQODE Light"]:fail("Dark/light syntax maps differ")
print(f"Validated both variants, {len(allkeys)} supported UI keys, named colors, provider/scheme registrations, editor canvases and syntax parity.")
