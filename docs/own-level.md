# Adding tree felling to your own level

You need three things in a level: a **character that can chop**, the **chop tree manager**, and **choppable trees
placed with PCG**.

## Character and game mode

The quickest way is the demo setup:

- **World Settings > GameMode Override** = `GM_ChopDemo` (uses `BP_ChopCharacter`).

<figure markdown="span">
  ![World Settings: GameMode Override = GM_ChopDemo.](assets/images/gamemode-override.png){ loading=lazy }
  <figcaption>World Settings: GameMode Override = <code>GM_ChopDemo</code>.</figcaption>
</figure>

To use **your own character** instead, add the two components of `BP_ChopCharacter` to it and copy its input setup:

| Component | Purpose |
|---|---|
| `AC_ChopTool` | Hold-to-chop sequence, hit trace, notch and felling requests to the server, chips and hit sound |
| `AC_ChopGatherer` | Log pickup and wood counter (HUD `WBP_ChopHUD`) |

Input assets are in `GVChoppableTrees Content/Input` (`IMC_Chop` with `IA_Chop` and `IA_ChopInteract`).
`IA_Chop` *Started* calls `ChopTool > StartHold`, *Completed* and *Canceled* call `StopHold`; `IA_ChopInteract`
*Started* calls the gatherer's pickup. Look at the Event Graph of `BP_ChopCharacter` for the exact wiring
(including the axe mesh on `hand_r` and the montage `AM_ChopSequence`).

<figure markdown="span">
  ![The two components ChopGatherer and ChopTool of BP_ChopCharacter.](assets/images/character-components.png){ loading=lazy }
  <figcaption>The two components <code>ChopGatherer</code> and <code>ChopTool</code> of <code>BP_ChopCharacter</code>.</figcaption>
</figure>

## Chop tree manager

Place **one** `BP_ChopTreeManager` in the level (`GVChoppableTrees Content/Blueprints`). It finds all Chop Tree Sets
of the project automatically, handles hits, notches, felling, stumps, logs and regrowth, and replicates them.
Its settings are described in [Chop tree manager](settings.md#chop-tree-manager).

The manager is **not** added automatically - without it nothing happens when the axe hits a tree. Its position in
the level does not matter.

<figure markdown="span">
  ![BP_ChopTreeManager in the demo map and its settings.](assets/images/manager-in-level.png){ loading=lazy }
  <figcaption><code>BP_ChopTreeManager</code> in the demo map and its settings.</figcaption>
</figure>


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

## Placing choppable trees with PCG

The system works with trees placed by a PCG graph: each tree is an instance of its skeletal mesh **plus** an
invisible trunk collider instance (`SMC_<tree>_Trunk`). The axe hits the collider; the manager looks up which tree
it belongs to.

<figure markdown="span">
  ![The invisible trunk collider (SMC_..._Trunk), shown with the Player Collision view mode.](assets/images/trunk-collider.jpg){ loading=lazy }
  <figcaption>The invisible trunk collider (<code>SMC_..._Trunk</code>), shown with the Player Collision view mode.</figcaption>
</figure>

- **Greenleaf Vision packs:** every pack has two ready-made graphs in `<Pack>/PCG/`:

    | Graph | Places |
    |---|---|
    | `Wind_Example_PCG_TrunkCollision` | **All** trees of the pack with trunk collision (choppable ones can be chopped, the others are only solid). |
    | `Wind_Example_PCG_TrunkCollision_Choppable` | **Only the choppable** trees of the pack (graph instance of the graph above). |

    Put one of them on a PCG Volume. Parameters:

    | Parameter | Meaning |
    |---|---|
    | `Trees` | The tree skeletal meshes (soft references - the graph does not load all trees when you open it). |
    | `Colliders` | The matching `SMC_<tree>_Trunk` meshes, **in the same order** as `Trees`. |
    | `Density` | Points per square meter of the surface sampler. |
    | `Density_Min` / `Density_Max` | Range of the density filter (0 - 1). |
    | `PointBounds` | Size of the points (spacing between trees). |

    !!! note
        The pack's plain `Wind_Example_PCG` graph places the trees **without** trunk collision - those trees cannot be
        chopped.
- **Your own trees:** use a copy of the demo graph `GVChoppableTrees Content/PCG/PCG_ChopDemo_Scale70` on a PCG Volume
    and set its parameters **Trees** (the choppable skeletal meshes) and **Colliders** (their `SMC_..._Trunk` meshes, in
    the same order). The demo graph scales the trees to about 70 %; change the scale in your copy if you want.
- **Own graphs:** spawn the tree skeletal mesh and its trunk collider static mesh at the same transform.

<figure markdown="span">
  ![The PCG graphs of a Greenleaf Vision pack: ..._TrunkCollision and ..._TrunkCollision_Choppable.](assets/images/pcg-graphs.png){ loading=lazy }
  <figcaption>The PCG graphs of a Greenleaf Vision pack: <code>..._TrunkCollision</code> and <code>..._TrunkCollision_Choppable</code>.</figcaption>
</figure>

<figure markdown="span">
  ![Wind_Example_PCG_TrunkCollision: each tree is spawned together with its trunk collider; graph parameters Trees and Colliders.](assets/images/pcg-graph.png){ loading=lazy }
  <figcaption><code>Wind_Example_PCG_TrunkCollision</code>: each tree is spawned together with its trunk collider; graph parameters <code>Trees</code> and <code>Colliders</code>.</figcaption>
</figure>

Only trees that are in a **Chop Tree Set** can be chopped. For trees made choppable with the tool this is done
automatically (see [Making your own trees choppable (editor tool)](editor-tool.md)); for Greenleaf Vision packs run
**Register Pack Data** once.

!!! warning "Important"
    if *Make Choppable* **rebuilds** a tree (see [As it is, or rebuilt](editor-tool.md#as-it-is-or-rebuilt)), place the rebuilt
    tree (`..._Chop`) - not the original.

## Before the first test: cache the meshes

When a tree falls, the plugin swaps the skeletal mesh instance for the tree's **static mesh** and places a **stump**.
If these meshes have never been built on your PC (no entry in the Derived Data Cache yet), the editor builds them at
that moment - for large Nanite trees this can **freeze the editor for 10 - 20 seconds at the first fall** of each tree
type. This happens only in the editor and only once per mesh; a packaged game contains the built meshes.
The tree can also appear **grey for a moment** at its first fall while its material shaders compile - this too
happens only in the editor and only once; a packaged game contains the compiled shaders.

To avoid it, let the editor build the meshes before you test: open (or place once) the static meshes of your
choppable trees and their stumps (`SM_ChopStump...`) so they are cached. Skeletal meshes are cached when the PCG
graph spawns them.

<figure markdown="span">
  ![Stumps of a pack (SM_ChopStump...) - open them once so they are cached.](assets/images/stumps.png){ loading=lazy }
  <figcaption>Stumps of a pack (<code>SM_ChopStump...</code>) - open them once so they are cached.</figcaption>
</figure>
