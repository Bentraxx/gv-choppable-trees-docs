# FAQ

Questions people asked after the release, on YouTube, Reddit, X and Discord.

**General**

- [Can I make my own PVE trees choppable?](#can-i-make-my-own-pve-trees-choppable)
- [What does PVE mean here?](#what-does-pve-mean-here)
- [Does it work in first person?](#does-it-work-in-first-person)
- [Can I use my own effects and sounds?](#can-i-use-my-own-effects-and-sounds)

**Chopping**

- [Can two players chop the same tree from opposite sides?](#can-two-players-chop-the-same-tree-from-opposite-sides)
- [What if my character stands higher or lower than the tree?](#what-if-my-character-stands-higher-or-lower-than-the-tree)
- [Do felled trees grow back?](#do-felled-trees-grow-back)
- [Does the stump stay after the tree falls? Does it keep the notch I chopped?](#does-the-stump-stay-after-the-tree-falls-does-it-keep-the-notch-i-chopped)
- [Why does the falling trunk end in a point while the stump is flat?](#why-does-the-falling-trunk-end-in-a-point-while-the-stump-is-flat)

**Not included (yet)**

- [Does the fall direction take slope or the lean of the tree into account?](#does-the-fall-direction-take-slope-or-the-lean-of-the-tree-into-account)
- [Do the branches move when the tree hits the ground?](#do-the-branches-move-when-the-tree-hits-the-ground)
- [Does it use Chaos Destruction?](#does-it-use-chaos-destruction)

## General

### Can I make my own PVE trees choppable?

Yes, if they are **skeletal mesh trees** with a **single trunk** of at least **23 cm** diameter, no branches or
assemblies hanging into the chop zone and an **upright trunk foot**. Trees built with the Procedural Vegetation
Editor have the clean vertex rings around the trunk that the notch needs by default.

Right-click the trees in the Content Browser, run **Check** first, then **Make Choppable**, and place them with PCG
as usual. Your original assets are never changed. In **Unreal Engine 5.9** the tool can also rebuild trees with a
leaning trunk foot from their PVE graph; in 5.8 those trees are refused. Static mesh trees and multi-trunk trees are
not supported.

Details: [Making trees choppable](editor-tool.md#what-makes-a-tree-choppable).

### What does PVE mean here?

**PVE** is the **Procedural Vegetation Editor** in Unreal Engine, Epic's tool for building trees procedurally - not
"player versus environment". The plugin works with skeletal PVE trees placed with PCG: the
[Greenleaf Vision tree packs](gv-tree-packs.md), [selected Quixel Megaplants trees](megaplant-trees.md) and your own
PVE trees that pass the [tool's check](editor-tool.md).

### Does it work in first person?

Yes. The demo character switches between first and third person (**V**, right stick press on a gamepad). Chopping
itself is a component (`AC_ChopTool`) plus [one Blueprint call](own-level.md#chopping-trees-from-your-own-blueprints),
so it also works with your own character and camera.

### Can I use my own effects and sounds?

Yes. The wood chips (Niagara) and the hit sound are set on the `AC_ChopTool` component (*Hit Effect*, *Hit Sound*).
Swap in your own assets there.

## Chopping

### Can two players chop the same tree from opposite sides?

Yes. Each player cuts a notch on the side they are standing on, and the hits of both players count for the same tree,
so it comes down faster. The tree falls **away from the player who lands the last hit**. Everything is replicated -
all players see the same notches and the same fall.

### What if my character stands higher or lower than the tree?

The notch always sits at the tree's **fixed felling height**. When a tree is made choppable, the tool measures the
trunk and places the notch zone on a clean part of it. Where exactly the axe hits does not change the height of the
notch - only the side you chop from matters.

The hit is detected with a horizontal trace at the character's body height, and at the start of chopping the
character glides into the right chop position in front of the trunk. Your character should therefore stand roughly
level with the trunk. If it stands far above it (for example on a rock), the trace misses the trunk and nothing
happens.

### Do felled trees grow back?

They can. By default, a felled tree grows back at the same spot after a set time. You choose the time with `RespawnDelay` on the
`BP_ChopTreeManager` in your level (300 s by default, the demo map uses 15 s), or set it to **0** so felled trees
never come back. The tree simply reappears, even if someone is looking. See [Settings](settings.md#chop-tree-manager).

### Does the stump stay after the tree falls? Does it keep the notch I chopped?

The stump stays where the tree stood until the tree grows back (`RespawnDelay`, 300 s by default, 0 = never).

The stump is a **prebuilt mesh**, not the notch you chopped. By default (`NaturalStumps` on in `BP_ChopTreeManager`)
it is an axe-felled stump with a break edge that is turned towards the fall direction; with `NaturalStumps` off it is
a flat cut. Once the tree has fallen, the trunk breaks into logs you can pick up.

### Why does the falling trunk end in a point while the stump is flat?

The stump is a prebuilt mesh, and the falling tree is cut in its material, which tapers the end a bit. The trees
are Nanite meshes: Nanite is what lets dense, detailed forests run at all, but Nanite foliage cannot be reshaped at
runtime, so carving the exact notch into the falling tree is not possible for now.

## Not included (yet)

### Does the fall direction take slope or the lean of the tree into account?

No. The tree always falls away from the side it was chopped from (the player who lands the last hit), which keeps
it predictable for players. Lean and slope affecting the fall are an idea for a future update.

### Do the branches move when the tree hits the ground?

No. The tree falls as a static mesh, so the branches do not move. Physics on the branches was planned, but was too
expensive for the first release - bigger trees can have many bones, and it adds up fast with many falling trees,
especially in multiplayer. A lighter version where the crown springs a bit on impact may come in a future update.

### Does it use Chaos Destruction?

No. The fall uses regular physics instead of Chaos fracture. That keeps it light enough for large forests and
multiplayer, where every falling tree and log is replicated.
