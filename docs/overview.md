# Overview

GV Choppable Trees lets players fell procedural trees made with Epic's **Procedural Vegetation Editor (PVE)**
and placed with PCG:

- The player holds the chop button. Every hit deepens a **notch** on the side the player stands on. The notch is
    real geometry (12 segments around the trunk, 12 depth stages), so it can be seen from every side.
- When the trunk is cut through, the tree **falls with physics** in the direction away from the notch, leaves a
    **stump** and breaks into **logs**. Logs can be picked up and are counted as wood.
- After a delay the tree **grows back** (optional).
- Everything is decided on the server and replicated to all clients.

The plugin contains the gameplay system (Blueprints, materials, effects, sounds, animations), a demo, and an
**editor tool** that converts your own skeletal PVE trees into choppable trees.

!!! info "Unreal Engine 5.8"
    The 5.8 version has the same gameplay, Greenleaf Vision pack support and editor tool, except that the tool
    cannot rebuild trees from their PVE graph in 5.8 (see [As it is, or rebuilt](editor-tool.md#as-it-is-or-rebuilt)).
