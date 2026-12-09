# Where things are

**Plugin** (`GVChoppableTrees Content`, read-only - never needs to be edited):

| Folder | Content |
|---|---|
| `Blueprints` | `BP_ChopTreeManager`, `BP_ChopCharacter`, `GM_ChopDemo`, `AC_ChopTool`, `AC_ChopGatherer`, falling tree, log, notch ring |
| `Data` | `PDA_ChopTreeSet`, `PDA_ChopToolSettings`, `DT_ChopTreeProfiles`, structs |
| `Materials`, `Meshes`, `Textures`, `FX`, `Audio`, `UI`, `Input`, `Animations` | System assets |
| `PCG` | `PCG_ChopDemo_Scale70` |
| `Demo` | Demo tree with its set, demo materials, mannequin |
| `Maps` | `GV_ChoppableTrees_Demo` |
| `Python` | The editor tool |

<figure markdown="span">
  ![The plugin's Blueprints.](assets/images/plugin-blueprints.png){ loading=lazy }
  <figcaption>The plugin's Blueprints.</figcaption>
</figure>

**Your project** (created by the tool):

| Path | Content |
|---|---|
| `/Game/GVChoppableTrees/ProjectData/<Source>/` | The Chop Tree Set of a source, chop materials, notch edge texture, stumps |
| `.../<Source>/Generated/` | Static mesh copies and trunk colliders the tool needed (only for trees whose pack has no static mesh twin; the tool finds a pack's `SM_<name>` in `.../SM/` instead of `.../SK/`, next to the skeletal mesh, or in an `SM/` subfolder next to it) |
| `.../<Source>/Chop/<Species>/` | **Rebuilt trees** (`..._Chop`) and their PVE graph copies |
| `/Game/GVChoppableTrees/ProjectData/DA_ChopToolSettings` | Tool limits (optional) |
| `/Game/GVChoppableTrees/ProjectData/DT_ChopTreeProfiles_Project` | Your tree profiles (optional) |
| `Saved/GVChoppableTrees/Reports/` | Tool reports |

`<Source>` is the pack or library the tree comes from (for example `Megaplant` for the Megaplants library).

<figure markdown="span">
  ![GVChoppableTrees/ProjectData in your project, one folder per source.](assets/images/projectdata.png){ loading=lazy }
  <figcaption><code>GVChoppableTrees/ProjectData</code> in your project, one folder per source.</figcaption>
</figure>
