"""Render the actual opening scenes plus an A02 study from the delivered Blender files."""
import bpy
from pathlib import Path
root=Path(__file__).resolve().parents[1]
out=root/"previews";out.mkdir(exist_ok=True)
for f in sorted(root.glob("*.blend")):
    bpy.ops.wm.open_mainfile(filepath=str(f),load_ui=False)
    board=bpy.context.window_manager.windows[0].scene
    group=board["gallery_id"]
    for name,s in [(group,board)]+([("A02",next(s for s in bpy.data.scenes if s.name.startswith("A02") and "Sequence" not in s.name))] if group=="A" else []):
        s.render.filepath=str(out/(name+".png"))
        bpy.ops.render.render(write_still=True,scene=s.name)

