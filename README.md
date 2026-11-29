<div align="center">

# 🎮 G-Blend

**Garry's Mod → Blender Pipeline Tools**

[![Blender](https://img.shields.io/badge/Blender-4.1%2B-orange?logo=blender&logoColor=white)](https://www.blender.org/)
[![GMod](https://img.shields.io/badge/Garry's%20Mod-required-brightgreen)](https://store.steampowered.com/app/4000/Garrys_Mod/)

*Import your GMod scenes, props and ARC9 weapons directly into Blender — with materials, Workshop content and full hierarchy.*

[English](README.md) • [Русский](README_RU.md)

</div>

---

## 📦 What's Inside

This repository contains **two components** that work together:

| Component | What it does |
|-----------|-------------|
| 🟠 **GMod Scene Importer** *(Blender addon)* | Imports GMod scenes (JSON) into Blender with props, models, materials and Workshop cache support |
| 🟢 **GMod Exporter Addon** *(GMod addon)* | Exports GMod scenes to JSON from inside the game. Supports area export, AdvDupe2 clipboard, and ARC9 runtime capture |

> [!NOTE]
> **Live Link** (real-time sync between GMod and Blender) is present in the codebase but is **not included** in this release. It will be released separately in a future update.

> [!WARNING]
> **Blender 5.3 is not supported** — the addon does not work on Blender 5.3. Use **Blender 4.1 – 5.2**.

---

## ✨ Features

### GMod Scene Importer (Blender)
- 📁 Import full GMod scenes from exported JSON files
- 🔫 Import **ARC9 weapons** with all attachments and proper bone hierarchy
- 🏭 Automatic **Workshop cache** — scans `.gma` files and extracts missing models
- 🎨 Material pulling from GMod's game folder (VMT → Blender nodes)
- 📸 Camera replacement support
- ⚖️ Global scale and rotation controls
- 🧩 Bodygroup support
- 🗂️ Workshop Content + standalone GMA path support

### GMod Exporter Addon (GMod)
- 📤 Export any area of the map to JSON
- 📋 AdvDupe2 clipboard export
- 🔫 ARC9 weapon runtime capture (bones, attachments, materials)
- 🗂️ Built-in file browser for managing exports
- 🧰 Runtime inspectors: Animation, Skeleton, Materials, Attachments, Entity

---

## 🗂️ Repository Structure

```
G-Blend/
├── gmod_scene_importer/     ← Blender addon (install as .zip)
│   ├── __init__.py
│   ├── operators.py         ← Scene & ARC9 import logic
│   ├── operators_cache.py   ← Workshop GMA cache system
│   ├── ui.py                ← All panels: Scene Importer, ARC9 Weapon
│   ├── gma_reader.py
│   ├── utils.py
│   └── SourceIO_adv/        ← Bundled SourceIO library (MDL/BSP/VTF)
│
└── gmod_exporter_addon/     ← GMod server-side addon
    ├── addon.json
    └── lua/
        ├── autorun/         ← Auto-loaded scripts
        ├── arc9_runtime/    ← ARC9 capture modules
        └── advdupe2/        ← AdvDupe2 clipboard support
```

---

## 🚀 Installation

### Step 1 — Install the GMod Addon

1. Copy the `gmod_exporter_addon` folder into your GMod addons directory:
   ```
   ...\steamapps\common\GarrysMod\garrysmod\addons\gmod_exporter_addon\
   ```
2. Launch or restart Garry's Mod
3. The addon loads automatically — no extra steps needed

### Step 2 — Install the Blender Addon

1. Open **Blender 4.1+**
2. Go to **Edit → Preferences → Add-ons → Install...**
3. Select the `gmod_scene_importer` folder (zip it first if needed)
4. Enable **"GMod Scene Importer"** in the addon list
5. The panel appears in **3D Viewport → Sidebar (N) → GMod Tools**

---

## 📖 Step-by-Step Usage Guide

### 1. Exporting a Scene from Garry's Mod

1. Load any map in Garry's Mod and place your props / ragdolls / effects (or equip an **ARC9** weapon).
2. Open the in-game console (`~`) and run one of the commands below:

| Command | Arguments | What it does | Default output path |
|---|---|---|---|
| `gmod_scene_export_area` | `[radius] [file.json]` | Exports all props, ragdolls, and effects inside a box around your crosshair. Default radius = `500` (1000×1000×1000 cube). | `garrysmod/data/gmod_scene_export/gmod_scene_area.json` |
| `gmod_scene_export_look` | `[file.json]` | Exports **the single entity** you are aiming at (including attached child props/effects). | `garrysmod/data/gmod_scene_export/gmod_scene_look.json` |
| `gmod_scene_export_live` | `[file.json]` | Exports **all** player-spawned props across the entire map (excluding map geometry). | `garrysmod/data/gmod_scene_export/gmod_scene_export.json` |
| `gmod_scene_export_arc9` | `[file.json]` | Captures the **ARC9 weapon** currently in your hands (all attachments, bones, and hand rig). | `garrysmod/data/gmod_scene_export/arc9_runtime_scene.json` |
| `advdupe2_export_clipboard` | `[file.json]` | Exports whatever is currently copied into your **AdvDupe2** clipboard. | `garrysmod/data/gmod_scene_export/gmod_scene_dupe.json` |
| `advdupe2_export_to_json` | `<dupe_file>` | Converts a saved AdvDupe2 file (`.txt` in `data/advdupe2/`) to JSON for Blender. | `garrysmod/data/gmod_scene_export/...json` |

**Console examples:**
```text
gmod_scene_export_area 1000 my_scene.json
gmod_scene_export_look my_ragdoll.json
gmod_scene_export_arc9 my_ak.json
```
*(If you omit the filename, the default name is used — just pick the generated `.json` from `GarrysMod/garrysmod/data/gmod_scene_export/`).*

---

### 2. Importing a Scene into Blender

1. Open Blender, press `N` in the 3D Viewport → **GMod Tools** tab → **GMod Scene Importer**.
2. Fill in the paths:
   - **GMod Folder** — path to `...\steamapps\common\GarrysMod\` (or `GarrysMod\garrysmod\`).
   - **Scene JSON** — select the `.json` file from `GarrysMod\garrysmod\data\gmod_scene_export\`.
   - **Workshop Content** *(for Workshop addons)* — path to `...\steamapps\workshop\content\4000\`.
   - **Cache Storage** — any folder on disk where extracted `.gma` models/textures will be cached.
3. If using Workshop models, click **Scan & Cache GMAs** first.
4. Click **Import GMod Scene**.

---

### 3. Importing an ARC9 Weapon into Blender

1. In GMod, equip your **ARC9** weapon and run in console:
   ```text
   gmod_scene_export_arc9
   ```
2. In Blender, open **ARC9 Weapon Importer** under the **GMod Tools** tab.
3. Set:
   - **GMod Folder** — your `GarrysMod` directory.
   - **Weapon JSON** — `GarrysMod\garrysmod\data\gmod_scene_export\arc9_runtime_scene.json`.
   - **Cache Storage** — your cache directory (if the weapon is from Workshop).
   - **Import Hands Model** — enable to also import viewmodel hands.
4. Click **Import ARC9 Weapon**.

---

### 4. Workshop Cache (if models are missing)

1. Make sure **Cache Storage** and **Workshop Content** (`...\steamapps\workshop\content\4000\`) are set.
2. Click **Scan & Cache GMAs** — the addon indexes `.gma` archives and extracts needed `.mdl`/materials on demand during import.
3. Re-run the import.

---

## ⚙️ Requirements

| Software | Version |
|----------|---------|
| Blender | 4.1 – 5.2 *(does not work on 5.3)* |
| Garry's Mod | Any recent version |
| Python | Bundled with Blender (no separate install) |

---

## 🙏 Credits

- **SourceIO** — Bundled library for MDL/BSP/VTF parsing ([SourceIO on GitHub](https://github.com/REDxEYE/SourceIO))
