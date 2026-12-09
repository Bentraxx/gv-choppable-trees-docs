# Quixel Megaplant trees

These trees of the Quixel **Megaplant library** were tested with *Make Choppable* and felled in game.
Unlike the [Greenleaf Vision tree packs](gv-tree-packs.md), Megaplants do not ship chop data: select the listed trees in the
Content Browser and run **Make Choppable** yourself (see [Making trees choppable](editor-tool.md)).

!!! tip "Select single trees, not the whole library"
    Running *Check* or *Make Choppable* on the whole `Megaplant_Library` folder loads every tree in it, and trees
    that are not cached yet are built first - this can take a very long time. Select only the trees you need.

## Choppable Megaplant trees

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
settings, which only the 5.9 version can do (see [As it is, or rebuilt](editor-tool.md#as-it-is-or-rebuilt)).

## Trees that are not in the list

The other library trees are refused - most of them are young, thin trees (trunk diameter below 23 cm) or have more
than one trunk. Run **Check** on a single tree to see the reason.
