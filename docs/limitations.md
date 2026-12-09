# Limitations and performance

- Trees must be **skeletal meshes** with a single trunk and clean vertex rings in the chop zone (procedural trees).
    Scanned or hand-modelled trees without such rings are refused by *Check*.
- Minimum trunk diameter 23 cm (adjustable, but the notch, stumps and animation are made for real trunks).
- Straightening and rebuilding need the tree's **PVE graph** next to the mesh and are **only available in Unreal
    Engine 5.9**. In 5.8 trees that need it are refused; fewer Megaplants library trees are choppable than in 5.9.
- Multi-trunk trees are not supported.
- Windows (Win64) only.

## How many different skinned trees fit in one level

This is an engine limit of skinned meshes with PVE Dynamic Wind, not of GV Choppable Trees - but it matters for
choppable forests, because choppable trees are skinned meshes.

The GPU skinning buffer stores **16 bone transforms per bone** of every **different** skinned tree in the level
(8 wind directions x current and previous frame). The engine allows about **4.19 million** of them
(22-bit offset). That gives a budget of roughly:

!!! abstract "Budget"
    **about 262,000 bones in total, summed over all *different* skinned tree meshes in the level.**

- **How often a tree is placed does not matter.** 1,000 copies of the same tree - in one or in many PCG volumes or
    partitions - count once.
- What counts is **how many different tree meshes** you use and **how many bones** each has. Procedural trees with
    Nanite foliage assemblies often have 4,000 - 14,000 bones, so the limit is reached with roughly 20 - 130 different
    tree types, depending on the trees.
- To see how close a level is to the limit, enter `stat SkinningSceneExtension` in the console: *Bone Transform
    Allocator Size* divided by 48 bytes must stay below about 4.19 million (about 200 MB).
- If the limit is exceeded, the editor or game **crashes** with
    `Assertion failed: TransformBufferOffset <= (1 << 22) - 1`.
- If you need many tree types in one level, prefer trees with fewer bones or split the world into levels / World
    Partition regions that are not loaded at the same time.

## Memory when saving many assets

Saving or validating hundreds of large tree assets at once (for example after a version upgrade) can run out of
memory. Turning off **Project Settings > Data Validation > Validate on Save** for such operations helps.
