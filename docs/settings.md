# Settings



## Chop tree manager

Select the `BP_ChopTreeManager` in your level:

| Setting | Default | Meaning |
|---|---|---|
| `RespawnDelay` | 300 s | Seconds until a felled tree grows back. 0 = never. (The demo map uses 15 s.) |
| `LogsMatchTrunk` | on | Logs get the thickness of the trunk. |
| `ShowChopPrompt` | on | Shows the *Hold LMB to chop* hint when aiming at a choppable tree. |
| `MaxHealth` | 375 | Damage a tree takes before it falls (25 per hit = 15 hits). |
| `AutoFindChopTreeSets` | on | Finds all Chop Tree Sets of the project. |
| `ChopTreeSets` | empty | Sets that are always loaded first (optional). |

<figure markdown="span">
  ![Settings of BP_ChopTreeManager.](assets/images/settings-manager.png){ loading=lazy }
  <figcaption>Settings of <code>BP_ChopTreeManager</code>.</figcaption>
</figure>

## Chop tool (character)

`AC_ChopTool` on the character holds the chop animation (`AM_ChopSequence`), the chips effect and the hit sound.

<figure markdown="span">
  ![ChopTool selected in BP_ChopCharacter: damage, trace and the chop sequence.](assets/images/settings-chop-tool.png){ loading=lazy }
  <figcaption><code>ChopTool</code> selected in <code>BP_ChopCharacter</code>: damage, trace and the chop sequence.</figcaption>
</figure>

## Tool limits

The limits of the editor tool are stored in `/Game/GVChoppableTrees/ProjectData/DA_ChopToolSettings` (class
`PDA_ChopToolSettings`). If the asset does not exist, the defaults are used. To change them, create it: right-click
in `/Game/GVChoppableTrees/ProjectData` > *Miscellaneous > Data Asset* > `PDA_ChopToolSettings`, name it
`DA_ChopToolSettings`.

| Setting | Default | Meaning |
|---|---|---|
| `MinTrunkDiameter` | 23 cm | Thinner trunks are refused. |
| `MinRingVertices` / `MaxRingVertices` | 16 / 96 | Vertices per trunk ring that the notch can follow. |
| `MaxEdgeGapDegrees` | 20 | Largest gap allowed in a trunk ring. |
| `MaxEdgeTilt` | 25 | Largest tilt of a trunk ring. |
| `MaxBandWobble` | 4 cm | A trunk curved more than this inside the chop zone gets a warning. |
| `LowBranchWarningHeight` | 250 cm | Branches below this height get a warning. |
| `AssemblyFreeHeight` | 300 cm | Height kept free of low assemblies when a tree is rebuilt. |
| `StraightenMinLean` | 5 cm | Leaning below this is not straightened. |
| `StraightenVerticalHeight` | 250 cm | The straightened foot is vertical up to here. |
| `StraightenBlendHeight` | 450 cm | ...and blends back into the original trunk up to here. |
| `StraightenTolerance` | 3 cm | Allowed deviation from vertical after straightening. |

## Tree profiles

Profiles decide trees that the automatic check cannot decide alone: refuse a tree, always straighten it, or change
graph values before the export.

- Plugin table: `GVChoppableTrees Content/Data/DT_ChopTreeProfiles` (shipped, includes the Megaplants library).
- Your own table: `/Game/GVChoppableTrees/ProjectData/DT_ChopTreeProfiles_Project` (row struct
    `S_ChopTreeProfile`). Your rows win over the plugin rows.

| Column | Meaning |
|---|---|
| `Path` | A folder ending with `/` (all trees inside) or one tree asset. The longest matching path wins. |
| `Refuse` | The tree is not made choppable. |
| `Straighten` | Always straighten the trunk foot (PVE trees). |
| `Reason` | Text shown in the reports. |
| `MaxDivisions` | Mesh Builder Max Divisions in the chop graph copy (vertices around the trunk), 0 = unchanged. |
| `AssemblyStart` | Raises the *Relative Start* of whole-plant foliage distributors (keeps the chop zone free), 0 = unchanged. |
| `SkeletonResolution` | Mesh Builder Skeleton Resolution (spacing of the trunk rings), 0 = unchanged. |

<figure markdown="span">
  ![The plugin's tree profile table DT_ChopTreeProfiles.](assets/images/tree-profiles.png){ loading=lazy }
  <figcaption>The plugin's tree profile table <code>DT_ChopTreeProfiles</code>.</figcaption>
</figure>
