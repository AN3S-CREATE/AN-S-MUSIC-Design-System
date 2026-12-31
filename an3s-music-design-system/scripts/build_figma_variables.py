"""Generate a Figma Variables import payload from tokens.an3s-music.json.

Every colour value is carried verbatim as an exact allowlisted hex string. Conversion to
Figma's 0-1 RGBA struct happens in the importer at sync time; no colour is invented here.
Run: .venv\\Scripts\\python.exe an3s-music-design-system\\scripts\\build_figma_variables.py
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
PKG = ROOT / "an3s-music-design-system"
SOURCE = PKG / "tokens" / "tokens.an3s-music.json"
OUT = PKG / "integrations" / "figma" / "tokens.an3s-music.figma-variables.json"


def walk(node: Any, prefix: str, out: list[dict[str, str]]) -> None:
    """Flatten W3C DTCG groups into verbatim token rows."""
    if not isinstance(node, dict):
        return
    if "$value" in node and "$type" in node:
        out.append(
            {
                "name": prefix,
                "type": str(node["$type"]),
                "value": str(node["$value"]),
                "description": str(node.get("$description", "")),
            }
        )
        return
    for key, value in node.items():
        if key.startswith("$"):
            continue
        walk(value, f"{prefix}.{key}" if prefix else key, out)


def main() -> None:
    tokens = json.loads(SOURCE.read_text(encoding="utf-8"))
    rows: list[dict[str, str]] = []
    walk(tokens["music"], "music", rows)
    payload = {
        "schema": "an3s-music-figma-variables-import/v1",
        "source": "tokens/tokens.an3s-music.json (W3C DTCG)",
        "parentAuthority": "an3s-design-system@7d2a913, Neon Night, 23 parent tokens unmodified",
        "conversionRule": (
            "Colour values are exact allowlisted hex strings; the sync importer converts "
            "each hex to Figma 0-1 RGBA without altering hue or luminance."
        ),
        "collections": [
            {"name": "AN3S Parent / Inherited", "modes": ["Neon Night"], "variables": []},
            {"name": "AN3S-Music / Additive", "modes": ["Neon Night"], "variables": rows},
        ],
    }
    parent = tokens["parent"]
    parent_rows: list[dict[str, str]] = []
    for token in parent["color"]["tokens"]:
        parent_rows.append(
            {
                "name": f"an3s.{token['name']}",
                "type": "color",
                "value": str(token["value"]),
                "description": str(token["usage"]),
            }
        )
    payload["collections"][0]["variables"] = parent_rows
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)} ({len(parent_rows)} parent + {len(rows)} variables)")


if __name__ == "__main__":
    main()
