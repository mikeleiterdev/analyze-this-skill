"""Build the plugin and individual skill downloads from the same public files."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import json
import re

root = Path(__file__).resolve().parent
dist = root / "dist"
dist.mkdir(exist_ok=True)
files = ["plugin.json", ".claude-plugin/plugin.json", "README.md", "LICENSE"]
manifest = json.loads((root / files[0]).read_text())
manifest.pop("$schema")
if manifest != json.loads((root / files[1]).read_text()):
    raise ValueError("Plugin manifests disagree")
profile = (root / "skills/analyze-this/references/who-am-i.md").read_text()
if len(re.findall(r"^\[FILL THIS OUT\]", profile, re.M)) != 5:
    raise ValueError("Restore the blank public profile before building")


def archive(name, paths, prefix=""):
    with ZipFile(dist / (name + ".zip"), "w") as z:
        if prefix:
            folder = Path(paths[0]).parts[1]
            z.writestr(ZipInfo(folder + "/LICENSE"), (root / "LICENSE").read_bytes())
        for path in sorted(paths):
            info = ZipInfo(path.removeprefix(prefix))
            info.external_attr = 0o100644 << 16
            z.writestr(info, (root / path).read_bytes(), compress_type=ZIP_DEFLATED)


for skill, refs in {"analyze-this": ["who-am-i", "who-am-i-example"],
                    "skill-audit": ["structure"]}.items():
    paths = [f"skills/{skill}/{file}.md" for file in
             ["SKILL", "DESIGN"] + ["references/" + ref for ref in refs]]
    files.extend(paths)
    archive(skill, paths, "skills/")
archive("analyze-this-plugin", files)
