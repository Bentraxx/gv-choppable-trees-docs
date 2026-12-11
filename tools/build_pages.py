"""Erzeugt die Doku-Seiten (docs/*.md) aus der Plugin-Doku.

Quelle (Master): Plugins/GVChoppableTrees/Docs/GVChoppableTrees_Documentation.md (5.9).
Die Unterschiede der 5.8-Fassung werden hier als Hinweise eingefuegt (PATCHES).
Aufruf:  .venv\\Scripts\\python tools\\build_pages.py   (aus Docs/Website)
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SRC = ROOT / "Plugins/GVChoppableTrees/Docs/GVChoppableTrees_Documentation.md"
OUT = Path(__file__).resolve().parents[1] / "docs"

# Kapitelnummer -> (Datei, Seitentitel)
PAGES = {
    "1": ("overview.md", "Overview"),
    "2": ("requirements.md", "Requirements and installation"),
    "3": ("demo-map.md", "Demo map"),
    "4": ("own-level.md", "Adding tree felling to your own level"),
    "5": ("editor-tool.md", "Making your own trees choppable"),
    "6": ("reports.md", "Reading the tool reports"),
    "7": ("chop-tree-sets.md", "Chop Tree Sets"),
    "8": ("settings.md", "Settings"),
    "9": ("packaging.md", "Packaging your game"),
    "10": ("multiplayer.md", "Multiplayer"),
    "11": ("where-things-are.md", "Where things are"),
    "12": ("limitations.md", "Limitations and performance"),
    "13": ("troubleshooting.md", "Troubleshooting"),
    "14": ("credits.md", "Credits"),
}

NOTE_58 = '!!! info "Unreal Engine 5.8"\n'

# (alter Text, neuer Text) - jede Ersetzung muss genau einmal greifen
PATCHES = [
    ("**Engine:** Unreal Engine 5.9, Windows (Win64).",
     "**Engine:** Unreal Engine 5.8 or 5.9, Windows (Win64). Fab delivers the matching plugin version for your engine; "
     "the 5.9 version adds extra features (marked in this documentation)."),
    ("The tool also uses PVE graphs to straighten or rebuild PVE trees. |",
     "The tool also uses PVE graphs to straighten or rebuild PVE trees (Unreal Engine 5.9 only). |"),
    ("marked *Experimental* in UE 5.9.", "marked *Experimental* in UE 5.8 and 5.9."),
    ("the skipped trees can be converted later with *Make Choppable*. |",
     "the skipped trees can be converted later with *Make Choppable*. **Unreal Engine 5.9 only** (not shown in 5.8). |"),
    ("- Straightening and rebuilding need the tree's **PVE graph** next to the mesh.",
     "- Straightening and rebuilding need the tree's **PVE graph** next to the mesh and are **only available in Unreal\n"
     "  Engine 5.9**. In 5.8 trees that need it are refused; fewer Megaplants library trees are choppable than in 5.9."),
    # Unterabschnitt von 4.2: auf der Website ist 4.2 eine "##"-Ueberschrift -> eine Ebene darunter
    ("#### Chopping trees from your own Blueprints", "### Chopping trees from your own Blueprints"),
    # Megaplants-Absatz der Plugin-Doku: auf der Website auf die eigene Seite verlinken (5.8: nur 6 Baeume)
    ("The list with links to the\nMegaplants assets on Fab is in the online documentation (Setup > Quixel Megaplants trees).",
     "Which trees work in\nUnreal Engine 5.8 and 5.9, with links to the Megaplants assets on Fab: see [Quixel Megaplants trees](megaplant-trees.md)."),
]

# Nur Website (Plugin-Zip bleibt unveraendert, 08.12.2026): Megaplant-Liste + Blueprint-Aufruf ChopTree
MEGAPLANT_PAGE = """These trees of the Quixel **Megaplants library** were tested with *Make Choppable* and felled in game.
Unlike the [Greenleaf Vision tree packs](gv-tree-packs.md), Megaplants do not ship chop data: select the listed trees in the
Content Browser and run **Make Choppable** yourself (see [Making trees choppable](editor-tool.md)).

!!! tip "Select single trees, not the whole library"
    Running *Check* or *Make Choppable* on the whole `Megaplant_Library` folder loads every tree in it, and trees
    that are not cached yet are built first - this can take a very long time. Select only the trees you need.

## Choppable Megaplants trees

| Megaplants asset on Fab | Tree (asset name) | UE 5.8 | UE 5.9 |
|---|---|:---:|:---:|
| [Megaplants: Aleppo Pine](https://www.fab.com/listings/a441387b-c3e0-4982-82c4-5f661ccca6dd) | `Tree_Aleppo_Pine_01_A` | - | yes (rebuilt) |
|  | `Tree_Aleppo_Pine_01_B` | - | yes (rebuilt) |
|  | `Tree_Aleppo_Pine_01_C` | - | yes (rebuilt) |
| [Megaplants: Baltic Pine](https://www.fab.com/listings/a2b04e81-5075-479f-a9d2-4940022f330a) | `Tree_Baltic_Pine_01_A` | yes | yes |
|  | `Tree_Baltic_Pine_01_B` | yes | yes |
|  | `Tree_Baltic_Pine_01_C` | - | yes (rebuilt) |
| [Megaplants: Black Alder](https://www.fab.com/listings/9257b627-e37a-4112-82c7-4a99c1a8aec6) | `Tree_Black_Alder_01_D` | - | yes (rebuilt) |
| [Megaplants: Black Poplar](https://www.fab.com/listings/6b22075c-53b6-4973-a6a5-9f4ccd6a72a8) | `Tree_Black_Poplar_01_A` | - | yes (rebuilt) |
|  | `Tree_Black_Poplar_01_B` | - | yes (rebuilt) |
| [Megaplants: English Oak](https://www.fab.com/listings/83642c38-7661-4df1-8629-0422e1898d26) | `Tree_English_Oak_Forest_01_A` | yes | yes |
| [Megaplants: European Beech](https://www.fab.com/listings/cefe5722-9c31-4aa2-9ee2-e5426610d5e6) | `Tree_European_Beech_01_A` | yes | yes |
|  | `Tree_European_Beech_01_B` | yes | yes |
| [Megaplants: Japanese Cypress](https://www.fab.com/listings/0843f3cf-41c1-4980-b46a-3df5742ddaef) | `Tree_Japanese_Cypress_01_A` | yes | yes |
|  | `Tree_Japanese_Cypress_01_B` | - | yes (rebuilt) |
|  | `Tree_Japanese_Cypress_01_C` | - | yes (rebuilt) |
| [Megaplants: Norway Spruce](https://www.fab.com/listings/f87364c9-10a2-4834-8566-a0291c717758) | `Tree_Norway_Spruce_01_A` | - | yes (rebuilt) |
|  | `Tree_Norway_Spruce_01_C` | - | yes (rebuilt) |

**17 trees in Unreal Engine 5.9, 6 in 5.8.** Trees marked *rebuilt* need a straightened trunk foot or adjusted graph
settings, which only the 5.9 version can do (see [As it is, or rebuilt](editor-tool.md#as-it-is-or-rebuilt)). The tool saves a rebuilt tree as `<asset name>_Chop` - place it instead of the original. Click a Megaplants name to open the asset on Fab.

!!! info "Tested versions"
    This list was tested with the Megaplants assets available in December 2026 (Unreal Engine 5.8 and 5.9). Epic Games
    may change the Megaplants trees or the Procedural Vegetation Editor in future engine versions, which can affect
    whether a tree is choppable. If a tree from this list no longer works after an engine or asset update, run
    **Check** on it to see the reason and let us know on [Discord](https://discord.gg/MRJsRPE) - the tree profiles will
    be updated with a plugin update where possible.

## Trees that are not in the list

The other library trees are refused - most of them are young, thin trees (trunk diameter below 23 cm) or have more
than one trunk. Run **Check** on a single tree to see the reason.
"""

CHOP_CALL = """
## Chopping trees from your own Blueprints

The axe is only one way to fell a tree. Any source - an explosion, a rocket, a vehicle or your own game logic - can
damage a tree with **one call** on the manager:

`BP_ChopTreeManager` > **ChopTree** (`HitComponent`, `HitItem`, `Damage`, `HitOrigin`)

| Input | Meaning |
|---|---|
| `HitComponent` | The trunk collider component that was hit (from a hit result, or one of the manager's `ColliderComps`). |
| `HitItem` | Instance index of the trunk collider (hit result *Hit Item*). |
| `Damage` | Damage of this hit. One axe hit does 25, a tree falls at `MaxHealth` (375). A value of `MaxHealth` or more fells the tree at once. |
| `HitOrigin` | World location of the source. The notch opens on this side and the tree falls away from it. |

Call it **on the server** (for example behind *Has Authority*). Notch, falling tree, stump and logs are replicated
to all clients as with the axe.

**Example - an explosion fells all trees in a radius:** get the manager (*Get Actor Of Class* `BP_ChopTreeManager`),
loop over its `ColliderComps`, and for every instance whose location is within the radius call
`ChopTree(Component, InstanceIndex, 100000, ExplosionLocation)`.
"""

# Zusaetzliche Bloecke am Ende eines Abschnitts (Ueberschrift -> Text)
APPEND = {
    "1. Overview": NOTE_58 +
        "    The 5.8 version has the same gameplay, Greenleaf Vision pack support and editor tool, except that the tool\n"
        "    cannot rebuild trees from their PVE graph in 5.8 (see [As it is, or rebuilt](editor-tool.md#as-it-is-or-rebuilt)).\n",
    "5.2 As it is, or rebuilt": NOTE_58 +
        "    Rebuilding a tree needs the scripting interface of the Procedural Vegetation Editor, which exists from Unreal\n"
        "    Engine 5.9. In 5.8 trees are never rebuilt: trees that would need it are refused with *\"needs Unreal Engine 5.9\n"
        "    or newer (PVE graph)\"*, and *Make Choppable (Skip Rebuilt Trees)* is not shown. Trees with Nanite foliage\n"
        "    assemblies (Megaplants) get a static mesh copy of their skeletal mesh with the same assemblies.\n"
        "    Greenleaf Vision packs are not affected - their chop data is ready-made (*Register Pack Data*).\n",
}


# Bilder (nur Website, die Plugin-Doku bleibt ohne Bilder): Seite -> [(Text einer Zeile, Bild, Unterschrift)].
# Das Bild kommt nach der (genau einen) Zeile, die den Text enthaelt. Bilder: tools/make_doc_images.py.
FIGURES = {
    "requirements.md": [
        ("**Open Project Settings** there, or search for *Nanite Foliage*", "nanite-foliage.png",
         "Project Settings > Engine - Rendering > Nanite: <em>Nanite Foliage (Experimental)</em> must be on."),
        ("go to **Edit > Plugins**, search for *GV Choppable Trees*", "plugins-window.png",
         "GV Choppable Trees in the Plugins window (Edit > Plugins)."),
        ("enable **Show Plugin Content**", "show-plugin-content.png",
         "Content Browser settings (gear icon): <em>Plugin Content</em> must be ticked."),
    ],
    "demo-map.md": [
        ("tree grows back after 15 seconds in the demo map.", "demo-map-hud.jpg",
         "The demo map: the hint <em>Hold LMB to chop</em> and the wood counter."),
    ],
    "own-level.md": [
        ("**World Settings > GameMode Override**", "gamemode-override.png",
         "World Settings: GameMode Override = <code>GM_ChopDemo</code>."),
        ("(including the axe mesh on `hand_r`", "character-components.png",
         "The two components <code>ChopGatherer</code> and <code>ChopTool</code> of <code>BP_ChopCharacter</code>."),
        ("the level does not matter.", "manager-in-level.png",
         "<code>BP_ChopTreeManager</code> in the demo map and its settings."),
        ("it belongs to.", "trunk-collider.jpg",
         "The invisible trunk collider (<code>SMC_..._Trunk</code>), shown with the Player Collision view mode."),
        ("- **Own graphs:** spawn", "pcg-graphs.png",
         "The PCG graphs of a Greenleaf Vision pack: <code>..._TrunkCollision</code> and <code>..._TrunkCollision_Choppable</code>."),
        ("- **Own graphs:** spawn", "pcg-graph.png",
         "<code>Wind_Example_PCG_TrunkCollision</code>: each tree is spawned together with its trunk collider; "
         "graph parameters <code>Trees</code> and <code>Colliders</code>."),
        ("graph spawns them.", "stumps.png",
         "Stumps of a pack (<code>SM_ChopStump...</code>) - open them once so they are cached."),
    ],
    "editor-tool.md": [
        ("Right-click **skeletal mesh trees** or **folders**", "menu.png",
         "The <em>GV Choppable Trees</em> menu in the Content Browser."),
        ("in `Saved/GVChoppableTrees/Reports/` of your project.", "progress.png",
         "Progress while a job runs."),
        ("- No branches or assemblies hanging down into the chop zone", "report-check.png",
         "<em>Check</em> tells you for every tree whether and how it can be made choppable."),
        ("trees for you.", "rebuilt-trees.png",
         "Rebuilt trees (<code>..._Chop</code>) with their PVE graph copy in <code>ProjectData/&lt;Source&gt;/Chop/</code>."),
    ],
    "reports.md": [
        ("**Make Choppable (Skip Rebuilt Trees)** lists", "report-make-choppable.png",
         "A Make Choppable report with rebuilt trees, refused trees and warnings."),
        ("- *NOT CHOPPABLE* - the pack author excluded the tree", "report-register.png",
         "A Register Pack Data report."),
        ("Notes about things the tool handled automatically", "low-branches.jpg",
         "Why the warning about low branches matters: branches that reach into the chop zone are cut with the notch "
         "(the tree is still choppable)."),
    ],
    "chop-tree-sets.md": [
        ("The tool creates and fills the sets", "chop-tree-set.png",
         "A Chop Tree Set: per tree the skeletal mesh, fall mesh, stumps and notch data."),
    ],
    "settings.md": [
        ("| `ChopTreeSets` | empty |", "settings-manager.png", "Settings of <code>BP_ChopTreeManager</code>."),
        ("`AC_ChopTool` on the character holds", "settings-chop-tool.png",
         "<code>ChopTool</code> selected in <code>BP_ChopCharacter</code>: damage, trace and the chop sequence."),
        ("| `SkeletonResolution` |", "tree-profiles.png", "The plugin's tree profile table <code>DT_ChopTreeProfiles</code>."),
    ],
    "where-things-are.md": [
        ("| `Python` | The editor tool |", "plugin-blueprints.png", "The plugin's Blueprints."),
        ("`<Source>` is the pack or library", "projectdata.png",
         "<code>GVChoppableTrees/ProjectData</code> in your project, one folder per source."),
    ],
}


def figure(img, caption):
    alt = re.sub(r"<[^>]+>", "", caption).replace("&lt;", "<").replace("&gt;", ">")
    return (f'<figure markdown="span">\n  ![{alt}](assets/images/{img}){{ loading=lazy }}\n'
            f"  <figcaption>{caption}</figcaption>\n</figure>\n")


def add_figures(fname, text):
    lines = text.split("\n")
    for anchor, img, caption in reversed(FIGURES.get(fname, [])):
        hits = [i for i, l in enumerate(lines) if anchor in l]
        assert len(hits) == 1, f"{fname}: Bild-Anker nicht genau einmal: {anchor}"
        # nach dem Absatz / der Tabelle / dem Listenpunkt einfuegen (naechste Leerzeile)
        i = hits[0]
        while i + 1 < len(lines) and lines[i + 1].strip() and not lines[i + 1].startswith(("- ", "#")):
            i += 1
        lines[i + 1:i + 1] = [""] + figure(img, caption).rstrip("\n").split("\n")
    return "\n".join(lines)


def slug(text):
    """GitHub/MkDocs-Anker: klein, ohne Satzzeichen, Leerzeichen -> '-'."""
    s = re.sub(r"[^\w\- ]", "", text.strip().lower())
    return s.replace(" ", "-")


def strip_num(title):
    return re.sub(r"^\d+(\.\d+)*\.?\s+", "", title)


def blockquote_to_admonition(text):
    """'> **Important:** ...' -> warning, sonstige '> ...'-Bloecke -> note."""
    out, lines, i = [], text.split("\n"), 0
    while i < len(lines):
        m = re.match(r"^(\s*)> ?(.*)$", lines[i])
        if not m:
            out.append(lines[i]); i += 1; continue
        ind, block = m.group(1), []
        while i < len(lines) and re.match(r"^" + re.escape(ind) + r"> ?", lines[i]):
            block.append(re.sub(r"^" + re.escape(ind) + r"> ?", "", lines[i])); i += 1
        first = block[0]
        if first.startswith("**Important:**"):
            block[0] = first.replace("**Important:** ", "", 1)
            out.append(ind + '!!! warning "Important"')
        elif first.startswith("**about"):  # Kernaussage Bone-Limit
            out.append(ind + '!!! abstract "Budget"')
        else:
            out.append(ind + "!!! note")
        out += [ind + "    " + b if b else "" for b in block]
    return "\n".join(out)


def main():
    text = SRC.read_text(encoding="utf-8").replace("\r\n", "\n")
    for old, new in PATCHES:
        assert text.count(old) == 1, f"Patch greift nicht genau einmal: {old[:60]}"
        text = text.replace(old, new)

    # In Kapitel zerlegen
    parts = re.split(r"^## (\d+)\. (.+)$", text, flags=re.M)
    chapters = {parts[i]: (parts[i + 1], parts[i + 2]) for i in range(1, len(parts), 3)}

    # Anker-Tabelle: alter Anker -> neue Seite#Anker
    links = {}
    for num, (title, body) in chapters.items():
        page = PAGES[num][0]
        links[slug(f"{num}. {title}")] = page
        for sub in re.findall(r"^### (.+)$", body, flags=re.M):
            links[slug(sub)] = f"{page}#{slug(strip_num(sub))}"

    def fix_links(body):
        def rep(m):
            target = links.get(m.group(2))
            assert target, f"Unbekannter Anker: {m.group(2)}"
            label = m.group(1)
            if re.fullmatch(r"\d+(\.\d+)?", label):  # [5.2] -> Titel des Ziels
                label = next(strip_num(s) for s in [*(f"{n}. {t}" for n, (t, _) in chapters.items()),
                             *(h for _, b in chapters.values() for h in re.findall(r"^### (.+)$", b, flags=re.M))]
                             if s.startswith(label + " ") or s.startswith(label + ". "))
            return f"[{label}]({target})"
        return re.sub(r"\[([^\]]+)\]\(#([^)]+)\)", rep, body)

    OUT.mkdir(exist_ok=True)
    for num, (title, body) in chapters.items():
        fname, ptitle = PAGES[num]
        body = body.strip().removesuffix("---").strip()
        # Unterkapitel: Nummer weg, mit Anhaengen an 5.2
        segs = re.split(r"^### (.+)$", body, flags=re.M)
        new = segs[0].strip() + "\n"
        if f"{num}. {title}" in APPEND:
            new += "\n" + APPEND[f"{num}. {title}"]
        for j in range(1, len(segs), 2):
            sub, sbody = segs[j], segs[j + 1].strip()
            new += f"\n## {strip_num(sub)}\n\n{sbody}\n"
            if sub in APPEND:
                new += "\n" + APPEND[sub]
        if num == "14":
            new = new.replace("Copyright Greenleaf Vision. All Rights Reserved.", "").rstrip() + "\n"
        # Listen-Fortsetzungen: GitHub reicht 2 Leerzeichen, MkDocs braucht 4
        new = re.sub(r"^  (?=\S)", "    ", new, flags=re.M)
        new = add_figures(fname, fix_links(blockquote_to_admonition(new)))
        (OUT / fname).write_text(f"# {ptitle}\n\n{new}", encoding="utf-8")
        print("geschrieben:", fname)
    (OUT / "megaplant-trees.md").write_text("# Quixel Megaplants trees\n\n" + MEGAPLANT_PAGE, encoding="utf-8")
    print("geschrieben: megaplant-trees.md")


if __name__ == "__main__":
    main()
