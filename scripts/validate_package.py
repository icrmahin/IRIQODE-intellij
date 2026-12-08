#!/usr/bin/env python3
"""Verify the dark-only theme and actual IRIQODE SVG assets in the distributable plugin ZIP."""
from io import BytesIO
import json
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile, BadZipFile

REQUIRED={
    "META-INF/plugin.xml",
    "themes/IRIQODE.theme.json",
    "colors/IRIQODE.xml",
    "icons/iriqode-icon-map.tsv",
}
archives=sorted(Path("build/distributions").glob("*.zip"))
if not archives:
    raise SystemExit("ERROR: no plugin ZIP was produced")

for archive in archives:
    try:
        with ZipFile(archive) as outer:
            for jar_name in (name for name in outer.namelist() if name.endswith(".jar")):
                try:
                    with ZipFile(BytesIO(outer.read(jar_name))) as jar:
                        names=set(jar.namelist())
                        if not REQUIRED.issubset(names):
                            continue
                        plugin=ET.fromstring(jar.read("META-INF/plugin.xml"))
                        extensions=plugin.find("./extensions[@defaultExtensionNs='com.intellij']")
                        if extensions is None:
                            raise ValueError("IntelliJ extensions missing in plugin JAR")
                        themes=extensions.findall("./themeProvider")
                        schemes=extensions.findall("./bundledColorScheme")
                        files=extensions.findall("./fileIconProvider")
                        folders=extensions.findall("./iconProvider")
                        if len(themes)!=1 or themes[0].attrib!={"id":"com.icrmahin.iriqode","path":"/themes/IRIQODE.theme.json"}:
                            raise ValueError("Expected exactly one IRIQODE theme provider")
                        if len(schemes)!=1 or schemes[0].attrib!={"id":"IRIQODE","path":"/colors/IRIQODE"}:
                            raise ValueError("Expected exactly one IRIQODE editor scheme")
                        if len(files)!=1 or len(folders)!=1:
                            raise ValueError("File/folder icon providers missing")

                        theme=json.loads(jar.read("themes/IRIQODE.theme.json"))
                        scheme=ET.fromstring(jar.read("colors/IRIQODE.xml"))
                        if theme.get("name")!="IRIQODE" or theme.get("dark") is not True:
                            raise ValueError("Plugin does not contain the single dark IRIQODE theme")
                        if theme.get("editorScheme")!="/colors/IRIQODE.xml" or scheme.attrib.get("name")!="IRIQODE":
                            raise ValueError("Editor scheme linkage mismatch")
                        if any("IRIQODE Light" in name or "IRIQODE Dark" in name for name in names):
                            raise ValueError("Legacy Light/Dark resources remain in the package")

                        rows=jar.read("icons/iriqode-icon-map.tsv").decode("utf-8").splitlines()
                        svg_paths=[]
                        for line in rows:
                            parts=line.split("\t")
                            if parts[0]=="I" and len(parts)==3:
                                svg_paths.append(parts[2].lstrip("/"))
                        if len(svg_paths)<350:
                            raise ValueError("Full-color icon-definition map is incomplete")
                        missing=[path for path in svg_paths if path not in names]
                        if missing:
                            raise ValueError("Referenced SVG assets missing from JAR: "+", ".join(missing[:8]))
                        file_count=sum(1 for name in names if name.startswith("icons/files/") and name.endswith(".svg"))
                        folder_count=sum(1 for name in names if name.startswith("icons/folders/") and name.endswith(".svg"))
                        if file_count<200 or folder_count<150:
                            raise ValueError(f"Packaged icon artwork incomplete: {file_count} file SVGs / {folder_count} folder SVGs")

                        print(f"Verified one dark theme, one editor scheme, {len(svg_paths)} icon definitions, {file_count} file SVGs and {folder_count} folder SVGs in {archive.name}.")
                        raise SystemExit(0)
                except BadZipFile:
                    continue
    except BadZipFile as error:
        raise SystemExit(str(error))

raise SystemExit("ERROR: IRIQODE resources were not found in the packaged plugin JAR")
