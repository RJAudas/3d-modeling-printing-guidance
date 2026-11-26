"""Generate the reference meshes, manifest, catalog and digital measurements.
Run in ordinary Python with numpy and manifold3d, then run blender_scene.py.
The intermediate JSON is disposable and can live outside the library.
"""
import argparse
from dataclasses import asdict
from itertools import combinations
import json
import hashlib
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import numpy as np
from examples import build,chest_hardware,turn,PIVOT,CARD_PROBE,box,mf
from catalog_data import GUIDE
from interfaces import describe

ROOT=Path(__file__).resolve().parents[1]
FIT_SOURCE="Etsy Modeling/skill_packages/design-durable-fdm-parts/SKILL.md#guide-entry-seat-progressively-and-retain-deliberately"
FIT_GUIDE="Etsy Modeling/guides/ai_blender_printing.md#add-pegs-holes-and-dovetail-connectors"
EPS=1e-4  # Intersection volume reporting threshold in mm³, unrelated to fit.
def save(path,value):
    path.write_text(json.dumps(value,indent=2,allow_nan=False,ensure_ascii=False)+"\n",encoding="utf-8")
def solid_mesh(s):
    # Blender stores float32 coordinates. Condition at that precision before
    # validation and retain the largest shell only if the remainder has zero volume.
    bodies=sorted(s.decompose(),key=lambda m:abs(m.volume()),reverse=True)
    assert bodies and all(abs(m.volume())<1e-7 for m in bodies[1:]),"Unexpected extra shell"
    solid=bodies[0].simplify(0.00001)
    for _ in range(4):
        m=solid.to_mesh()
        v=np.array(m.vert_properties[:,:3],dtype=np.float32,order="C")
        f=np.array(m.tri_verts,dtype=np.uint32,order="C")
        recon=mf.Manifold(mf.Mesh(v,f))
        assert recon.status()==mf.Error.NoError
        tris=v[f].astype(float)
        areas=np.linalg.norm(np.cross(tris[:,1]-tris[:,0],tris[:,2]-tris[:,0]),axis=1)/2
        if len(np.unique(v,axis=0))==len(v) and min(areas)>1e-12 and len(recon.decompose())==1:break
        solid=max(recon.decompose(),key=lambda b:b.volume()).simplify(.00005)
    else:raise ValueError("Degenerate float mesh")
    assert abs(recon.volume()-s.volume())<max(.001,s.volume()*1e-5)
    digest=hashlib.sha256(v.astype("<f4").tobytes()+f.astype("<u4").tobytes()).hexdigest()
    return dict(v=v.tolist(),f=f.tolist()),dict(triangles=len(f),mesh_sha256=digest,min_face_mm2=float(min(areas)),volume_mm3=round(recon.volume(),5),
                                 bounds_mm=list(recon.bounding_box()),connected_shells=1,kernel_status="NoError")

def crop_section(p,axis,cut):
    normal=[0,0,0]
    normal[axis]=-1
    return p.trim_by_plane(normal,-cut)

def fmt_title(jid):
    return jid+"_"+GUIDE[jid].name.upper().replace("-"," ").replace(" ","_")

def pilot_meshes(jid,receipt):
    if "filename" not in receipt:return {}
    with ZipFile(ROOT/"exports"/receipt["filename"]) as z:
        settings=ET.fromstring(z.read("Metadata/model_settings.config"))
        names={e.find("metadata[@key='name']").get("value"):e.get("id") for e in settings.findall("object")}
        root=ET.fromstring(z.read("3D/3dmodel.model"))
        parts={}
        for name,target in receipt["components"].items():
            assembly=root.find(".//{*}object[@id='"+names[name]+"']")
            comp=assembly.find(".//{*}component")
            if comp is None:mesh=assembly.find("{*}mesh")
            else:
                path=next(v for k,v in comp.attrib.items() if k.endswith("}path"))
                xml=ET.fromstring(z.read(path.lstrip("/")))
                mesh=xml.find(".//{*}object[@id='"+comp.get("objectid")+"']/{*}mesh")
            vs=np.array([[float(e.get(d)) for d in "xyz"] for e in mesh.find("{*}vertices")])
            fs=[[int(e.get(d)) for d in ("v1","v2","v3")] for e in mesh.find("{*}triangles")]
            bb=np.array(target["bounds_mm"])
            assert np.max(np.abs(np.ptp(vs,axis=0)-(bb[3:]-bb[:3])))<.001
            vs+=bb[:3]-vs.min(axis=0)
            parts[name]={"v":vs.tolist(),"f":fs}
        return parts

def validate(jid,e):
    rows=[]
    for step in e.steps:
        targets=step.against or tuple(n for n in e.parts if n!=step.part)
        n=max(49,int(abs(step.angles[1]-step.angles[0])*2)+1)
        maxima={k:0. for k in targets}
        for t in np.linspace(0,1,n):
            moved=step.pose(e.parts[step.part],float(t))
            for k in targets:maxima[k]=max(maxima[k],(moved^e.parts[k]).volume())
        assert all(v<EPS or k in step.flex for k,v in maxima.items()),(jid,step,maxima)
        rows.append(dict(**asdict(step),samples=n,peak_overlap_mm3={k:round(v,6) for k,v in maxima.items()}))
    probes=[]
    for name,target,shift,blocked in e.probes:
        volume=(e.parts[name].translate(shift)^e.parts[target]).volume()
        assert (volume>EPS)==blocked,(jid,name,target,volume)
        probes.append(dict(part=name,against=target,delta_mm=shift,blocked=blocked,overlap_mm3=round(max(0,volume),6)))
    return dict(motion=rows,retention_probes=probes)

def chest_checks(e):
    p=e.parts
    alt=e.variants["Interchangeable relief"]
    regions={"Front":box(-23,-9,-37,-33.5,7,21),"Right":box(45,49,-10,10,12,18),"Lid":box(-7,7,-4,4,50,54)}
    checks={}
    for name,area in regions.items():
        outside=(alt[name]-p[name])-area
        checks[name]=dict(added_outside_relief_zone_mm3=abs(outside.volume()),removed_material_mm3=abs((p[name]-alt[name]).volume()))
        assert max(checks[name].values())<EPS
    for name,s in alt.items():assert (s^CARD_PROBE).volume()<EPS,name
    # Localize intentional interference. A hinge throat or catch does not
    # excuse an unrelated collision elsewhere on the same physical component.
    hook_windows=box(-4,4,30,39,17,35)+box(-4,4,-39,-30,17,35)
    hinge_and_latch=box(-10,10,32.5,44,35,46)+box(13,21,-40,-27,34,49)
    for z in np.linspace(0,40,81):
        contact=p["Collar"].translate((0,0,z))^(p["Front"]+p["Back"])
        assert (contact-hook_windows).volume()<EPS
    for z in np.linspace(0,20,81):
        contact=alt["Lid"].translate((0,0,z))^p["Collar"]
        assert (contact-hinge_and_latch).volume()<EPS
    released_collar,_=chest_hardware(release_collar=True)
    front_released,_=chest_hardware(release_lid=True)
    release_wall=max((released_collar.translate((0,0,z))^alt[k]).volume() for z in np.linspace(0,40,81) for k in list(p)[:5])
    release_lid=max((turn(alt["Lid"],-a,(1,0,0),PIVOT)^front_released).volume() for a in np.linspace(0,100,201))
    assert max(release_wall,release_lid)<EPS,(release_wall,release_lid)
    # Check actual alternate geometry along every same staged path.
    from dataclasses import replace
    alt_motion=validate("A01 alternate",replace(e,parts=alt))["motion"]
    return dict(protected_interfaces=checks,clear_interior_probe_bounds_mm=CARD_PROBE.bounding_box(),
                axial_contact_localization="81 poses each; collar contact restricted to its two clip sites, lid entry to latch and hinge",
                alternate_motion=alt_motion,released_collar_travel={"rise_mm":40,"samples":81,"max_overlap_mm3":release_wall},
                released_lid_swing={"degrees":100,"samples":201,"max_overlap_mm3":release_lid},
                release_limit="Prescribed beam shapes. Deflection force, strain, real finger access and fatigue require a print.")

def build_files(staging):
    staging.parent.mkdir(parents=True,exist_ok=True)
    pilots=json.loads((ROOT/"tests"/"pilot-results.json").read_text())
    manifest={}
    geometry={}
    reports={}
    for jid,e in build().items():
        g=GUIDE[jid]
        title=fmt_title(jid)
        report=validate(jid,e)
        dataset={"parts":{},"sections":{},"variants":{},"steps":[asdict(s) for s in e.steps]}
        for var,parts in [("MASTER",e.parts),*e.variants.items()]:
            target=dataset["parts"] if var=="MASTER" else dataset["variants"].setdefault(var,{})
            checks={}
            for name,s in parts.items():
                try:target[name],checks[name]=solid_mesh(s)
                except Exception as exc:raise ValueError((jid,var,name)) from exc
                if var=="MASTER":
                    cut=crop_section(s,e.section_axis,e.section_at)
                    if cut.volume()>EPS:dataset["sections"][name]=solid_mesh(cut)[0]
            overlaps={a+" / "+b:round(max(0,(m^n).volume()),6) for (a,m),(b,n) in combinations(parts.items(),2)}
            assert not any(v>EPS for v in overlaps.values()),(jid,var,overlaps)
            report.setdefault("variants",{})[var]=dict(meshes=checks,max_seated_overlap_mm3=max(overlaps.values(),default=0))
        if jid in pilots:
            dataset["coupons"]=pilot_meshes(jid,pilots[jid])
        if jid=="A01":
            report["chest"]=chest_checks(e)
            for title2,mode in [("Collar clips held open","collar"),("Lid latch held open","lid")]:
                c,_=chest_hardware(mode=="collar",mode=="lid")
                dataset["variants"][title2]={n:solid_mesh(c if n=="Collar" else s)[0] for n,s in e.parts.items() if n!="Lid" or mode=="lid"}
        manifest[jid]=dict(**asdict(g),family=("Integrated assembly" if jid=="A01" else "Sliding and captive" if jid<="J07" else "Snaps and motion" if jid<="J14" else "Panel assemblies"),
                collection=title,master_collection=jid+" MASTER",objects=[jid+" MASTER "+k for k in e.parts],
                variants=list(dataset["variants"]),construction="scripts/examples.py and scripts/geometry.py",
                fit_source=[FIT_SOURCE,FIT_GUIDE],fit_status="nominal_geometry_only",physical_status="physical_test_pending",
                digital_status="digital_geometry_checked",slice_evidence=pilots.get(jid,{}).get("filename"),
                digital_evidence="tests/digital-results.json",assembly_steps=dataset["steps"],
                bounds_mm={k:v["bounds_mm"] for k,v in report["variants"]["MASTER"]["meshes"].items()})
        manifest[jid]["interface"]=describe(jid,e)
        report["section_sample"]=manifest[jid]["interface"]["section_sample"]
        reports[jid]=report
        geometry[jid]=dataset
    save(staging,geometry)
    save(ROOT/"joint-manifest.json",manifest)
    save(ROOT/"tests"/"digital-results.json",{"intersection_reporting_mm3":EPS,"examples":reports})
    lines=["# Joint selection catalog","","Start with the movement that must survive handling. Identify the available insertion path, the load direction, and whether the owner needs to take the parts apart. Each ID opens a detail scene in [the Blender project](blender/joint-reference.blend).","","| Design objective | Starting point | Deciding constraint |","| --- | --- | --- |"]
    for a,b,c in [
        ("Align panel edges","J04, J18","Choose additional retention if the seam can peel or lift."),
        ("Join an end-accessible structural seam","J01, J03, J05","All three permit reverse sliding. Compare groove roof and neck."),
        ("Remove seated play or positively lock a slide","J02, J07","A wedge seats progressively. A latched rail arrests reverse travel."),
        ("Fit a removable badge","J06, J09","The opening admits a head. Decide how to prevent accidental travel back to it."),
        ("Close a rectangular or cylindrical enclosure","J08, J12, J11","Compare local beams and whole-skirt deformation."),
        ("Fit a quick-turn round component","J10","Allow both plunge and rotation; address reverse rotation."),
        ("Hinge and latch a lid","J13, J14","Check pivot capture, hand access, and the opening sweep."),
        ("Locate right-angle panels","J15, J16","Both need a separate strategy when the corner must positively lock."),
        ("Split a wide flat print","J17, J18, J19","Check face access, peel, and whether a separate key is acceptable."),
        ("Capture a base and keep walls locked with the lid open","J20, J21, A01","Prove the final wall can enter and the collar releases independently.")]:
        ids=", ".join("["+j+"](#"+j.lower()+")" for j in b.split(", "))
        lines.append(f"| {a} | {ids} | {c} |")
    lines+=["","A locating feature sets position. A friction seat depends on contact force. A positive lock blocks a specified motion by geometry. State which direction remains free.","","## Inspection entries",""]
    for jid,g in GUIDE.items():
        lines+=['<a id="'+jid.lower()+'"></a>',f"### {jid} · {g.name}","",g.use+" "+g.access,"",g.retention+" "+g.limitation,"",g.print_note,"",f"Append `{jid} MASTER` for local-coordinate solids. Search aliases include {g.aliases}.",""]
    lines+=["See the [manifest](joint-manifest.json) for exact object names, variant names and assembly poses. See the [test plan](tests/joint-test-plan.md) for fit sources, pilot prints and the limits of each check."]
    (ROOT/"joint-catalog.md").write_text("\n".join(lines)+"\n",encoding="utf-8")

if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("staging_json",type=Path)
    build_files(cli.parse_args().staging_json)

