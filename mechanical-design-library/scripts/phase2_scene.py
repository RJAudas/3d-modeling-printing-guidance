"""Lay out isolated source views, reusable native masters and static inspection cards."""
from pathlib import Path
import json
import textwrap
import bpy
from mathutils import Vector, Matrix
from blender_file import group,obj,mesh,rect,label,layer,base_scene,camera,place_group

COLORS=("teal","bronze","mint","violet")
def canvas(scene):
    base_scene(scene)
    scene.view_settings.exposure=.65
    c=group(scene.name+" · board",scene.collection)
    camera(scene,c,0,0,240)
    rect(c,"Ground",-121,-71,242,142,-2,"ink")
    return c

def panels(pid,d):
    info=d["info"];states=d["states"]
    entry=next((s for s in states if s["kind"]=="assembly" and s["progress"]==0),None)
    ops=[s for s in states if s["kind"]=="operation"]
    variants=list(d["variants"].items())
    default="SEATED" if entry else "FEATURE"
    cards=[(default,d["master"])]
    if variants:
        cards.extend((n.upper(),parts) for n,parts in variants)
    if entry and not variants:cards.append(("INSTALLATION ENTRY",entry["parts"]))
    if ops:
        state=next((s for s in reversed(ops) if s["progress"]==1),ops[-1])
        if pid in ("G06-006",):state=next((s for s in ops if s["progress"]==.5),state)
        if pid.startswith("G07") or pid=="G16-005":
            mid=next((s for s in reversed(ops) if s["progress"]==.5),None)
            if mid:cards.append(("PAWL OVER TOOTH" if mid["label"].startswith("Follow tooth") else "DISENGAGED",mid["parts"]))
        cards.append(("SCHEMATIC DEFLECTION" if pid.startswith("G06") else "END OF TRAVEL",state["parts"]))
    if pid=="G16-005":
        cards.append(("TANG THROUGH OPENING",states[1]["parts"]))
    if pid=="G16-006":
        cards[1]=("SEPARATED PLATES",next(s for s in states if s["label"]=="Bring mating faces together" and s["progress"]==0)["parts"])
    if len(cards)<4 and d["section"]:cards.append(("SECTION",d["section"]))
    if pid=="G18-004":
        return [("AS PRINTED",d["master"]),("REMOVABLE WEB  /  0.20 MM",d["section"]),
                ("AFTER REMOVAL",{k:v for k,v in d["section"].items() if k!="Removable web"})]
    return cards[:4]

def load_arrow(c,transform,start,end):
    a=transform@Vector(start);b=transform@Vector(end)
    direction=Vector((b.x-a.x,b.y-a.y))
    if direction.length<.1:return
    direction.normalize();normal=Vector((-direction.y,direction.x))
    tip=Vector((b.x,b.y));tail=Vector((a.x,a.y));neck=tip-2*direction
    pts=[tail+.27*normal,neck+.27*normal,neck+.95*normal,tip,neck-.95*normal,neck-.27*normal,tail-.27*normal]
    from blender_scene import mat
    m=bpy.data.meshes.new("Illustrative input arrow");m.from_pydata([(p.x,p.y,100) for p in pts],[],[list(range(7))]);m.materials.append(mat("accent"));obj(c,"Input direction · display only",m)

def build(data,destination,stage):
    board=bpy.context.scene;g=data["group"];board.name="00 · "+data["title"]
    board["gallery_id"]=g;board["stage"]=stage;top=canvas(board)
    label(top,"PHASE 2    /    "+g+"    /    FDM DESIGN REFERENCE",-114,61,2.4,"accent")
    label(top,data["title"],-114,51,7)
    label(top,"Choose a numbered scene to inspect the parts, print orientation and design limits.",-114,44,2.65,"muted")
    for ix,(pid,d) in enumerate(data["records"].items()):
        r=d["info"];alias=r["implementation"]=="alias";scene=bpy.data.scenes.new(r["study_scene"])
        bpy.context.window.scene=scene;c=canvas(scene);scene["pattern_id"]=pid
        local=group(r["local_collection"],scene.collection);local["pattern_id"]=pid
        if alias:local["canonical_ref"]=r["canonical_ref"]
        else:local.asset_mark();local.asset_data.description=r["intent"][:200]
        palette={n:("sand" if n in r["nonprintable_proxies"] else COLORS[i%len(COLORS)]) for i,n in enumerate(d["master"])}
        cache={}
        def meshes(items):
            out={}
            for n,k in items.items():
                family=n.split(" cut ")[0]
                color="bronze" if family=="Removable web" else palette.get(family,"muted" if family=="Comparison" else "teal")
                key=(k,color)
                if key not in cache:cache[key]=mesh(pid+" · "+n,data["meshes"][k],color)
                out[n]=cache[key]
            return out
        def hidden(coll):
            scene.view_layers[0].update()
            layer(scene.view_layers[0].layer_collection,coll).exclude=True
        def members(items,coll,allow):
            for n,m in meshes(items).items():
                o=obj(coll,pid+" · "+n,m);o["component"]=n;o["export_solid"]=allow and n not in r["nonprintable_proxies"]
        members({n:k for n,k in d["master"].items() if n in r["export_parts"]},local,not alias);hidden(local)
        for title,items in [("HARDWARE AND GAUGES",{n:k for n,k in d["master"].items() if n in r["nonprintable_proxies"]}),("CONSTRUCTION",d["tools"])]:
            if items:
                sub=group(pid+" "+title,scene.collection);members(items,sub,False);hidden(sub)
        for variant,items in d["variants"].items():
            sub=group(pid+" VAR "+variant,scene.collection);members(items,sub,not alias)
            if not alias:sub.asset_mark()
            hidden(sub)
        label(c,pid+"    /    "+data["title"].upper(),-113,62,2.35,"accent")
        label(c,r["name"],-113,52,7)
        label(c,r["intent"],-113,45,2.8,"muted")
        cards=panels(pid,d);w=228/len(cards)
        arrows={"G06-001":((21,0,13),(21,0,8)),"G06-002":((0,0,14),(0,0,9)),
                "G14-001":((0,-4,9),(0,-4,2.5)),"G14-002":((-19,0,15),(-13.5,0,15))}
        for j,(name,items) in enumerate(cards):
            x=-114+w*j;sub=group(pid+" · "+name,c)
            rect(sub,"View panel",x,-12,w-2,51,-1,"tile")
            label(sub,name,x+2,-8.5,2.1,"accent")
            poses={}
            if name=="SECTION" or (pid=="G18-004" and j>0):
                from blender_scene import VIEW
                # Face the exposed cut directly so the keeper lips and pockets remain visible.
                bases={"X":((0,1,0),(0,0,1),(1,0,0)),"Y":((-1,0,0),(0,0,1),(0,1,0)),
                       "Z":((1,0,0),(0,1,0),(0,0,1))}
                face=Matrix(bases[r["section_plane_mm"]["axis"]]).to_4x4()
                poses={part:VIEW.inverted()@face for part in items}
            place_group(sub,name,meshes(items),poses,x+(w-2)/2,15,w-7,40)
            if j==0 and pid in arrows:
                display=next(o for o in sub.objects if o.get("role")=="Display only")
                load_arrow(sub,display.matrix_world,*arrows[pid])
        for y,title,body in [(-19,"HOW TO USE",r["installation"]),(-34,"WHAT HOLDS OR LIMITS IT"," ".join(s for s in (r["release"],r["retention"]) if s)),
                             (-49,"PRINT ORIENTATION AND INSPECTION",r["print_considerations"])]:
            label(c,title,-113,y,2,"accent")
            label(c,"\n".join(textwrap.wrap(body,145)),-113,y-4.6,2.5)
        footer=("Source master   "+r["canonical_ref"]+"   /   "+r["asset"]) if alias else ("Append   "+r["collection"])
        label(c,footer,-113,-65,2.05,"muted")
        x=-114+(ix%3)*76;y=40-(ix//3+1)*49
        rect(top,pid+" tile",x,y,74,47,-1,"tile")
        label(top,pid+("    /    SOURCE "+r["canonical_ref"] if alias else ""),x+2,y+41.5,2.15,"accent")
        place_group(top,pid,meshes(d["master"]),{},x+37,y+25,66,29)
        label(top,r["name"],x+2,y+4.2,2.7)
        bpy.data.texts.new(pid+" · Design record").write(json.dumps(r,ensure_ascii=False,indent=2))
    bpy.context.window.scene=board
    for sc in bpy.data.scenes:sc.unit_settings.length_unit="MILLIMETERS"
    for a in bpy.context.screen.areas:
        if a.type=="VIEW_3D":
            sp=a.spaces.active;sp.overlay.show_overlays=False;sp.clip_end=2400;sp.shading.color_type="MATERIAL"
            sp.region_3d.view_perspective="CAMERA";sp.region_3d.view_camera_zoom=4
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(Path(destination).resolve()),compress=True)

