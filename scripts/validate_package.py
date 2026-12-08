#!/usr/bin/env python3
"""Verify the built plugin ZIP contains all linked IRIQODE theme resources."""
from io import BytesIO
import json
from pathlib import Path
import xml.etree.ElementTree as ET
from zipfile import BadZipFile, ZipFile

DISTRIBUTIONS = Path("build/distributions")
archives = sorted(DISTRIBUTIONS.glob("*.zip"))
if not archives:
    raise SystemExit("ERROR: no plugin ZIP found in build/distributions/")

required = {"META-INF/plugin.xml", "IRIQODE.theme.json", "IRIQODE.xml"}
validated = []

for archive_path in archives:
    try:
        with ZipFile(archive_path) as distribution:
            for jar_name in (name for name in distribution.namelist() if name.endswith(".jar")):
                try:
                    with ZipFile(BytesIO(distribution.read(jar_name))) as plugin_jar:
                        names = set(plugin_jar.namelist())
                        if not required.issubset(names):
                            continue
                        plugin_xml = ET.fromstring(plugin_jar.read("META-INF/plugin.xml"))
                        theme = json.loads(plugin_jar.read("IRIQODE.theme.json"))
                        if theme.get("editorScheme") != "/IRIQODE.xml":
                            continue
                        provider = plugin_xml.find("./extensions/themeProvider")
                        if provider is None or provider.attrib.get("path") != "/IRIQODE.theme.json":
                            continue
                        validated.append((archive_path.name, jar_name))
                        break
                except (BadZipFile, KeyError, json.JSONDecodeError, ET.ParseError):
                    continue
    except BadZipFile as exc:
        raise SystemExit(f"ERROR: invalid distribution ZIP {archive_path}: {exc}")

if not validated:
    raise SystemExit(
        "ERROR: plugin ZIP is missing plugin.xml, IRIQODE.theme.json, IRIQODE.xml, "
        "or their required resource links."
    )

for distribution, jar in validated:
    print(f"Validated packaged theme: {distribution} -> {jar}")
