bl_info = {
    "name": "GMod Scene Importer",
    "author": "Prosvet 3-2",
    "version": (1, 194),
    "blender": (4, 1, 0),
    "location": "View3D > Sidebar > GMod",
    "description": "Imports JSON scenes from GMod with Workshop Cache support",
    "warning": "",
    "wiki_url": "",
    "category": "Import-Export",
}

import sys
import os
import bpy
import importlib

# Add the addon directory to sys.path so SourceIO_adv absolute imports work
# addon_dir = os.path.dirname(os.path.realpath(__file__))
# if addon_dir not in sys.path:
#     sys.path.insert(0, addon_dir)

# Submodules
from . import sourceio_bridge
from . import utils
from . import gma_reader
from . import operators_cache
from . import operators_pull_materials
from . import operators
from . import ui

# Force reload of all submodules during development
importlib.reload(sourceio_bridge)
importlib.reload(utils)
importlib.reload(gma_reader)
importlib.reload(operators_cache)
importlib.reload(operators_pull_materials)
importlib.reload(operators)
importlib.reload(ui)

class GModBGCategoryItem(bpy.types.PropertyGroup):
    name: bpy.props.StringProperty(name="Name", default="Category")

classes = (
    GModBGCategoryItem,
    operators.ImportGModScene,
    operators.GModImportARC9RuntimeOperator,
    operators.GModMountResource,
    operators.GModBoneMergeOperator,
    operators.GModCreateCustomBodygroupOperator,
    operators.GModInitBodygroupsOperator,
    operators.GModSetBodygroupOperator,
    operators.GModSetSkinOperator,
    operators.GModToggleVisibilityOperator,
    operators.GModToggleRenderVisibilityOperator,
    operators_pull_materials.GModPullMaterialsAllOperator,
    operators_pull_materials.GModPullMaterialsSelectedOperator,
    operators.GModAddCategoryOperator,
    operators.GModRemoveCategoryOperator,
    operators.GModAssignCategoryOperator,
    operators.GModMoveToBodygroupOperator,
    operators.GModSelectUncategorized,
    operators.GModDeleteCustomBGOps,
    operators.GModFixMaterials,
    operators.GModRefineFromCache,
    operators.GModRetryMissing,
    operators.GModBrowseAndLoadMdl,
    operators_cache.GModScanWorkshop,
    operators_cache.GModOpenCache,
    operators_cache.GModClearCache,
    operators_cache.GModDumpIndex,
    ui.GMOD_PT_ImportPanel,
    ui.GMOD_PT_ARC9WeaponPanel,
    ui.GMOD_UL_BodygroupCategories,
    ui.GMOD_PT_BodygroupsPanel,
    ui.GMOD_PT_BoneMergePanel,
    ui.GMOD_PT_AttachedObjectsPanel,
)

@bpy.app.handlers.persistent
def gmod_selection_change_handler(scene, depsgraph=None):
    import bpy
    import os
    
    obj = bpy.context.active_object
    if not obj or obj.type != 'ARMATURE':
        return
        
    attached = []
    root = obj
    while root.parent:
        root = root.parent
        
    def collect_attached(o):
        for child in o.children:
            if child.type == 'ARMATURE' and child != obj:
                attached.append(child)
            else:
                collect_attached(child)
    collect_attached(root)
    
    target = ["Source Bodygroups"]
    existing = [item.name for item in obj.gmod_bg_categories]
    
    attached_names = set()
    for att in attached:
        disp_name = att.name
        if 'gmod_model' in att:
            disp_name = os.path.basename(att['gmod_model']).replace('.mdl', '')
        attached_names.add(disp_name)
        
    for name in existing:
        if name != "Source Bodygroups" and name not in attached_names:
            target.append(name)
            
    for att in attached:
        disp_name = att.name
        if 'gmod_model' in att:
            disp_name = os.path.basename(att['gmod_model']).replace('.mdl', '')
        target.append(disp_name)
        
    if existing != target:
        active_name = None
        if 0 <= obj.gmod_bg_active_category < len(obj.gmod_bg_categories):
            active_name = obj.gmod_bg_categories[obj.gmod_bg_active_category].name
            
        obj.gmod_bg_categories.clear()
        for name in target:
            item = obj.gmod_bg_categories.add()
            item.name = name
            
        if active_name:
            for idx, item in enumerate(obj.gmod_bg_categories):
                if item.name == active_name:
                    obj.gmod_bg_active_category = idx
                    break

def register():
    bpy.app.handlers.depsgraph_update_post.append(gmod_selection_change_handler)
    for cls in classes:
        bpy.utils.register_class(cls)
        
    bpy.types.Scene.gmod_custom_bg_name = bpy.props.StringProperty(
        name="Name",
        description="Name of the custom bodygroup (e.g. 'Custom_Hat')",
        default="Custom_Hat"
    )
    
    bpy.types.Object.gmod_bg_categories = bpy.props.CollectionProperty(type=GModBGCategoryItem)
    bpy.types.Object.gmod_bg_active_category = bpy.props.IntProperty(name="Active Category Index", default=-1, min=-1)
    bpy.types.Object.show_bg_ui = bpy.props.BoolProperty(name="Show Bodygroup UI", default=False)
    # Register SourceIO UI and properties if needed
    sourceio_bridge.register_sourceio_ui()
        
    bpy.types.Scene.gmod_json_path = bpy.props.StringProperty(
        name="Scene JSON",
        description="Path to the JSON file exported from GMod",
        subtype='FILE_PATH'
    )
    
    bpy.types.Scene.gmod_root_path = bpy.props.StringProperty(
        name="GMod Root",
        description="Path to GarrysMod directory (e.g. steamapps/common/GarrysMod)",
        subtype='DIR_PATH'
    )
    
    bpy.types.Scene.gmod_workshop_path = bpy.props.StringProperty(
        name="Workshop Content",
        description="Path to steamapps/workshop/content/4000",
        subtype='DIR_PATH'
    )
    
    bpy.types.Scene.gmod_cache_path = bpy.props.StringProperty(
        name="Workshop Cache",
        description="Folder to extract and store Workshop assets",
        subtype='DIR_PATH'
    )
    
    bpy.types.Scene.gmod_cache_workers = bpy.props.IntProperty(
        name="Extraction Threads",
        description="Number of threads for GMA extraction (Multithreading)",
        default=8,
        min=1,
        max=32
    )
    
    bpy.types.Scene.gmod_clear_scene = bpy.props.BoolProperty(
        name="Clear Existing Scene",
        description="Remove all objects in GMOD_SCENE collection before importing",
        default=True
    )
    
    bpy.types.Scene.gmod_mount_css_hl2 = bpy.props.BoolProperty(
        name="Mount Standard Games (HL2/CSS)",
        description="If disabled, import will ONLY use Workshop Cache. Use this to force HD replacements or debug missing cache files.",
        default=True
    )
    
    bpy.types.Scene.gmod_skip_materials = bpy.props.BoolProperty(
        name="Skip Materials",
        description="Only import geometry, do not load materials or textures (Fast)",
        default=False
    )
    
    bpy.types.Scene.gmod_ignore_empty_bodygroups = bpy.props.BoolProperty(
        name="Ignore Empty Bodygroups",
        description="If GMod exports no bodygroups for an entity, do not hide any meshes (fixes overlapping, but restores 1.8 behavior)",
        default=True
    )
    
    bpy.types.Scene.gmod_replace_cameras = bpy.props.BoolProperty(
        name="Replace GMod Cameras",
        description="Replace camera props with actual Blender cameras",
        default=True
    )
    
    bpy.types.Scene.gmod_import_rotation = bpy.props.EnumProperty(
        name="Global Rotation",
        description="Rotates the entire imported scene around Z",
        items=[
            ('0', "0° (As Is)", "No additional rotation"),
            ('-90', "-90° (Standard)", "Rotate -90° Z (Fixes typical sideways import)"),
            ('90', "90°", "Rotate +90° Z"),
            ('180', "180°", "Rotate 180° Z"),
        ],
        default='-90'
    )
    
    bpy.types.Scene.gmod_pull_material_mode = bpy.props.EnumProperty(
        name="Pull Material Mode",
        description="Type of shader to use when pulling materials",
        items=[
            ("PRINCIPLED", "Blender Principled (Simple)", "Use basic Blender Principled BSDF shader"),
            ("SOURCEIO", "SourceIO Node (Advanced)", "Use custom SourceIO complex shader nodes"),
        ],
        default="PRINCIPLED"
    )
    
    bpy.types.Scene.gmod_global_scale = bpy.props.FloatProperty(
        name="Global Scale",
        description="Scale factor for the imported scene and models (default 0.0254 matches Garry's Mod source units to meters)",
        default=0.0254,
        min=0.0001,
        max=1000.0,
        precision=4
    )

    bpy.types.Scene.gmod_weapon_json_path = bpy.props.StringProperty(
        name="Weapon JSON",
        description="Path to the exported ARC9 weapon JSON file",
        subtype='FILE_PATH'
    )

    bpy.types.Scene.gmod_weapon_spawn_mode = bpy.props.EnumProperty(
        name="Spawn Position",
        description="Where to spawn the imported weapon in the Blender scene",
        items=[
            ('ORIGIN', "World Origin (0,0,0)", "Place the weapon at the world center"),
            ('CURSOR', "3D Cursor", "Place the weapon at the 3D cursor position"),
        ],
        default='ORIGIN'
    )
    
    bpy.types.Scene.gmod_weapon_root_path = bpy.props.StringProperty(
        name="GMod Folder (ARC9)",
        description="Path to Garry's Mod directory containing addons/cache specifically for ARC9 weapon imports (optional, falls back to main GMod Folder)",
        subtype='DIR_PATH'
    )
    
    bpy.types.Scene.gmod_weapon_cache_path = bpy.props.StringProperty(
        name="Workshop Cache (ARC9)",
        description="Folder to extract and store Workshop assets specifically for ARC9 weapon imports (optional, falls back to main Workshop Cache)",
        subtype='DIR_PATH'
    )
    
    bpy.types.Scene.gmod_weapon_skip_materials = bpy.props.BoolProperty(
        name="Skip Materials (ARC9)",
        description="Only import weapon geometry, do not load materials or textures (Fast)",
        default=False
    )
    
    bpy.types.Scene.gmod_weapon_pull_material_mode = bpy.props.EnumProperty(
        name="Pull Material Mode (ARC9)",
        description="Type of shader to use when pulling materials for weapon",
        items=[
            ("PRINCIPLED", "Blender Principled (Simple)", "Use basic Blender Principled BSDF shader"),
            ("SOURCEIO", "SourceIO Node (Advanced)", "Use custom SourceIO complex shader nodes"),
        ],
        default="PRINCIPLED"
    )

    bpy.types.Scene.gmod_weapon_import_hands = bpy.props.BoolProperty(
        name="Import Hands (ARC9)",
        description="Import player hands/sleeves model and anim rig",
        default=True
    )
    
def unregister():
    if gmod_selection_change_handler in bpy.app.handlers.depsgraph_update_post:
        bpy.app.handlers.depsgraph_update_post.remove(gmod_selection_change_handler)
    del bpy.types.Object.gmod_bg_categories
    del bpy.types.Object.gmod_bg_active_category
    del bpy.types.Object.show_bg_ui
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
        
    sourceio_bridge.unregister_sourceio_ui()
        
    del bpy.types.Scene.gmod_json_path
    del bpy.types.Scene.gmod_root_path
    del bpy.types.Scene.gmod_workshop_path
    del bpy.types.Scene.gmod_cache_path
    del bpy.types.Scene.gmod_cache_workers
    del bpy.types.Scene.gmod_clear_scene
    del bpy.types.Scene.gmod_mount_css_hl2
    del bpy.types.Scene.gmod_replace_cameras
    del bpy.types.Scene.gmod_import_rotation
    del bpy.types.Scene.gmod_global_scale
    del bpy.types.Scene.gmod_weapon_json_path
    del bpy.types.Scene.gmod_weapon_spawn_mode
    del bpy.types.Scene.gmod_weapon_root_path
    del bpy.types.Scene.gmod_weapon_cache_path
    del bpy.types.Scene.gmod_weapon_skip_materials
    del bpy.types.Scene.gmod_weapon_pull_material_mode
    del bpy.types.Scene.gmod_weapon_import_hands

if __name__ == "__main__":
    register()
