"""Blender bridge. The input blend is opened read-only by an isolated background process."""
from pathlib import Path
import sys
import json
import math
import bpy
import numpy as np
from mathutils import Vector, Quaternion, geometry
from mathutils.bvhtree import BVHTree

args = sys.argv[sys.argv.index("--")+1:]


def millimetres(scene):
    scene.unit_settings.system = 'METRIC'
    scene.unit_settings.scale_length = .001
    scene.unit_settings.length_unit = 'MILLIMETERS'


def mesh_object(scene, name, v, f):
    m = bpy.data.meshes.new(name)
    m.from_pydata(v.tolist(), [], f.tolist())
    m.update()
    obj = bpy.data.objects.new(name, m)
    scene.collection.objects.link(obj)
    return obj


def plain(path):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.name = "Source"
    millimetres(scene)
    # Barrel roof with vertical walls and a flat underside.
    y = np.linspace(-72,72,49)
    outline = [(-72,0),(72,0)] + [(k,161+23*(1-(k/72)**2)) for k in reversed(y)]
    n = len(outline)
    v = np.array([[x,k,z] for x in (-94,94) for k,z in outline])
    faces = [tuple(reversed(range(n))),tuple(range(n,2*n))]
    faces += [(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    m = bpy.data.meshes.new("Barrel roof blank")
    m.from_pydata(v.tolist(), [], faces)
    m.update()
    o = bpy.data.objects.new("Plain chest solid",m)
    scene.collection.objects.link(o)
    bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True)


def get_source(config):
    scene = bpy.data.scenes[config["scene"]]
    bpy.context.window.scene = scene
    obj = scene.objects[config["object"]]
    if obj.type != "MESH":
        raise ValueError("Choose the solid chest mesh")
    if scene.unit_settings.system == 'NONE' and 'mm_per_unit' not in config:
        raise ValueError("Unitless source: supply mm_per_unit in the layout")
    unit = float(config.get("mm_per_unit", scene.unit_settings.scale_length*1000))
    if not np.isfinite(unit) or unit <= 0:
        raise ValueError("Invalid source unit")
    ev = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    m = ev.to_mesh(preserve_all_data_layers=True, depsgraph=bpy.context.evaluated_depsgraph_get())
    m.calc_loop_triangles()
    v = np.empty((len(m.vertices),3),np.float32)
    f = np.empty((len(m.loop_triangles),3),np.int32)
    m.vertices.foreach_get("co",v.ravel())
    m.loop_triangles.foreach_get("vertices",f.ravel())
    mat = np.asarray(ev.matrix_world)
    v = (v@mat[:3,:3].T+mat[:3,3])*unit
    if np.linalg.det(mat[:3,:3])<0:
        f=f[:,::-1].copy()
    return scene,obj,ev,m,v,f


def assemble(cfg, work, path):
    scene,source,ev,original,sv,sf = get_source(cfg)
    scene.use_fake_user = True
    spec = json.loads((work/"assembly.json").read_text())
    out = bpy.data.scenes.new("Finished chest")
    bpy.context.window.scene = out
    millimetres(out)
    tree = BVHTree.FromPolygons(sv.tolist(),sf.tolist(),all_triangles=True)
    origin = np.array(spec["datum"])
    scale = spec["shell_scale"]
    colors = {'Shell':(.29,.42,.49,1),'Cam and dock':(.23,.26,.3,1),'Card bays':(.34,.54,.56,1),
              'Modeled supports':(.77,.55,.24,1),'Reinforcement':(.7,.3,.1,1)}
    collections = {}
    for group, color in colors.items():
        coll = bpy.data.collections.new(group)
        out.collection.children.link(coll)
        mat = bpy.data.materials.new(group+' material')
        mat.diffuse_color=color
        collections[group]=(coll,mat)
    for p in spec["meshes"]:
        with np.load(work/p['file']) as d:
            obj = mesh_object(out,p["name"],d["v"],d["f"])
        coll,mat = collections[p["group"]]
        out.collection.objects.unlink(obj)
        coll.objects.link(obj)
        obj.data.materials.append(mat)
        obj['print_name']=p['name']
        obj['print_group']=p["parent"]
        obj['role']=p["role"]
        obj['profile']=p["profile"]
        obj['print_rotation_xyz']=p["rotation"]
        if p['role']!='part':
            obj.hide_set(True)
            obj.hide_render=True
        if p['group']=='Shell' or p['name']=='Cam base':
            # Preserve the source material and UVs on surviving exterior triangles.
            if any(original.materials) or original.color_attributes or original.uv_layers:
                for old in original.materials:
                    obj.data.materials.append(old or mat)
                layers=[(u,obj.data.uv_layers.new(name=u.name)) for u in original.uv_layers]
                colors=[]
                for old in original.color_attributes:
                    if old.domain in ('POINT','CORNER'):
                        new=obj.data.color_attributes.new(name=old.name,type=old.data_type,domain='CORNER')
                        colors.append((old,new))
                for poly in obj.data.polygons:
                    center = np.asarray(poly.center)/scale+origin
                    loc,normal,idx,dist = tree.find_nearest(Vector(center),.002/scale)
                    if idx is None or normal.dot(poly.normal)<.98:
                        continue
                    tri=original.loop_triangles[idx]
                    if len(original.materials):
                        poly.material_index=1+original.polygons[tri.polygon_index].material_index
                    a,b,c=[Vector(sv[j]) for j in tri.vertices]
                    for li in poly.loop_indices:
                        point=Vector(np.asarray(obj.data.vertices[obj.data.loops[li].vertex_index].co)/scale+origin)
                        if colors:
                            basis=[Vector((1,0,0)),Vector((0,1,0)),Vector((0,0,1))]
                            weights=list(geometry.barycentric_transform(point,a,b,c,*basis))
                            for old,new in colors:
                                ids=tri.vertices if old.domain=='POINT' else tri.loops
                                new.data[li].color=sum(w*np.array(old.data[j].color) for j,w in zip(ids,weights))
                        for old,new in layers:
                            uv=[Vector((*old.data[j].uv,0)) for j in tri.loops]
                            new.data[li].uv=geometry.barycentric_transform(point,a,b,c,*uv).xy
    ev.to_mesh_clear()
    out['layout_json']=json.dumps(cfg)
    out['source_scene']=scene.name
    out['expected_parts']=json.dumps([p['name'] for p in spec['meshes']])
    out['uniform_scale']=scale
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type=='VIEW_3D':
                view=area.spaces.active
                view.shading.color_type='MATERIAL'
                view.region_3d.view_location=(0,0,80)
                view.region_3d.view_distance=max(spec["dimensions_mm"])*1.9
                view.region_3d.view_rotation=Quaternion((.83,.38,.17,.36)).normalized()
                view.clip_end=10000
    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True)
    bpy.ops.wm.open_mainfile(filepath=str(path))
    assert len(bpy.context.scene.objects)==len(spec["meshes"]) and scene_name_exists(cfg)


def scene_name_exists(cfg):
    return cfg["object"] in bpy.data.scenes[cfg["scene"]].objects


if args[0]=='plain':
    plain(Path(args[1]))
elif args[0]=='print':
    scene=bpy.context.scene
    work=Path(args[1])
    if 'expected_parts' not in scene or abs(scene.unit_settings.scale_length-.001)>1e-8:
        raise ValueError("Open the finished chest scene in millimetres before reslicing")
    meshes=[]
    for obj in scene.objects:
        if obj.type!='MESH':
            continue
        ev=obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
        m=ev.to_mesh()
        try:
            m.calc_loop_triangles()
            f=np.empty((len(m.loop_triangles),3),np.int32)
            v=np.empty((len(m.vertices),3),np.float32)
            m.vertices.foreach_get('co',v.ravel())
            m.loop_triangles.foreach_get('vertices',f.ravel())
            mat=np.asarray(ev.matrix_world)
            v=v@mat[:3,:3].T+mat[:3,3]
            if np.linalg.det(mat[:3,:3])<0: f=f[:,::-1]
            if not len(f) or not np.isfinite(v).all(): raise ValueError(obj.name)
            file=f"print-{len(meshes):03d}.npz"
            np.savez_compressed(work/file,v=v,f=f)
            meshes.append(dict(name=obj['print_name'],file=file,role=obj['role'],parent=obj['print_group'],
                               profile=obj['profile'],rotation=list(obj['print_rotation_xyz'])))
        finally:
            ev.to_mesh_clear()
    if sorted(m['name'] for m in meshes)!=sorted(json.loads(scene['expected_parts'])):
        raise ValueError("Finished scene membership changed; update the named print groups first")
    (work/'print.json').write_text(json.dumps(dict(meshes=meshes)))
else:
    config=json.loads(Path(args[1]).read_text('utf-8-sig'))
    if args[0]=='extract':
        _,_,ev,_,v,f=get_source(config)
        np.savez(args[2],v=v,f=f)
        ev.to_mesh_clear()
    else:
        assemble(config,Path(args[2]),Path(args[3]))

