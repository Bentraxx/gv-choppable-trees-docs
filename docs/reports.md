# Reading the tool reports

Reports are sorted by **what you have to do**. Empty sections are left out.

**Make Choppable**

```
Make Choppable - 3 tree(s): 1 as a rebuilt tree, 1 as it is, 1 not choppable
CHOPPABLE AS A REBUILT TREE - place the rebuilt tree instead of the original:
   Tree_Baltic_Pine_01_C   ->  Tree_Baltic_Pine_01_C_Chop   (trunk foot straightened)
                               in /Game/GVChoppableTrees/ProjectData/Megaplant/Chop/Tree_Baltic_Pine/

CHOPPABLE AS IT IS - nothing to change:
   Tree_Baltic_Pine_01_A

NOT CHOPPABLE:
   Tree_Baltic_Pine_01_D   trunk diameter too small: 12.7 cm (minimum 23.0 cm)
```

**Make Choppable (Skip Rebuilt Trees)** lists the trees it did not convert under *SKIPPED - would be rebuilt*.

<figure markdown="span">
  ![A Make Choppable report with rebuilt trees, refused trees and warnings.](assets/images/report-make-choppable.png){ loading=lazy }
  <figcaption>A Make Choppable report with rebuilt trees, refused trees and warnings.</figcaption>
</figure>

**Check** uses the same words and adds:

- *PACK DATA AVAILABLE* - the tree comes with ready-made chop data: use **Register Pack Data**.
- *ALREADY CHOPPABLE* - nothing to do (for rebuilt trees the report names the rebuilt tree).

**Register Pack Data**

```
Register Pack Data - 315 tree(s): 32 registered, 235 without pack data, 48 not choppable
CHOPPABLE AS IT IS - registered, nothing to change:
   SK_GV_Conifer_TypeA_012_Dense   (DA_ChopTreeSet_GVConiferPresets)
NOT PREPARED - Make Choppable possible:
   SK_GV_Conifer_TypeA_Dead_001
NOT CHOPPABLE:
   SK_GV_Conifer_TypeA_001         pack data: excluded by the author
```

- *CHOPPABLE AS IT IS* - registered, ready to chop.
- *NOT PREPARED* - the pack has no chop data for this tree (for example variants the pack author did not prepare,
    or trees that are not from a Greenleaf Vision pack). You can try *Make Choppable* on them, but they are not tested
    by the pack author. Selecting a whole pack folder is fine; such trees are simply listed here.
- *NOT CHOPPABLE* - the pack author excluded the tree (the reason is shown).

<figure markdown="span">
  ![A Register Pack Data report.](assets/images/report-register.png){ loading=lazy }
  <figcaption>A Register Pack Data report.</figcaption>
</figure>

Register Pack Data loads only the skeletal meshes of the choppable trees (to read their bark material); excluded
and not prepared trees are not loaded.

Warnings - things you should look at, for example "edge rings differ ... check the notch visually" - are listed at
the end. Notes about things the tool handled automatically are written to the report file only.

<figure markdown="span">
  ![Why the warning about low branches matters: branches that reach into the chop zone are cut with the notch (the tree is still choppable).](assets/images/low-branches.jpg){ loading=lazy }
  <figcaption>Why the warning about low branches matters: branches that reach into the chop zone are cut with the notch (the tree is still choppable).</figcaption>
</figure>
