"""Erzeugt docs/gv-tree-packs.md (faellbare Baeume je Greenleaf-Vision-Pack).

Quelle: tools/pack_trees.json = SK-Verweise der PCG-Graphen Wind_Example_PCG_TrunkCollision(_High)_Choppable
(aus der Asset Registry des 5.9-Projekts gelesen, 09.12.2026; abgeglichen mit den Stuempfen der 5.8-Packs: 248).
Aufruf (aus Docs/Website):  .venv\\Scripts\\python tools\\make_pack_page.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "docs" / "gv-tree-packs.md"
PACKS_URL = "https://bit.ly/3YhEj1z"

# Ordner -> (Anzeigename, Hinweis)
PACKS = [
    ("GVBroadleafParkPresets", "GV Broadleaf Park Presets", ""),
    ("GVBroadleafPresets", "GV Broadleaf Presets", ""),
    ("GVConiferPresets", "GV Conifer Presets", ""),
    ("GVEnglishOakPresets", "GV English Oak Presets", ""),
    ("GVPineEUPresets", "GV Pine EU Presets", ""),
    ("GVPinePresets", "GV Pine WA Presets", ""),
    ("GVSprucePresets", "GV Spruce Presets", "Low and High versions"),
    ("GVSycamoreMaplePresets", "GV Sycamore Maple Presets", ""),
]


def main():
    data = json.loads((HERE / "pack_trees.json").read_text(encoding="utf-8"))
    total = sum(len(v) for v in data.values())
    lines = [
        "# Greenleaf Vision tree packs",
        "",
        f"**{total} trees in 8 Greenleaf Vision tree packs** ship with ready-made chop data: notch data, stumps and "
        "trunk colliders are already in the pack. Select the pack folder in the Content Browser and run "
        "**Register Pack Data** once - done in seconds, nothing is measured or rebuilt "
        "(see [Making trees choppable](editor-tool.md)).",
        "",
        "Every pack also contains the PCG graph `Wind_Example_PCG_TrunkCollision_Choppable`, which places exactly "
        "these trees together with their trunk colliders.",
        "",
        '!!! info "Pack version"',
        "    The chop data is part of the **Unreal Engine 5.8 version** of the packs. Packs that also support UE 5.7 "
        "ship the chop data and the trunk collision only in their 5.8 version.",
        "",
        f"The packs are sold separately - [browse the tree packs on Fab]({PACKS_URL}).",
        "",
        "## Overview",
        "",
        "| Pack | Choppable trees |",
        "|---|---:|",
    ]
    for folder, name, note in PACKS:
        n = len(data[folder])
        lines.append(f"| {name}{' (' + note + ')' if note else ''} | {n} |")
    lines += [f"| **Total** | **{total}** |", "", "## Choppable trees per pack", "",
              "Click a pack to see its choppable trees (skeletal mesh names as in the Content Browser).", ""]
    for folder, name, _ in PACKS:
        trees = data[folder]
        lines.append(f'??? note "{name} - {len(trees)} trees"')
        if folder == "GVSprucePresets":
            low = [t for t in trees if "_low_" in t]
            high = [t for t in trees if "_low_" not in t]
            lines.append(f"    **Low ({len(low)}):** " + ", ".join(f"`{t}`" for t in low))
            lines.append("")
            lines.append(f"    **High ({len(high)}):** " + ", ".join(f"`{t}`" for t in high)
                         + " - placed by `Wind_Example_PCG_TrunkCollision_High_Choppable`")
        else:
            lines.append("    " + ", ".join(f"`{t}`" for t in trees))
        lines.append("")
    lines += [
        "## Trees that are not in the list",
        "",
        "The other trees of a pack are not choppable - mostly because the trunk is too thin (below 23 cm), the tree "
        "has more than one trunk, or there is no clean trunk section in the chop zone.",
        "",
    ]
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print("geschrieben:", OUT, total)


if __name__ == "__main__":
    main()
