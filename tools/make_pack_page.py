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

# Ordner -> (Fab-Name, Hinweis, Fab-Link) - Namen und Links wie auf greenleaf-vision.com/assets-on-fab (09.12.2026)
FAB = "https://www.fab.com/listings/"
PACKS = [
    ("GVBroadleafParkPresets", "GV Park Tree Presets", "", FAB + "e141228c-0db1-4560-9dbe-48067e8ba2d5"),
    ("GVBroadleafPresets", "GV Broadleaf Tree Presets", "", FAB + "4eed05d2-2422-4f3a-8e4b-dccd49bfb857"),
    ("GVConiferPresets", "GV Conifer Tree Presets", "", FAB + "6e350eca-0ed3-456f-9b14-c1bac08a2f3e"),
    ("GVEnglishOakPresets", "GV English Oak Tree Presets", "", FAB + "eba1cef5-671f-4420-99d1-2d2387b3fddc"),
    ("GVPineEUPresets", "GV Scots Pine Tree Presets", "", FAB + "6489c5a4-c7c1-43a2-add0-b0b7a8c9ef10"),
    ("GVPinePresets", "GV Pine Tree Presets", "", FAB + "7da7bd27-8562-49e8-9664-e2c504fc4b3c"),
    ("GVSprucePresets", "GV Spruce Tree Presets", "Low and High versions", FAB + "ef684b6d-1bd0-4ada-8ba8-c2b8a79f244d"),
    ("GVSycamoreMaplePresets", "GV Sycamore Maple Presets", "", FAB + "d2307c69-f1f6-4e4b-b12a-8fefb07ed937"),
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
        "    The chop data is part of the **Unreal Engine 5.8 and 5.9 versions** of the packs. Packs that also support "
        "UE 5.7 do not include the chop data and the trunk collision in their 5.7 version.",
        "",
        f"The packs are sold separately - [browse the tree packs on Fab]({PACKS_URL}).",
        "",
        "## Overview",
        "",
        "Click a pack name to open it on Fab.",
        "",
        "| Pack | Choppable trees |",
        "|---|---:|",
    ]
    for folder, name, note, url in PACKS:
        n = len(data[folder])
        lines.append(f"| [{name}]({url}){' (' + note + ')' if note else ''} | {n} |")
    lines += [f"| **Total** | **{total}** |", "", "## Choppable trees per pack", "",
              "Click a pack to see its choppable trees (skeletal mesh names as in the Content Browser).", ""]
    for folder, name, _, _ in PACKS:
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
