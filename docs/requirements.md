# Requirements and installation

**Engine:** Unreal Engine 5.8 or 5.9, Windows (Win64). Fab delivers the matching plugin version for your engine; the 5.9 version adds extra features (marked in this documentation).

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

**Nanite Foliage is always required:** In your project settings, enable "Nanite Foliage (Experimental)"
(`r.Nanite.Foliage`, with Nanite assemblies and voxelization on). The demo tree and all Greenleaf Vision tree packs
are built with Nanite foliage assemblies. Without this setting UE shows the message *"... Nanite Assemblies are
currently disabled. It may not appear as expected. Enable Nanite Foliage in Project Settings ..."* - click
**Open Project Settings** there, or search for *Nanite Foliage* in the project settings.

<figure markdown="span">
  ![Project Settings > Engine - Rendering > Nanite: Nanite Foliage (Experimental) must be on.](assets/images/nanite-foliage.png){ loading=lazy }
  <figcaption>Project Settings > Engine - Rendering > Nanite: <em>Nanite Foliage (Experimental)</em> must be on.</figcaption>
</figure>

Also note: **no ray-traced shadows** - Nanite foliage assemblies do not support them.

**Installation**

1. Install the plugin from Fab to your engine (or copy the `GVChoppableTrees` folder into your project's `Plugins`
   folder).
2. Open your project, go to **Edit > Plugins**, search for *GV Choppable Trees*, enable it and restart the editor.
3. In the Content Browser open the settings (gear icon) and enable **Show Plugin Content**. The plugin content is
   listed as **GVChoppableTrees Content**.
4. In your project settings, enable **"Nanite Foliage (Experimental)"** (see above).

<figure markdown="span">
  ![GV Choppable Trees in the Plugins window (Edit > Plugins).](assets/images/plugins-window.png){ loading=lazy }
  <figcaption>GV Choppable Trees in the Plugins window (Edit > Plugins).</figcaption>
</figure>

<figure markdown="span">
  ![Content Browser settings (gear icon): Plugin Content must be ticked.](assets/images/show-plugin-content.png){ loading=lazy }
  <figcaption>Content Browser settings (gear icon): <em>Plugin Content</em> must be ticked.</figcaption>
</figure>
