# Requirements and installation

**Engine:** Unreal Engine 5.8 or 5.9, Windows (Win64). Fab delivers the matching plugin version for your engine.

**Plugins** - enabled automatically together with GV Choppable Trees:

| Plugin | Why |
|---|---|
| PCG | Trees are placed with PCG. |
| Niagara | Wood chips. |
| Enhanced Input | Controls of the demo character. |
| Geometry Script | The editor tool builds stumps and trunk pieces. |
| Procedural Vegetation Editor (PVE) | The chop master materials, the demo tree and the demo wind are based on PVE materials. The tool also uses PVE graphs to straighten or rebuild PVE trees (Unreal Engine 5.9 only). |
| Python Editor Script Plugin | The editor tool is written in Python (editor only - nothing of it is in a packaged game). |

!!! note
    Procedural Vegetation Editor and Python Editor Script Plugin are marked *Experimental* in UE 5.8 and 5.9. Epic may change
    them in later engine versions; GV Choppable Trees will be updated when needed.

The **Procedural Vegetation Editor plugin is always required** - the plugin's master materials and the demo are
built on it, even if you never use PVE graphs yourself.

**Greenleaf Vision tree packs** additionally need (these are requirements of the packs, not of the plugin):

- **Nanite Foliage** enabled (`r.Nanite.Foliage`), with Nanite assemblies and voxelization on.
- No ray-traced shadows: Nanite foliage assemblies do not support them.

**Installation**

1. Install the plugin from Fab to your engine (or copy the `GVChoppableTrees` folder into your project's `Plugins`
   folder).
2. Open your project, go to **Edit > Plugins**, search for *GV Choppable Trees*, enable it and restart the editor.
3. In the Content Browser open the settings (gear icon) and enable **Show Plugin Content**. The plugin content is
   listed as **GVChoppableTrees Content**.
