# Packaging your game

- All Chop Tree Sets are cooked automatically - no project setting needed.
- **Only used trees are packaged:** when you cook, the plugin checks which trees of the sets are placed in the
    cooked maps (maps from the command line or *Project Settings > Packaging > Maps to cook*, the default maps,
    always-cook directories, World Partition actors). Trees that no cooked map uses are left out, together with their
    fall meshes, stumps and chop materials. The cook log lists this (category `LogGVChoppableTreesCook`), for example
    `DA_ChopTreeSet_Megaplant: cooking 13 of 15 trees`.
- Trees you spawn at runtime by path are not found this way: switch on **`CookAllTrees`** in their set. The command
    line switch `-GVChopCookAllTrees` or *Cook everything* in the packaging settings cook all trees of all sets.
- Sets with `Enabled` off are not packaged at all.
