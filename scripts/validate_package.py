#!/usr/bin/env python3
"""Inspect both variants in the built plugin ZIP."""
from io import BytesIO
import json,xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile,BadZipFile
need={"META-INF/plugin.xml","themes/IRIQODE Dark.theme.json","themes/IRIQODE Light.theme.json","colors/IRIQODE Dark.xml","colors/IRIQODE Light.xml"}
v={"IRIQODE Dark":("themes/IRIQODE Dark.theme.json","colors/IRIQODE Dark.xml","com.icrmahin.iriqode.dark"),"IRIQODE Light":("themes/IRIQODE Light.theme.json","colors/IRIQODE Light.xml","com.icrmahin.iriqode.light")}
zips=sorted(Path("build/distributions").glob("*.zip"))
if not zips:raise SystemExit("ERROR: no plugin zip")
for zp in zips:
 try:
  with ZipFile(zp) as outer:
   for name in [x for x in outer.namelist() if x.endswith(".jar")]:
    try:
     with ZipFile(BytesIO(outer.read(name))) as jar:
      if not need.issubset(set(jar.namelist())):continue
      p=ET.fromstring(jar.read("META-INF/plugin.xml"));e=p.find("./extensions[@defaultExtensionNs='com.intellij']")
      if e is None:continue
      providers={x.attrib.get("id"):x.attrib.get("path") for x in e.findall("./themeProvider")}
      bundled={(x.attrib.get("id"),x.attrib.get("path")) for x in e.findall("./bundledColorScheme")}
      for label,(jp,xp,pid) in v.items():
       t=json.loads(jar.read(jp));s=ET.fromstring(jar.read(xp))
       if t.get("name")!=label or t.get("editorScheme")!="/"+xp:raise ValueError(label+" editor link")
       if providers.get(pid)!="/"+jp:raise ValueError(label+" provider")
       if (label,"/"+xp[:-4]) not in bundled:raise ValueError(label+" bundle")
       if s.attrib.get("name")!=label:raise ValueError(label+" scheme")
      print("Both IRIQODE variants verified in "+zp.name+" / "+name);raise SystemExit(0)
    except (BadZipFile,KeyError,json.JSONDecodeError,ET.ParseError):continue
 except BadZipFile as e:raise SystemExit(str(e))
raise SystemExit("ERROR: dual theme resources are not fully packaged")
