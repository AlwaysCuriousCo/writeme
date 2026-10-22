#!/usr/bin/env python3
"""Package the Boost skills as a portable ChatGPT and Codex plugin."""

import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "resources/boost/skills"
CLAUDE_MANIFEST = ROOT / ".claude-plugin/plugin.json"
OUTPUT = ROOT / "dist/writeme.zip"


def main() -> None:
    claude = json.loads(CLAUDE_MANIFEST.read_text(encoding="utf-8"))
    names = [Path(path).name for path in claude["skills"]]
    if len(names) != len(set(names)):
        raise ValueError("Duplicate skill names in the Claude manifest")
    available = {path.parent.name for path in SOURCE.glob("*/SKILL.md")}
    if set(names) != available:
        raise ValueError(f"Claude manifest and skill folders differ: {set(names) ^ available}")
    codex = json.loads((ROOT / ".codex-plugin/plugin.json").read_text(encoding="utf-8"))
    if codex["version"] != claude["version"]:
        raise ValueError("Claude and Codex plugin versions differ")

    plugin = {key: value for key, value in claude.items() if key != "skills"}
    plugin["$schema"] = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
    plugin["extensions"] = {
        "com.openai": {
            "interface": {
                "displayName": "writeme",
                "shortDescription": "Plain writing and docs",
                "longDescription": "Write and edit plain prose, maintain repository documentation and ADRs, and update in-app guides. Repository tasks require access to the relevant files.",
                "developerName": "Always Curious",
                "category": "Productivity",
                "capabilities": ["Edit prose", "Maintain documentation"],
                "composerIcon": "./assets/plugin-icon.svg",
                "logo": "./assets/plugin-icon.svg",
            }
        }
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(OUTPUT, "w", ZIP_DEFLATED) as archive:
        archive.writestr("plugin.json", json.dumps(plugin, indent=2) + "\n")
        archive.write(ROOT / "assets/plugin-icon.svg", "assets/plugin-icon.svg")
        for name in names:
            folder = SOURCE / name
            if not (folder / "SKILL.md").is_file():
                raise FileNotFoundError(folder / "SKILL.md")
            for path in sorted(folder.rglob("*")):
                if path.is_file():
                    archive.write(path, Path("skills") / name / path.relative_to(folder))

    print(OUTPUT)


if __name__ == "__main__":
    main()
