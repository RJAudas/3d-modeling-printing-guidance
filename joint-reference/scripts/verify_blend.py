"""Blender background readback. Reads the saved project, writes its QA receipt."""
import bpy,bmesh
import json
import hashlib
from array import array
from pathlib import Path
from mathutils.bvhtree import BVHTree
from mathutils import Vector
from collections import Counter

root=Path(__file__).resolve().parents[1]
manifest=json.loads((root/"joint-manifest.json").read_text(encoding="utf-8"))
expected=json.loads((root/"tests/digital-results.json").read_text())["examples"]
assert bpy.context.scene.name=="00 · Joint index"
assert bpy.data.scenes.get("99 · Original setup")
assert len(bpy.data.scenes["99 · Original setup"].objects)==1 and "build plate" in bpy.data.scenes["99 · Original setup"].objects
out={}
for jid,row in manifest.items():
    c=bpy.data.collections[row["master_collection"]]
    assert c.asset_data and sorted(row["objects"])==sorted(o.name for o in c.objects)
    checks={}
    for o in c.objects:
        assert o.type=="MESH" and list(o.scale)==[1,1,1] and list(o.location)==[0,0,0]
        m=o.data
        m.calc_loop_triangles()
        faces=[list(t.vertices) for t in m.loop_triangles]
        tree=BVHTree.FromPolygons([v.co for v in m.vertices],faces,all_triangles=True)
        collisions=[(a,b) for a,b in tree.overlap(tree) if a<b and set(faces[a]).isdisjoint(faces[b])]
        bm=bmesh.new()
        bm.from_mesh(m)
        bad_edges=sum(not e.is_manifold or not e.is_contiguous for e in bm.edges)
        degenerate=sum(f.calc_area()<=1e-12 for f in bm.faces)
        volume=bm.calc_volume(signed=True)
        bm.free()
        n=o["component"]
        ref=expected[jid]["variants"]["MASTER"]["meshes"][n]
        assert len(faces)==ref["triangles"]
        coords=array("f",[0])*(len(m.vertices)*3)
        m.vertices.foreach_get("co",coords)
        tris=array("I",[i for face in faces for i in face])
        assert hashlib.sha256(coords.tobytes()+tris.tobytes()).hexdigest()==ref["mesh_sha256"],(jid,n,"mesh digest")
        b=ref["bounds_mm"]
        assert max(abs(o.dimensions[i]-(b[i+3]-b[i])) for i in range(3))<.001
        assert volume>0 and abs(volume-ref["volume_mm3"])<max(.001,volume*.00001)
        assert not bad_edges and not degenerate and not collisions,(jid,n,bad_edges,degenerate,collisions[:3])
        checks[n]=dict(faces=len(faces),boundaries_or_winding_errors=bad_edges,degenerate_faces=degenerate,
                       nonadjacent_triangle_intersections=len(collisions),volume_mm3=round(volume,5))
    out[jid]=checks
    for state in ("ASSEMBLED","EXPLODED","SECTION"):
        assert bpy.data.collections[jid+" "+state].objects
    for variant in row["variants"]:assert bpy.data.collections.get(jid+" VARIANT "+variant)
    if row["slice_evidence"]:
        assert len(bpy.data.collections[jid+" TEST_COUPON"].objects)==2
motion=bpy.data.scenes["A01 · Motion"]
assert motion.frame_end==181
assert len(motion.timeline_markers)==6
library=Path(bpy.data.filepath)
receipt=dict(blender=bpy.app.version_string,project=Path(bpy.data.filepath).name,opening_scene=bpy.context.scene.name,
             scenes=len(bpy.data.scenes),unit_scale=bpy.context.scene.unit_settings.scale_length,
             assets=len(manifest),master_solids=sum(len(x) for x in out.values()),examples=out,
             original_setup="build plate retained",chest_markers=[(m.name,m.frame) for m in motion.timeline_markers])
bpy.context.window.scene=motion
for frame,installed in [(1,{"Front","Back","Left"}),(31,{"Front","Back","Left","Floor"}),
                        (61,{"Front","Back","Left","Floor","Right"}),(91,{"Front","Back","Left","Floor","Right","Collar"}),
                        (121,{"Front","Back","Left","Floor","Right","Collar","Lid"})]:
    motion.frame_set(frame)
    visible={o.name.split(" MOVE ")[1] for o in motion.objects if " MOVE " in o.name and not o.hide_render}
    assert installed==visible,(frame,installed,visible)
motion.frame_set(181)
assert abs(bpy.data.objects["A01 MOVE Lid"].rotation_quaternion.angle-1.745329)<.0001
bpy.ops.wm.read_factory_settings(use_empty=True)
with bpy.data.libraries.load(str(library),link=False) as (available,wanted):
    wanted.collections=["J06 MASTER","A01 MASTER"]
appended={}
for coll in wanted.collections:
    bpy.context.scene.collection.children.link(coll)
    assert all(o.type=="MESH" and o.get("role")=="Nominal master" for o in coll.all_objects)
    appended[coll.name]=len(coll.all_objects)
assert appended=={"J06 MASTER":2,"A01 MASTER":7}
receipt["clean_append"]=appended
receipt["motion_readback"]="Checked visible components at five insertion markers and lid rotation at frame 181"
(root/"tests/saved-file-results.json").write_text(json.dumps(receipt,indent=2)+"\n",encoding="utf-8")
print("Saved-file check passed:",receipt["assets"],"assets,",receipt["master_solids"],"master solids")

