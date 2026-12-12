"""Render saved overviews or just the three Blender close-ups on the landing page."""
import sys
from pathlib import Path

import bpy
from mathutils import Vector

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "scripts"))
from library import FILES, filename

FEATURES = {
    "G05-002": "SEATED",
    "G02-002": "ASSEMBLY ENTRY",
    "G07-002": "PAWL OVER TOOTH",
}


def featured(pid, pose):
    group = pid[:3]
    stem = FILES[group] if group in FILES else filename(group)
    bpy.ops.wm.open_mainfile(filepath=str(root / (stem + ".blend")), load_ui=False)
    scene = next(s for s in bpy.data.scenes if s.name.startswith(pid + " · ") and "Sequence" not in s.name)
    bpy.context.window.scene = scene
    scene.view_layers[0].update()
    tile = next(c for c in scene.collection.children_recursive if c.name.endswith(" " + pose))
    models = [o for o in tile.objects if o.get("role") == "Display only"]
    for obj in scene.objects:
        if obj.type not in {"CAMERA", "LIGHT"} and obj not in models:
            obj.hide_render = True
    points = [obj.matrix_world @ v.co for obj in models for v in obj.data.vertices]
    low = Vector(min(v[i] for v in points) for i in range(3))
    high = Vector(max(v[i] for v in points) for i in range(3))
    scene.camera.location = ((low.x + high.x) / 2, (low.y + high.y) / 2, high.z + 100)
    scene.camera.data.ortho_scale = max(high.x - low.x, (high.y - low.y) * 1.6) * 1.16
    scene.render.resolution_x, scene.render.resolution_y = 720, 450
    scene.view_settings.exposure = .85
    scene.render.film_transparent = False
    scene.world.color = (.022, .038, .058)
    scene.render.image_settings.color_mode = "RGB"
    scene.render.filepath = str(root / "previews" / (pid + ".png"))
    bpy.ops.render.render(write_still=True, scene=scene.name)


def overviews():
    for file in sorted(root.glob("*.blend")):
        bpy.ops.wm.open_mainfile(filepath=str(file), load_ui=False)
        board = bpy.context.scene
        group = board["gallery_id"]
        scenes = [(group, board)]
        if group == "A":
            scenes.append(("A02", next(s for s in bpy.data.scenes if s.name.startswith("A02") and "Sequence" not in s.name)))
        for name, scene in scenes:
            scene.render.filepath = str(root / "previews" / (name + ".png"))
            bpy.ops.render.render(write_still=True, scene=scene.name)


if __name__ == "__main__":
    (root / "previews").mkdir(exist_ok=True)
    if "--featured" in sys.argv:
        for pid, pose in FEATURES.items():
            featured(pid, pose)
    else:
        overviews()
