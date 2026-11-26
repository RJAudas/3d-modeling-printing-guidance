"""Run in background Blender on an isolated copy of exactly one gallery."""
import bpy,bmesh,hashlib,json,sys
from pathlib import Path
from array import array
from mathutils.bvhtree import BVHTree
root=Path(__file__).resolve().parents[1]
s=bpy.context.scene
g=s["gallery_id"]
stage=Path(sys.argv[sys.argv.index("--")+1]) if "--" in sys.argv else None
manifest_path=stage/(g+"-manifest.json") if stage else root/"galleries"/g/"manifest.json"
digital_path=(stage or root/"validation")/(g+"-digital.json")
manifest=json.loads(manifest_path.read_text(encoding="utf8"))
digital=json.loads(digital_path.read_text(encoding="utf8"))
assert not bpy.data.libraries and len(list(Path(bpy.data.filepath).parent.iterdir()))==1
assert abs(s.unit_settings.scale_length-.001)<1e-8 and s.name.startswith("00 ")
report={"file":Path(bpy.data.filepath).name,"sha256":hashlib.sha256(Path(bpy.data.filepath).read_bytes()).hexdigest(),
        "opening_scene":s.name,"phase":s["stage"],"self_contained":True,"patterns":{}}
for pid,r in manifest.items():
    local_alias=r.get("local_collection") and r["implementation"]=="alias"
    c=bpy.data.collections[r.get("local_collection",r["collection"])]
    assert bool(c.asset_data)==(not local_alias) and {o["component"] for o in c.objects}==set(r["export_parts"])
    if "study_scene" in r:
        assert bpy.data.scenes[r["study_scene"]].camera and s.unit_settings.length_unit=="MILLIMETERS"
    checks={}
    for o in c.objects:
        n=o["component"];m=o.data;assert bool(o["export_solid"])==(not local_alias) and list(o.scale)==[1,1,1]
        m.calc_loop_triangles()
        faces=[tuple(t.vertices) for t in m.loop_triangles]
        coords=array("f",[0])*(len(m.vertices)*3);m.vertices.foreach_get("co",coords)
        digest=hashlib.sha256(coords.tobytes()+array("I",[x for f in faces for x in f]).tobytes()).hexdigest()
        assert digest==digital[pid]["master_meshes"][n]["mesh_sha256"]
        bm=bmesh.new();bm.from_mesh(m)
        edges=sum(not e.is_manifold or not e.is_contiguous for e in bm.edges)
        bad=sum(f.calc_area()<=1e-12 for f in bm.faces)
        volume=bm.calc_volume(signed=True);bm.free()
        tree=BVHTree.FromPolygons([v.co for v in m.vertices],faces,all_triangles=True)
        crosses=sum(1 for a,b in tree.overlap(tree) if a<b and set(faces[a]).isdisjoint(faces[b]))
        checks[n]=dict(faces=len(faces),winding_or_boundary_errors=edges,degenerate=bad,nonadjacent_intersections=crosses,volume_mm3=round(volume,5))
        assert not edges and not bad and not crosses and volume>0,(pid,n,checks[n])
    report["patterns"][pid]=checks
    for name in r.get("variants",[]):
        variant=bpy.data.collections[pid+" VAR "+name]
        assert bool(variant.asset_data)==(not local_alias) and all(bool(o.get("export_solid"))== (not local_alias and o["component"] not in r["nonprintable_proxies"]) for o in variant.objects)
    if digital[pid]["travel"] and "study_scene" not in r:
        seq=bpy.data.scenes[pid+" · Sequence"]
        assert seq.camera and seq.camera.data.ortho_scale>=20 and len(seq.timeline_markers)>=2
        for marker in seq.timeline_markers:
            seq.frame_set(marker.frame)
            visible=[o for o in seq.objects if o.type=="MESH" and not o.hide_render and not o.hide_viewport]
            assert visible,(pid,marker.name,marker.frame)
f=bpy.data.filepath
bpy.ops.wm.read_factory_settings(use_empty=True)
with bpy.data.libraries.load(f,link=False) as (source,dest):dest.collections=[r["collection"] for r in manifest.values() if not (r.get("local_collection") and r["implementation"]=="alias")]
report["clean_append"]={}
for c in dest.collections:
    bpy.context.scene.collection.children.link(c)
    assert all(o.get("export_solid") for o in c.all_objects)
    report["clean_append"][c.name]=len(c.all_objects)
for r in manifest.values():
    if r.get("local_collection") and r["implementation"]=="alias":
        with bpy.data.libraries.load(str(root/r["asset"]),link=False) as (source,dest):dest.collections=[r["collection"]]
        canonical=dest.collections[0]
        assert {o["component"] for o in canonical.objects}==set(r["export_parts"])
        for o in canonical.objects:
            coords=array("f",[0])*(len(o.data.vertices)*3);o.data.vertices.foreach_get("co",coords)
            o.data.calc_loop_triangles()
            triangles=array("I",[v for tri in o.data.loop_triangles for v in tri.vertices])
            assert hashlib.sha256(coords.tobytes()+triangles.tobytes()).hexdigest()==digital[r["id"]]["master_meshes"][o["component"]]["mesh_sha256"]
        report["clean_append"][r["collection"]]=len(canonical.objects)
out=(stage or root/"validation")/(g+"-"+report["phase"]+"-readback.json")
out.write_text(json.dumps(report,indent=2)+"\n",encoding="utf8")
print("Verified",g,len(manifest),"collections in isolation")

