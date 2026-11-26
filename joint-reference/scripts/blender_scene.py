"""Build Blender inspection scenes from build_joint_library.py's interchange file.
From Blender run build(staging, output). A rebuild works in a fresh file or
the original one-object plate scene. Existing library files are never replaced
by this script unless explicitly opened as a new empty named seed.
"""
import bpy
from mathutils import Matrix,Vector,Quaternion
from pathlib import Path
from math import radians
import json
import textwrap

PALETTE={"bronze":(.90,.38,.10,1),"teal":(.065,.46,.54,1),"violet":(.5,.33,.70,1),
         "sand":(.84,.67,.34,1),"mint":(.24,.69,.53,1),"ink":(.065,.105,.16,1),
         "paper":(.93,.94,.91,1),"muted":(.60,.71,.75,1),"tile":(.105,.155,.20,1),
         "accent":(.45,.84,.74,1)}
ROLES=["bronze","teal","violet","sand","mint","teal","bronze"]
def mat(key):
    name="Reference • "+key
    m=bpy.data.materials.get(name)
    if not m:
        m=bpy.data.materials.new(name)
        m.diffuse_color=PALETTE[key]
        m.use_nodes=True
        node=next(n for n in m.node_tree.nodes if n.type=="BSDF_PRINCIPLED")
        node.inputs["Base Color"].default_value=PALETTE[key]
        node.inputs["Roughness"].default_value=.6
    return m
def group(name,parent):
    c=bpy.data.collections.new(name)
    parent.children.link(c)
    return c
def obj(c,name,data):
    o=bpy.data.objects.new(name,data)
    c.objects.link(o)
    return o
def mesh(name,data,color):
    m=bpy.data.meshes.new(name)
    m.from_pydata(data["v"],[],data["f"])
    m.update()
    m.materials.append(mat(color))
    return m
def rect(c,name,x,y,w,h,z,color):
    m=bpy.data.meshes.new(name)
    m.from_pydata([(x,y,z),(x+w,y,z),(x+w,y+h,z),(x,y+h,z)],[],[(0,1,2,3)])
    m.materials.append(mat(color))
    return obj(c,name,m)
def label(c,txt,x,y,size,color="paper",z=.1):
    curve=bpy.data.curves.new("Label","FONT")
    curve.body=txt
    curve.size=size
    curve.space_line=1.04
    curve.materials.append(mat(color))
    o=obj(c,txt[:48],curve)
    o.location=(x,y,z)
    return o
def layer(root,c):
    if root.collection==c:return root
    for child in root.children:
        match=layer(child,c)
        if match:return match
def base_scene(scene):
    scene.unit_settings.system="METRIC"
    scene.unit_settings.scale_length=.001
    scene.unit_settings.length_unit="MILLIMETERS"
    scene.render.engine="BLENDER_WORKBENCH"
    s=scene.display.shading
    s.light="STUDIO"
    s.color_type="MATERIAL"
    s.show_shadows=False
    s.show_cavity=True
    s.cavity_type="WORLD"
    s.cavity_ridge_factor=1.0
    s.show_specular_highlight=False
    s.background_type="WORLD"
    w=bpy.data.worlds.get("Reference ground") or bpy.data.worlds.new("Reference ground")
    w.color=(.033,.049,.068)
    scene.world=w
    scene.view_settings.view_transform="Standard"
    scene.render.resolution_percentage=100
    scene.render.resolution_x=1900
    scene.render.resolution_y=1100
    scene.render.image_settings.file_format="PNG"
def camera(scene,c,x,y,width):
    data=bpy.data.cameras.new(scene.name+" lens")
    data.type="ORTHO"
    data.ortho_scale=width
    data.clip_end=1500
    o=obj(c,scene.name+" | inspection camera",data)
    o.location=(x,y,500)
    scene.camera=o

def pose(step,t):
    loc=Vector(step["start"]).lerp(Vector(step["end"]),t)
    ang=step["angles"][0]*(1-t)+step["angles"][1]*t
    p=Vector(step["pivot"])
    return Matrix.Translation(loc+p) @ Matrix.Rotation(radians(ang),4,Vector(step["axis"])) @ Matrix.Translation(-p)

VIEW=(Matrix.Rotation(radians(-54),4,"X") @ Matrix.Rotation(radians(-28),4,"Z"))
def place_group(c,prefix,meshes,poses,x,y,w,h,scale=None):
    bounds=[]
    for key,m in meshes.items():
        trans=VIEW @ poses.get(key,Matrix.Identity(4))
        mm=m.vertices
        # Transform the eight bounding-box corners for reproducible framing.
        coords=[v.co for v in mm]
        lo=[min(v[i] for v in coords) for i in range(3)]
        hi=[max(v[i] for v in coords) for i in range(3)]
        bounds.extend(trans@Vector((a,b,d)) for a in (lo[0],hi[0]) for b in (lo[1],hi[1]) for d in (lo[2],hi[2]))
    lo=Vector([min(v[i] for v in bounds) for i in range(3)])
    hi=Vector([max(v[i] for v in bounds) for i in range(3)])
    fit=scale or min(w/max(hi.x-lo.x,.01),h/max(hi.y-lo.y,.01))
    mid=(lo+hi)*.5
    base=Matrix.Translation((x-fit*mid.x,y-fit*mid.y,2-fit*lo.z))@Matrix.Scale(fit,4)@VIEW
    for key,m in meshes.items():
        o=obj(c,prefix+" "+key,m)
        o.matrix_world=base@poses.get(key,Matrix.Identity(4))
        o["role"]="Display only"
    return fit

def build(staging,output):
    output=Path(output).resolve()
    if bpy.data.filepath and Path(bpy.data.filepath).resolve()!=output:
        raise RuntimeError("Open file differs from the named seed")
    if not bpy.data.filepath and output.exists():raise FileExistsError(output)
    if len(bpy.data.scenes)!=1 or any(o.name not in {"build plate","Cube","Camera","Light"} for o in bpy.data.objects):
        raise RuntimeError("Use a fresh seed or the verified plate scene")
    seed=bpy.context.scene
    seed.name="99 · Original setup"
    root=Path(__file__).resolve().parents[1]
    catalog=json.loads((root/"joint-manifest.json").read_text(encoding="utf-8"))
    geo=json.loads(Path(staging).read_text(encoding="utf-8"))
    overview=bpy.data.scenes.new("00 · Joint index")
    base_scene(overview)
    board=group("Index • lettering and board",overview.collection)
    camera(overview,board,0,2,242)
    rect(board,"Index ground",-121,-69,242,143,-2,"ink")
    label(board,"FDM  /  MECHANICAL REFERENCE",-114,62,2,"accent")
    label(board,"Joint library",-114,53.6,8)
    label(board,"Choose a numbered scene to inspect the profile, assembly path and section.",-114,48.8,2.4,"muted")
    for i,name in enumerate(("SLIDING & CAPTIVE PROFILES","SNAPS, PIVOTS & LOCKS","PANEL JOINTS & ENCLOSURES")):
        label(board,name,-114,40-36*i,2,"accent")
    instructions=bpy.data.texts.new("START HERE • Joint reference")
    instructions.write("Choose 00 · Joint index for the gallery. The scene selector lists A01 and J01–J21. Each detail scene has labeled display studies and a hidden, asset-marked MASTER collection in actual millimetres. Append that collection by exact ID. The board and all display objects are inspection aids. See ../joint-catalog.md and ../tests/joint-test-plan.md next to blender/.\n\n")
    for jid,d in geo.items():
        entry=catalog[jid]
        title=entry["name"]
        scene=bpy.data.scenes.new(jid+" · "+title)
        bpy.context.window.scene=scene
        base_scene(scene)
        top=group(entry["collection"],scene.collection)
        masters=group(entry["master_collection"],top)
        masters.asset_mark()
        masters.asset_data.description=(title+" | "+entry["use"])[:200]
        masters["joint_id"]=jid
        masters["fit"]="Nominal geometry; fit inputs unresolved for these masters."
        masters["units"]="mm"
        ids=list(d["parts"])
        def make_meshes(items,tag):
            chest_colors={"Front":"teal","Back":"teal","Left":"bronze","Right":"bronze","Floor":"sand","Collar":"violet","Lid":"mint"} if jid in ("J20","J21","A01") else {}
            return {n:mesh(jid+" "+tag+" "+n,data,chest_colors.get(n,ROLES[ids.index(n)%len(ROLES)] if n in ids else ROLES[i%len(ROLES)]))
                    for i,(n,data) in enumerate(items.items())}
        master=make_meshes(d["parts"],"master mesh")
        for name,m in master.items():
            o=obj(masters,jid+" MASTER "+name,m)
            o["joint_id"]=jid
            o["component"]=name
            o["role"]="Nominal master"
        scene.view_layers[0].update()
        layer(scene.view_layers[0].layer_collection,masters).exclude=True
        notes=group(jid+" HELPERS",top)
        rect(notes,"Study ground",-119,-71,238,144,-2,"ink")
        camera(scene,notes,0,1,242)
        label(notes,jid+"   /   "+entry["family"].upper(),-113,63,2.3,"accent")
        label(notes,title,-113,54,7)
        label(notes,entry["use"],-113,48,2.7,"muted")
        poses={}
        for step in d["steps"]:
            if step["part"] not in poses:poses[step["part"]]=pose(step,0)
        if jid=="A01":
            poses["Collar"]=Matrix.Translation((0,0,82))
            poses["Lid"]=Matrix.Translation((0,0,112))
        def panel(labeltext,tag,shapes,positions,x,y,w=70,h=35):
            c=group(jid+" "+tag,top)
            rect(c,"Study tile",x-w/2,y-h/2-5,w,h+5,-.8,"tile")
            label(c,labeltext,x-w/2+2,y-h/2-3,2,"accent")
            return place_group(c,tag,shapes,positions,x,y,w-6,h-2)
        panel("01    ENGAGED","ASSEMBLED",master,{},-76,24)
        panel("02    ASSEMBLY PATH","EXPLODED",master,poses,0,24)
        sections=make_meshes(d["sections"],"section mesh")
        panel("03    CUTAWAY","SECTION",sections,{},76,24)
        # Physical direction is recorded in the local frame, independent of board projection.
        first=d["steps"][0]
        direction=Vector(first["end"])-Vector(first["start"])
        if direction.length:
            c=group(jid+" Motion arrow",notes)
            v=VIEW.to_3x3()@direction.normalized()
            u=Vector((v.x,v.y,0)).normalized()
            side=Vector((-u.y,u.x,0))
            a=Vector((24,36,23)); b=a+6*u
            points=[a-side*.35,b-u*2-side*.35,b-u*2-side*1.3,b,b-u*2+side*1.3,b-u*2+side*.35,a+side*.35]
            me=bpy.data.meshes.new("Motion arrow")
            me.from_pydata(points,[],[list(range(len(points)))])
            me.materials.append(mat("accent"))
            obj(c,"Insertion direction · "+first["part"],me)
        extras=[]
        for k,(variant,items) in enumerate(d["variants"].items()):
            variants=group(jid+" VARIANT "+variant,top)
            raw=make_meshes(items,"v"+str(k))
            for n,m in raw.items(): obj(variants,jid+" "+variant+" "+n,m)
            scene.view_layers[0].update()
            layer(scene.view_layers[0].layer_collection,variants).exclude=True
            extras.append((variant,raw))
        if d.get("coupons"):
            coupons=group(jid+" TEST_COUPON",top)
            raw=make_meshes(d["coupons"],"matched pilot")
            for n,m in raw.items():obj(coupons,jid+" COUPON "+n,m)
            coupons["source"]="See tests/pilot-results.json for source revision, scale, paired 3MF and test status"
            scene.view_layers[0].update()
            layer(scene.view_layers[0].layer_collection,coupons).exclude=True
            extras.append(("Matched print pilot",raw))
        for i,(name,mm) in enumerate(extras):
            width=min(69,220/len(extras))
            panel(name,"Study "+name,mm,{},-110+width*(i+.5),-16,width-2,23)
        label(notes,"ASSEMBLY & RELEASE",-112,-38,2,"accent")
        label(notes,"\n".join(textwrap.wrap(entry["access"],128)),-112,-43,2.6)
        label(notes,"RETENTION",-112,-53,2,"accent")
        label(notes,"\n".join(textwrap.wrap(entry["retention"],135)),-112,-58,2.45,"muted")
        info=bpy.data.texts.new(jid+" • Mechanism notes")
        info.write(title+"\n\n"+"\n\n".join(entry[k] for k in ("use","access","retention","limitation","print_note")))
        info.write("\n\nNominal reference. Physical test pending.\nAppend collection: "+entry["master_collection"])
        # A second scene contains actual successive poses at constant scale.
        # Frames only display parts installed through the current step.
        if len(d["steps"])>1 or jid in ("J08","J14","J21"):
            motion=bpy.data.scenes.new(jid+" · Motion")
            base_scene(motion)
            stage=group(jid+" Assembly sequence",motion.collection)
            actors={n:obj(stage,jid+" MOVE "+n,m) for n,m in master.items()}
            moving={s["part"] for s in d["steps"]}
            seq_end=1+30*len(d["steps"])
            for n,o in actors.items():
                o.rotation_mode="QUATERNION"
                o.hide_viewport=n in moving
                o.hide_render=n in moving
                for prop in ("hide_viewport","hide_render"):o.keyframe_insert(data_path=prop,frame=0)
            for k,step in enumerate(d["steps"]):
                o=actors[step["part"]]
                start=1+30*k
                motion.timeline_markers.new(step["label"],frame=start)
                for s in range(31):
                    frame=start+s
                    loc,rot,_=pose(step,s/30).decompose()
                    o.location,o.rotation_quaternion=loc,rot
                    for prop in ("location","rotation_quaternion"):o.keyframe_insert(data_path=prop,frame=frame)
                o.hide_viewport=o.hide_render=False
                for prop in ("hide_viewport","hide_render"):o.keyframe_insert(data_path=prop,frame=start)
            # Inspect at physical scale. Camera includes the exploded route.
            data=bpy.data.cameras.new(jid+" motion lens")
            data.type="ORTHO";data.ortho_scale=240 if jid in ("A01","J20","J21") else 75;data.clip_end=2000
            cam=obj(stage,jid+" motion camera",data)
            focus=Vector((12,0,22)) if jid in ("A01","J20","J21") else Vector((0,0,5))
            cam.location=focus+Vector((145,-180,130))
            cam.rotation_euler=(focus-cam.location).to_track_quat("-Z","Y").to_euler()
            motion.camera=cam
            motion.frame_end=seq_end
            motion.frame_set(1)
        if jid=="A01":
            rect(board,"Enclosure tile",55,47,59,21,-.7,"tile")
            place_group(board,"A01 preview",master,{},95,57,29,18)
            label(board,"A01   /   ASSEMBLY",57,61,1.7,"accent")
            label(board,"Panel\nenclosure",57,55,3.6)
        else:
            i=int(jid[1:])-1
            x=-114+(i%7)*32.8; y=7-(i//7)*36
            rect(board,jid+" tile",x,y,31,31,-.7,"tile")
            # A partial explode keeps mating surfaces legible in small thumbnails.
            preview={}
            for step in d["steps"]:
                if step["part"] not in preview:preview[step["part"]]=pose(step,.72)
            place_group(board,jid+" preview",master,preview,x+15.5,y+17.5,26,16)
            label(board,jid,x+1.4,y+27.6,1.9,"accent")
            label(board,"\n".join(textwrap.wrap(title,21)),x+1.4,y+5.8,2.35)
    bpy.context.window.scene=overview
    for screen in [bpy.context.window.screen]:
        for area in screen.areas:
            if area.type=="VIEW_3D":
                space=area.spaces.active
                space.overlay.show_overlays=False
                space.clip_end=2500
                space.shading.type="SOLID"
                space.shading.color_type="MATERIAL"
                space.region_3d.view_perspective="CAMERA"
                space.region_3d.view_camera_zoom=4
    seed["preserved_setup"]=True
    bpy.ops.wm.save_as_mainfile(filepath=str(output),compress=True)
    return len(geo)

if __name__=="__main__":
    import sys
    args=sys.argv[sys.argv.index("--")+1:]
    build(*args)

