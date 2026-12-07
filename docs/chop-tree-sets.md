# Chop Tree Sets

A **Chop Tree Set** (`PDA_ChopTreeSet`) holds the chop data of one tree source (one pack or library): the tree
meshes, their fall meshes, stumps, notch data, and the material mapping (bark material -> chop material -> notch ring
material). The tool creates and fills the sets; you normally do not edit them by hand.

<figure markdown="span">
  ![A Chop Tree Set: per tree the skeletal mesh, fall mesh, stumps and notch data.](assets/images/chop-tree-set.png){ loading=lazy }
  <figcaption>A Chop Tree Set: per tree the skeletal mesh, fall mesh, stumps and notch data.</figcaption>
</figure>

| Setting | Default | Meaning |
|---|---|---|
| `SetName` | - | Display name. |
| `Enabled` | on | Off: the manager ignores the set and its trees are not packaged. |
| `CookAllTrees` | off | Off: a packaged game contains only the trees of this set that are placed in cooked maps. On: all trees of the set are packaged - use this if you spawn trees at runtime by path. |

The manager finds all sets of the project automatically (`AutoFindChopTreeSets`), also in packaged games.
