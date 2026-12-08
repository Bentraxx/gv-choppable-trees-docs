# Making your own trees choppable

Right-click **skeletal mesh trees** or **folders** in the Content Browser and open **GV Choppable Trees**:

<figure markdown="span">
  ![The GV Choppable Trees menu in the Content Browser.](assets/images/menu.png){ loading=lazy }
  <figcaption>The <em>GV Choppable Trees</em> menu in the Content Browser.</figcaption>
</figure>

| Command | What it does | Changes assets? |
|---|---|---|
| **Check** | Tells you for every tree whether it can be made choppable, and how. | No |
| **Make Choppable** | Converts the trees: measures the trunk, builds stumps and trunk pieces, chop materials, the trunk collider if needed, and registers the trees in a Chop Tree Set. Trees that can only be made choppable by rebuilding them are rebuilt (see [As it is, or rebuilt](editor-tool.md#as-it-is-or-rebuilt)). | Yes (only in `/Game/GVChoppableTrees/ProjectData`) |
| **Make Choppable (Skip Rebuilt Trees)** | The same, but trees that would be rebuilt to straighten the trunk foot or with adjusted graph settings are skipped and listed in the report. Trees whose PVE graph differs from the shipped tree are still rebuilt. Useful to convert a whole library quickly; the skipped trees can be converted later with *Make Choppable*. **Unreal Engine 5.9 only** (not shown in 5.8). | Yes (only in `/Game/GVChoppableTrees/ProjectData`) |
| **Register Pack Data** | **Only for Greenleaf Vision tree packs**, which ship ready-made chop data (`<Pack>/Data/ST_ChopData`, stumps, colliders). Only registers the trees - no measuring, nothing is rebuilt, takes seconds. Run it once per pack (select the pack folder). For all other trees use *Make Choppable*. | Yes (only the Chop Tree Set) |
| **Cancel Running Job** | Stops a running job after the current step. | - |

When a folder is selected, all skeletal meshes below it are processed; branch, twig and foliage parts of Nanite
assemblies are skipped automatically. To process only some trees, select them (or their folders) yourself.
**Static mesh trees are not supported:** the menu is not shown for them, and folders skip them.

Jobs run in the background: the editor stays usable, progress is shown in the Output Log. Long PVE exports (big
trees) can take a few minutes per tree. At the end a report window opens; the report is also saved as a text file
in `Saved/GVChoppableTrees/Reports/` of your project.

<figure markdown="span">
  ![Progress while a job runs.](assets/images/progress.png){ loading=lazy }
  <figcaption>Progress while a job runs.</figcaption>
</figure>

**Your original assets are never changed.** Everything the tool creates goes to
`/Game/GVChoppableTrees/ProjectData/<Source>/` in your project (see [Where things are](where-things-are.md)).

## What makes a tree choppable

The tool checks the shipped mesh first (cheap tests), before anything is exported:

- **Single trunk** with a trunk diameter of at least **23 cm** in the chop zone (setting `MinTrunkDiameter`).
- **Clean vertex rings** around the trunk in the chop zone (about 0.7 - 1.7 m), as procedural trees (PVE, Megaplant,
    Greenleaf Vision) have them. The notch meets the tree exactly on these rings.
- An **upright trunk foot**. If the foot leans or is curved and the tree comes with its **PVE graph**, *Make
    Choppable* straightens the foot in a copy of the graph and **rebuilds** the tree (the crown stays unchanged).
- No branches or assemblies hanging down into the chop zone (warning below 2.5 m).

<figure markdown="span">
  ![Check tells you for every tree whether and how it can be made choppable.](assets/images/report-check.png){ loading=lazy }
  <figcaption><em>Check</em> tells you for every tree whether and how it can be made choppable.</figcaption>
</figure>

Some trees need special graph settings; these are stored in the **tree profile table** (see [Tree profiles](settings.md#tree-profiles)).
The plugin ships profiles for the Megaplant library trees.

## As it is, or rebuilt

Most trees become choppable **as they are** - you keep using the same tree in your levels and PCG graphs.

Some trees can only be made choppable by **rebuilding** them from their PVE graph. The tool then builds a new
version of the tree (`<tree>_Chop`):

- **trunk foot straightened** - the foot was leaning or curved, or
- **adjusted graph settings** - its profile changes graph values (for example fewer vertices around the trunk or a
    higher start of low assemblies), or
- **PVE graph differs from the shipped tree** - the PVE graph no longer produces the shipped tree (for example after you edited the
    graph).

Rebuilding takes several minutes per tree. The rebuilt tree is saved in
`/Game/GVChoppableTrees/ProjectData/<Source>/Chop/<Species>/`. **Place it instead of the original** in your levels
and PCG graphs - only the rebuilt tree is choppable. After *Make Choppable* the Content Browser selects the rebuilt
trees for you.

<figure markdown="span">
  ![Rebuilt trees (..._Chop) with their PVE graph copy in ProjectData/<Source>/Chop/.](assets/images/rebuilt-trees.png){ loading=lazy }
  <figcaption>Rebuilt trees (<code>..._Chop</code>) with their PVE graph copy in <code>ProjectData/&lt;Source&gt;/Chop/</code>.</figcaption>
</figure>

To convert many trees quickly, use **Make Choppable (Skip Rebuilt Trees)**: it skips trees that would be rebuilt to
straighten the trunk foot or with adjusted graph settings and lists them, so you can convert them later. Trees whose
PVE graph differs from the shipped tree are still rebuilt; all other trees are converted as they are.

!!! info "Unreal Engine 5.8"
    Rebuilding a tree needs the scripting interface of the Procedural Vegetation Editor, which exists from Unreal
    Engine 5.9. In 5.8 trees are never rebuilt: trees that would need it are refused with *"needs Unreal Engine 5.9
    or newer (PVE graph)"*, and *Make Choppable (Skip Rebuilt Trees)* is not shown. Trees with Nanite foliage
    assemblies (Megaplants) get a static mesh copy of their skeletal mesh with the same assemblies.
    Greenleaf Vision packs are not affected - their chop data is ready-made (*Register Pack Data*).

## Choppable Megaplant trees

These trees of the Quixel **Megaplant library** were tested with *Make Choppable* and felled in game:

| Megaplant tree | UE 5.8 | UE 5.9 |
|---|:---:|:---:|
| Aleppo Pine 01_A | - | yes (rebuilt) |
| Aleppo Pine 01_B | yes | yes |
| Aleppo Pine 01_C | yes | yes |
| Baltic Pine 01_A | yes | yes |
| Baltic Pine 01_B | yes | yes |
| Baltic Pine 01_C | - | yes (rebuilt) |
| Black Alder 01_D | - | yes (rebuilt) |
| Black Poplar 01_A | - | yes (rebuilt) |
| English Oak Forest 01_A | yes | yes |
| European Beech 01_A | yes | yes |
| European Beech 01_B | yes | yes |
| Japanese Cypress 01_A | yes | yes |
| Japanese Cypress 01_B | - | yes (rebuilt) |
| Japanese Cypress 01_C | - | yes (rebuilt) |
| Norway Spruce 01_A | - | yes (rebuilt) |
| Norway Spruce 01_C | - | yes (rebuilt) |

**8 trees in Unreal Engine 5.8, 16 in 5.9.** Trees marked *rebuilt* need a straightened trunk foot or adjusted graph
settings, which only the 5.9 version can do (see above).

The other library trees are refused - most of them are young, thin trees (trunk diameter below 23 cm) or have more
than one trunk. Run **Check** on a tree or folder to see the reason for every tree.
