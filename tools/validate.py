"""Offline checks for README assets, active SVG content, and project links."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
readme = (root / "README.md").read_text(encoding="utf-8")
assets = {p.relative_to(root).as_posix() for p in (root / "assets").rglob("*.svg")}
references = set(re.findall(r'assets/[\w./-]+\.svg', readme))
if assets != references:
    raise ValueError(f"Missing or unreferenced images: {assets ^ references}")
for asset in sorted(assets):
    svg = ET.parse(root / asset).getroot()
    if "viewBox" not in svg.attrib or not svg.findtext("{*}title"):
        raise ValueError(f"Missing accessible SVG metadata in {asset}")
    for node in svg.iter():
        if node.tag.rsplit("}", 1)[-1] in {"script", "foreignObject", "iframe", "image"}:
            raise ValueError(f"Unexpected embedded content in {asset}")
        for key, value in node.attrib.items():
            if key.startswith("on") or (key.endswith("href") and not value.startswith("#")):
                raise ValueError(f"Unexpected external resource or event in {asset}")
for alt in re.findall(r"!\[([^\]]*)\]", readme):
    if not alt.strip():
        raise ValueError("Image has an empty description")
sections = re.findall(r"^## (.+)$", readme, re.MULTILINE)
if sections != ["About Me", "Tech Stack", "Featured Projects", "Achievements", "Connect"]:
    raise ValueError("Unexpected profile section headings")
print(f"Validated {len(assets)} local SVG and {len(sections)} profile sections.")
