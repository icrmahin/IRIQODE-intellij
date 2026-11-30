#!/usr/bin/env python3
"""Validate the IRIQODE theme descriptors without requiring an IDE download."""
import json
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
    if not isinstance(value, str) or not value.startswith("#"):
        fail(f"Invalid UI color value for {key}: {value!r}")

try:
    scheme = ET.parse(scheme_path).getroot()
    plugin = ET.parse(plugin_path).getroot()
except (OSError, ET.ParseError) as exc:
    fail(f"Invalid XML descriptor: {exc}")

if scheme.tag != "scheme" or scheme.attrib.get("name") != "IRIQODE":
    fail("Editor scheme root/name is invalid.")
if plugin.findtext("id") != "com.icrmahin.iriqode":
    fail("Plugin ID does not match the project.")
provider = plugin.find("./extensions/themeProvider")
if provider is None or provider.attrib.get("path") != "/IRIQODE.theme.json":
    fail("Theme provider registration is missing or incorrect.")

print(f"Validated {len(ui)} UI colors, editor scheme XML, and plugin registration.")
