"""Blender-side gallery construction. Begin in a clean seed for each gallery."""
import bpy, json, sys, textwrap
from pathlib import Path
from math import ceil
from mathutils import Vector
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT.parent/"joint-reference/scripts"))
from blender_scene import group,obj,mesh,rect,label,layer,base_scene,camera,place_group

def build(payload,destination):
    if len(bpy.data.objects) or len(bpy.data.scenes)!=1:
        raise RuntimeError("Build in a clean empty seed")
    data=json.loads(Path(payload).read_text(encoding="utf8"))
    records=data["records"];g=data["group"]
    if records and "study_scene" in next(iter(records.values()))["info"]:
        sys.path.insert(0,str(ROOT/"scripts"))
        from phase2_scene import build as build_concepts
        return build_concepts(data,destination,"pilot" if Path(payload).parent.name=="pilot" else "full")
    board=bpy.context.scene
    board.name="00 · "+data["title"]
    base_scene(board)
    board["gallery_id"]=g
    board["stage"]="pilot" if Path(payload).parent.name=="pilot" else "full"
    top=group(g+" Gallery",board.collection)
    camera(board,top,0,0,240)
    rect(top,"Gallery ground",-121,-71,242,142,-2,"ink")
    label(top,("PHASE 1   /   "+g+"   /   FDM DESIGN REFERENCE").upper(),-114,61,2.4,"accent")
    label(top,data["title"],-114,50,8)
    label(top,"Select a numbered scene to inspect its master, section and operating sequence.",-114,44,2.45,"muted")
    cols=3 if g=="A" else 4
    nrows=ceil(len(records)/cols)
    h=82 if g=="A" else min(41,103/nrows)
    w=228/cols
    for idx,(pid,d) in enumerate(records.items()):
        info=d["info"];title=info["name"]
        scene=bpy.data.scenes.new(pid+" · "+title)
        bpy.context.window.scene=scene
        base_scene(scene)
        c=group(pid+" study",scene.collection)
        master=group(info["collection"],c)
        master.asset_mark();master.asset_data.description=(title+" | "+info["intent"])[:200]
        master["pattern_id"]=pid;master["fit_status"]=info["fit_status"]
        drawn={};colors={}
        for i,n in enumerate(d["master"]):
            colors[n]="sand" if n in info["nonprintable_proxies"] else ("teal","bronze","violet","mint","sand")[i%5]
        def materialize(mapping):
            result={}
            for name,key in mapping.items():
                color=colors.get(name,"violet" if name=="Cutter" else "mint")
                tag=(key,color)
                if tag not in drawn:drawn[tag]=mesh(pid+" "+name,data["meshes"][key],color)
                result[name]=drawn[tag]
            return result
        native=materialize(d["master"])
        def hidden(coll):
            scene.view_layers[0].update()
            layer(scene.view_layers[0].layer_collection,coll).exclude=True
        proxies=group(pid+" HARDWARE AND GAUGES",c)
        for n,m in native.items():
            target=master if n in info["export_parts"] else proxies
            o=obj(target,pid+" "+n,m)
            o["component"]=n;o["pattern_id"]=pid;o["export_solid"]=target==master
        hidden(master);hidden(proxies)
        tools=group(pid+" CUTTERS AND STOCK",c)
        for n,m in materialize(d["tools"]).items():
            o=obj(tools,pid+" "+n,m);o["role"]="Construction";o["export_solid"]=False
        hidden(tools)
        for v,parts in d["variants"].items():
            vc=group(pid+" VAR "+v,c)
            vc.asset_mark();vc.asset_data.description=title+" | "+v
            for n,m in materialize(parts).items():
                o=obj(vc,pid+" "+v+" "+n,m)
                o["component"]=n;o["export_solid"]=n not in info["nonprintable_proxies"]
            hidden(vc)
        camera(scene,c,0,0,240)
        rect(c,"Study ground",-121,-71,242,142,-2,"ink")
        label(c,pid+"   /   "+data["title"].upper(),-113,61,2.4,"accent")
        label(c,title,-113,50,6.7)
        label(c,"\n".join(textwrap.wrap(info["intent"],120)),-113,44,2.4,"muted")
        def card(name,items,x,y,width,height):
            cc=group(pid+" "+name,c)
            rect(cc,"Study panel",x-width/2,y-height/2-5,width,height+5,-1,"tile")
            label(cc,name,x-width/2+2,y-height/2-3,2,"accent")
            if items:place_group(cc,name,materialize(items),{},x,y,width-5,height-2)
        states=d["states"]
        initial=next((s for s in states if s["kind"]=="assembly"),None)
        op=[s for s in states if s["kind"]=="operation"]
        card("ASSEMBLED",d["master"],-77,23,70,29)
        construction=d["tools"]
        card(("PROTECTED ENVELOPES" if pid=="A02" else "STOCK AND CUTTER") if construction else "ASSEMBLY ENTRY",
             construction or (initial or (states or [{"parts":d["master"]}])[0])["parts"],0,23,70,29)
        card("SECTION",d["section"],77,23,70,29)
        extra=list(d["variants"].items())
        featured=next((s for s in op if s["label"]=="Button open and close" and s["progress"]==.5),None)
        if op:extra.insert(0,("OPEN AT STOP" if featured else "OPERATING",(featured or next((s for s in op if s["progress"]==.5),op[0]))["parts"]))
        for i,(n,items) in enumerate(extra[:4]):
            width=min(72,220/len(extra[:4]))
            card(n,items,-111+width*(i+.5),-13,width-2,22)
        label(c,"INSTALLATION",-113,-35,2,"accent")
        label(c,"\n".join(textwrap.wrap(info["installation"],130)),-113,-40,2.45)
        label(c,"RELEASE AND RETENTION",-113,-50,2,"accent")
        label(c,"\n".join(textwrap.wrap(info["release"]+" "+info["retention"],145)),-113,-55,2.25,"muted")
        # Discrete actual evaluated kinematic poses. Meshes are shared when stationary.
        if states:
            mo=bpy.data.scenes.new(pid+" · Sequence")
            base_scene(mo)
            col=group(pid+" Operating sequence",mo.collection)
            seq_objects={};all_bounds=[]
            for i,s in enumerate(states):
                frame=1+12*i
                mo.timeline_markers.new(s["label"]+" / "+str(round(100*s["progress"]))+"%",frame=frame)
                active=set()
                for name,m in materialize(s["parts"]).items():
                    key=(name,m.name);active.add(key)
                    if key not in seq_objects:
                        actor=obj(col,pid+" pose "+name,m);seq_objects[key]=actor
                        actor.hide_render=actor.hide_viewport=True
                        for prop in ("hide_render","hide_viewport"):actor.keyframe_insert(data_path=prop,frame=0)
                        coords=[v.co for v in m.vertices]
                        all_bounds.extend((Vector([min(v[j] for v in coords) for j in range(3)]),Vector([max(v[j] for v in coords) for j in range(3)])))
                for key,actor in seq_objects.items():
                    actor.hide_render=actor.hide_viewport=key not in active
                    for prop in ("hide_render","hide_viewport"):actor.keyframe_insert(data_path=prop,frame=frame)
            lo=Vector([min(v[j] for v in all_bounds) for j in range(3)])
            hi=Vector([max(v[j] for v in all_bounds) for j in range(3)])
            centre=(lo+hi)/2
            cd=bpy.data.cameras.new(pid+" motion lens");cd.type="ORTHO";cd.ortho_scale=max(20,(hi-lo).length*1.45);cd.clip_end=2500
            cam=obj(col,pid+" sequence camera",cd);cam.location=centre+Vector((150,-210,145))
            cam.rotation_euler=(centre-cam.location).to_track_quat("-Z","Y").to_euler();mo.camera=cam
            mo.frame_end=12*len(states);mo.frame_set(1)
        x=-114+w*(idx%cols);y=40-h*(idx//cols+1)
        rect(top,pid+" tile",x,y,w-2,h-2,-1,"tile")
        label(top,pid,x+1.8,y+h-5.2,1.95,"accent")
        tile=native
        if g=="G13" or pid=="A04":tile={n:m for n,m in native.items() if n in info["export_parts"]}
        if featured:tile=materialize(featured["parts"])
        place_group(top,pid,tile,{},x+(w-2)/2,y+h*.55,w-8,h*.57)
        label(top,"\n".join(textwrap.wrap(title,32)),x+1.8,y+4.1,2.3)
        note=bpy.data.texts.new(pid+" • Pattern record");note.write(json.dumps(info,indent=2,ensure_ascii=False))
    bpy.context.window.scene=board
    for area in bpy.context.window.screen.areas:
        if area.type=="VIEW_3D":
            s=area.spaces.active;s.overlay.show_overlays=False;s.clip_end=2500;s.shading.type="SOLID";s.shading.color_type="MATERIAL"
            s.region_3d.view_perspective="CAMERA";s.region_3d.view_camera_zoom=4
    bpy.ops.wm.save_as_mainfile(filepath=str(Path(destination).resolve()),compress=True)

if __name__=="__main__":
    build(*sys.argv[sys.argv.index("--")+1:])

