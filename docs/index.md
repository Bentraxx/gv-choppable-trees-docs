# Start Here

**GV Choppable Trees** brings realistic, replicated tree felling to procedural trees made with Epic's
**Procedural Vegetation Editor (PVE)** and placed with PCG in Unreal Engine 5.8 and 5.9.

Hold the axe button, cut a notch into the trunk, and the tree falls with physics, leaves a stump and breaks into
logs you can pick up. Everything is server-authoritative and works in multiplayer. An editor tool makes your own
trees choppable with a right-click.

**Get it on Fab:** [GV Choppable Trees – Realistic Felling for Procedural PVE Trees (Multiplayer)](https://www.fab.com/listings/bd0cfacf-ab7f-42ea-81a6-f45ba071da54)

![GV Choppable Trees - chopping a notch into a pine trunk](assets/images/hero.jpg)

## Features

- Notch that grows around the trunk where you hit it (real geometry, 12 segments, 12 stages)
- Falling tree with physics, cut and natural stumps, logs sized to the trunk, wood chips and sounds
- Hold-to-chop animation (own motion capture), third and first person, two-handed axe
- Log pickup with a simple wood counter
- Multiplayer: notch, felling, stumps, logs and pickup are replicated (tested with a listen server and clients)
- Felled trees grow back after a time you set (or never)
- Chop from any source - axe, explosion or your own logic - with [one Blueprint call](own-level.md#chopping-trees-from-your-own-blueprints)
- Editor tool in the Content Browser context menu: **Check**, **Make Choppable** and **Register Pack Data**
  (one click for [Greenleaf Vision tree packs](gv-tree-packs.md) with ready-made chop data for 248 trees)
- Works with [selected Quixel Megaplants trees](megaplant-trees.md) and your own skeletal PVE trees
- Packaged games contain only the trees that are used in your maps

## Quick start

1. Enable the plugin (**Edit > Plugins > GV Choppable Trees**) and restart the editor.
   *Procedural Vegetation Editor* and *Python Editor Script Plugin* are enabled with it.
2. In your project settings, enable **"Nanite Foliage (Experimental)"** - always required.
3. Turn on **Show Plugin Content** in the Content Browser settings.
4. Open `GVChoppableTrees Content/Maps/GV_ChoppableTrees_Demo` and press **Play**.
5. Walk to the tree, hold the **left mouse button** until it falls, press **E** at a log to pick it up.

## What to read next

<div class="grid cards" markdown>

-   :material-download: **[Requirements and installation](requirements.md)**

    Engine version, required plugins and what Greenleaf Vision packs need.

-   :material-map: **[Adding tree felling to your own level](own-level.md)**

    Character, chop tree manager and placing choppable trees with PCG.

-   :material-pine-tree: **[Making your own trees choppable](editor-tool.md)**

    The editor tool: Check, Make Choppable and Register Pack Data.

-   :material-lifebuoy: **[Troubleshooting](troubleshooting.md)**

    The most common problems and how to solve them.

</div>

!!! info "Unreal Engine 5.8 and 5.9"
    This documentation covers both versions. Where the 5.8 version differs, it is marked with an
    **Unreal Engine 5.8** box.
