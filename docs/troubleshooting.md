# Troubleshooting

| Problem | Solution |
|---|---|
| The tree cannot be chopped. | Is the tree in a Chop Tree Set (*Check* says *ALREADY CHOPPABLE*; for Greenleaf Vision packs: did you run *Register Pack Data*)? If the tool **rebuilt** the tree, is the rebuilt `..._Chop` tree placed and not the original? Is a `BP_ChopTreeManager` in the level? Does the PCG graph place the trunk collider (`SMC_..._Trunk`) with the tree - the packs' plain `Wind_Example_PCG` does not, use `Wind_Example_PCG_TrunkCollision`? |
| The editor freezes for several seconds when a tree falls for the first time. | The tree's static mesh and stump are built at that moment because they were not cached yet. Only in the editor and only once per mesh - see [Before the first test: cache the meshes](own-level.md#before-the-first-test-cache-the-meshes). |
| Crash *"Assertion failed: TransformBufferOffset <= (1 << 22) - 1"*. | Too many different skinned trees in the level - see [How many different skinned trees fit in one level](limitations.md#how-many-different-skinned-trees-fit-in-one-level). |
| *Register Pack Data* lists trees under *NOT PREPARED*. | The pack has no chop data for them (variants the author did not prepare, or trees from other sources). Use the prepared trees, or try *Make Choppable*. |
| *"bark material ... belongs to the Chop Tree Set of ..."* | The tree and its bark material come from different packs (for example the tree was moved into another folder, or it uses the bark of another pack). Each set has its own notch data, so the tool refuses such a tree. Keep the tree in the same folder structure as its materials. |
| The *GV Choppable Trees* menu is missing. | Python Editor Script Plugin must be enabled; restart the editor. Right-click on skeletal meshes or folders. |
| *"Ensure condition failed: CurrentBranchPoints.Num() > 0"* while *Make Choppable* rebuilds a tree. | Harmless. This check comes from Epic's Procedural Vegetation Editor during the PVE export: a branch without points is skipped and the export continues. Click *Dismiss* - the rebuilt tree is not affected (seen with Japanese Cypress 01_C). |
| *Make Choppable* reports "needs a PVE graph". | The tree has to be re-exported but no PVE graph was found next to it. |
| A tree is missing in the packaged game. | It is not placed in a cooked map. Place it, or switch on `CookAllTrees` in its set. |
| The editor shows "Installing Python Dependencies" at every start. | This comes from other plugins that need Python packages; GV Choppable Trees does not install any. |
