# Quixel Megaplant trees

These trees of the Quixel **Megaplant library** were tested with *Make Choppable* and felled in game.
Unlike the [Greenleaf Vision tree packs](gv-tree-packs.md), Megaplants do not ship chop data: select the listed trees in the
Content Browser and run **Make Choppable** yourself (see [Making trees choppable](editor-tool.md)).

!!! tip "Select single trees, not the whole library"
    Running *Check* or *Make Choppable* on the whole `Megaplant_Library` folder loads every tree in it, and trees
    that are not cached yet are built first - this can take a very long time. Select only the trees you need.

## Choppable Megaplant trees

| Megaplant asset on Fab | Tree (asset name) | UE 5.8 | UE 5.9 |
|---|---|:---:|:---:|
| [Megaplants: Aleppo Pine](https://www.fab.com/listings/a441387b-c3e0-4982-82c4-5f661ccca6dd) | `Tree_Aleppo_Pine_01_A` | - | yes (rebuilt) |
| [Megaplants: Aleppo Pine](https://www.fab.com/listings/a441387b-c3e0-4982-82c4-5f661ccca6dd) | `Tree_Aleppo_Pine_01_B` | yes | yes |
| [Megaplants: Aleppo Pine](https://www.fab.com/listings/a441387b-c3e0-4982-82c4-5f661ccca6dd) | `Tree_Aleppo_Pine_01_C` | yes | yes |
| [Megaplants: Baltic Pine](https://www.fab.com/listings/a2b04e81-5075-479f-a9d2-4940022f330a) | `Tree_Baltic_Pine_01_A` | yes | yes |
| [Megaplants: Baltic Pine](https://www.fab.com/listings/a2b04e81-5075-479f-a9d2-4940022f330a) | `Tree_Baltic_Pine_01_B` | yes | yes |
| [Megaplants: Baltic Pine](https://www.fab.com/listings/a2b04e81-5075-479f-a9d2-4940022f330a) | `Tree_Baltic_Pine_01_C` | - | yes (rebuilt) |
| [Megaplants: Black Alder](https://www.fab.com/listings/9257b627-e37a-4112-82c7-4a99c1a8aec6) | `Tree_Black_Alder_01_D` | - | yes (rebuilt) |
| [Megaplants: Black Poplar](https://www.fab.com/listings/6b22075c-53b6-4973-a6a5-9f4ccd6a72a8) | `Tree_Black_Poplar_01_A` | - | yes (rebuilt) |
| [Megaplants: English Oak](https://www.fab.com/listings/83642c38-7661-4df1-8629-0422e1898d26) | `Tree_English_Oak_Forest_01_A` | yes | yes |
| [Megaplants: European Beech](https://www.fab.com/listings/cefe5722-9c31-4aa2-9ee2-e5426610d5e6) | `Tree_European_Beech_01_A` | yes | yes |
| [Megaplants: European Beech](https://www.fab.com/listings/cefe5722-9c31-4aa2-9ee2-e5426610d5e6) | `Tree_European_Beech_01_B` | yes | yes |
| [Megaplants: Japanese Cypress](https://www.fab.com/listings/0843f3cf-41c1-4980-b46a-3df5742ddaef) | `Tree_Japanese_Cypress_01_A` | yes | yes |
| [Megaplants: Japanese Cypress](https://www.fab.com/listings/0843f3cf-41c1-4980-b46a-3df5742ddaef) | `Tree_Japanese_Cypress_01_B` | - | yes (rebuilt) |
| [Megaplants: Japanese Cypress](https://www.fab.com/listings/0843f3cf-41c1-4980-b46a-3df5742ddaef) | `Tree_Japanese_Cypress_01_C` | - | yes (rebuilt) |
| [Megaplants: Norway Spruce](https://www.fab.com/listings/f87364c9-10a2-4834-8566-a0291c717758) | `Tree_Norway_Spruce_01_A` | - | yes (rebuilt) |
| [Megaplants: Norway Spruce](https://www.fab.com/listings/f87364c9-10a2-4834-8566-a0291c717758) | `Tree_Norway_Spruce_01_C` | - | yes (rebuilt) |

**8 trees in Unreal Engine 5.8, 16 in 5.9.** Trees marked *rebuilt* need a straightened trunk foot or adjusted graph
settings, which only the 5.9 version can do (see [As it is, or rebuilt](editor-tool.md#as-it-is-or-rebuilt)). The tool saves a rebuilt tree as `<asset name>_Chop` - place it instead of the original. Click a Megaplant name to open the asset on Fab.

## Trees that are not in the list

The other library trees are refused - most of them are young, thin trees (trunk diameter below 23 cm) or have more
than one trunk. Run **Check** on a single tree to see the reason.
