"""Prepare self-contained Blender payloads and machine-readable engineering checks."""
import argparse
import hashlib
import json
from dataclasses import asdict
from common import *
from pilots import bolt,basic_button,through,counterbore
from hinges import basic

def save(path,value):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(value,indent=2,ensure_ascii=False,allow_nan=False)+"\n",encoding="utf-8")

def run_checks(e):
    result={"travel":[],"retention":[],"variants":{}}
    for name,p in [("Master",e.parts),*e.variants.items()]:
        clashes={}
        for (a,s),(b,m) in combinations(p.items(),2):
            v=(s^m).volume()
            if v>EPS:clashes[a+" / "+b]=round(v,5)
        result["variants"][name]=clashes
    for phase in e.travels:
        peaks={}
        locations={}
        allowed={tuple(sorted(v)) for v in phase.compliant}
        for t in np.linspace(0,1,phase.samples):
            parts=phase.pose(float(t))
            for (a,s),(b,m) in combinations(parts.items(),2):
                v=(s^m).volume()
                k=tuple(sorted((a,b)))
                if v>max(EPS,peaks.get(k,0)):
                    peaks[k]=v
                    locations[k]=round(float(t),4)
        result["travel"].append(dict(stage=phase.name,type=phase.kind,samples=phase.samples,
            contacts=[dict(pair=list(k),peak_mm3=round(v,5),at_fraction=locations[k],intentional_elastic=k in allowed) for k,v in peaks.items()]))
    for name,s,r in e.probes:
        v=max(0,(s^r).volume())
        result["retention"].append(dict(test=name,intersection_mm3=round(v,6),blocked=v>EPS))
    return result

def prepare(group,rows,stage):
    from phase2_common import GROUPS,filename
    phase2=group in GROUPS
    meshes={}
    records={}
    catalog={}
    checks={}
    for e in rows:
        print("Build",e.id,e.title,flush=True)
        mid={}
        def shapes(p):
            out={}
            for n,s in p.items():
                try:d,qa=solid_mesh(s)
                except Exception as exc:raise RuntimeError((e.id,n,s.bounding_box(),[q.volume() for q in s.decompose()])) from exc
                key=qa["mesh_sha256"]
                if key not in meshes:meshes[key]=d
                out[n]=key
                mid[key]=qa
            return out
        master=shapes(e.parts)
        section={n:crop_section(s,*e.section) for n,s in e.parts.items()}
        islands={}
        for n,s in section.items():
            pieces=[q for q in s.decompose() if q.volume()>EPS]
            for i,q in enumerate(pieces):
                islands[n if len(pieces)==1 else f"{n} cut {i+1}"]=q
        cut=shapes(islands)
        if e.id=="G18-004":
            # Display a thin physical section so the deep counterbore cannot hide the web.
            printed=e.parts["Print with membrane"]
            cleared=e.variants["After removal"]["Comparison"]
            slice_box=box(-10,10,-.045,.045,-1,11)
            walls=sorted((cleared^slice_box).decompose(),key=lambda s:s.bounding_box()[0])
            cut=shapes({**{f"Cut wall {i+1}":s for i,s in enumerate(walls)},"Removable web":(printed-cleared)^slice_box})
        elif e.id=="G15-006":
            slice_box=box(-16,16,-.05,.05,-1,12)
            cut=shapes({f"{n} cut {i+1}":s for n,part in e.parts.items()
                        for i,s in enumerate((part^slice_box).decompose())})
        states=[]
        for phase in e.travels:
            for t in phase.views:
                states.append(dict(label=phase.name,progress=t,kind=phase.kind,parts=shapes(phase.pose(t))))
        results=run_checks(e)
        results["master_meshes"]={n:mid[k] for n,k in master.items()}
        checks[e.id]=results
        status="geometry_checked"
        errors=[x for s in results["travel"] for x in s["contacts"] if not x["intentional_elastic"]]
        if any(results["variants"].values()) or errors or any(not x["blocked"] for x in results["retention"]):status="review_required"
        samples=results["travel"]
        sources={"G02":"hinges","G03":"closures","G04":"actuators","G13":"cutouts","A":"demos"}
        source=("phase2_"+GROUPS[group][1]) if phase2 else ("pushpush" if e.id in ("G03-010","G04-008") else "pilots" if e.id in ("G03-001","G04-001","G13-001","G13-003") else sources[group])
        record=dict(id=e.id,name=e.title,gallery=group,intent=e.use,installation=e.installation,release=e.release,retention=e.retention,
            print_considerations=e.printing,asset=(filename(group) if phase2 else FILES[group])+".blend",collection=e.id+" MASTER",source="scripts/"+source+".py",dependencies=list(e.dependencies),
            canonical_ref=e.canonical or None,implementation="alias" if e.canonical else "composite" if e.dependencies else "native_asset",
            export_parts=[n for n in master if n not in e.hardware],nonprintable_proxies=list(e.hardware),
            dimensions=e.dimensions,fit_status=e.fit,fit_policy_ref=FIT,limitations=e.unresolved,
            variants=list(e.variants),stages=[s["stage"] for s in samples],section_plane_mm={"axis":"XYZ"[e.section[0]],"coordinate":e.section[1]},
            validation=dict(geometry="float32_solid_checked",assembly="sampled" if any(s["type"]=="assembly" for s in samples) else "see installation notes",
                operation=status if samples else "static feature",retention="blocked_direction_probed" if results["retention"] else "described",
                printability="orientation_review",physical="pending"),evidence="validation/"+group+"-digital.json")
        if phase2:
            record.update(aliases=e.terms,study_asset=record["asset"],study_scene=e.id+" · "+e.title,
                          local_collection=record["collection"],implementation="native_asset")
            if group=="G06":
                record["validation"]["operation"]="schematic_deflection"
                record["limitations"]="Select material and layer orientation at target size. Return force, fatigue and allowable displacement require a physical trial."
            elif record["fit_status"]!="not_applicable" and not record["limitations"]:
                record["limitations"]="Nominal contact datums only. Bind the required fit to the target material, orientation and mating component before printing."
            if group in ("G14","G17","G18") and not e.probes and not e.travels:
                record["validation"].update(assembly="not_applicable",operation="static geometry",retention="not_applicable")
            if e.canonical:
                srcgroup=e.canonical[:3]
                canonical=json.loads((ROOT/"galleries"/srcgroup/"manifest.json").read_text(encoding="utf8"))[e.canonical]
                record.update(asset=canonical["asset"],collection=canonical["collection"],implementation="alias",
                              local_collection=e.id+" SOURCE VIEW",canonical_evidence=canonical["evidence"])
            if errors or any(results["variants"].values()) or any(not x["blocked"] for x in results["retention"]):
                raise ValueError((e.id,results["variants"],errors,results["retention"]))
        catalog[e.id]=record
        records[e.id]=dict(info=record,master=master,section=cut,tools=shapes(e.tools),states=states,
                           variants={n:shapes(v) for n,v in e.variants.items()})
    save(stage/(group+".json"),dict(group=group,title=GROUPS[group][0] if phase2 else TITLES[group],records=records,meshes=meshes))
    if phase2:
        save(stage/(group+"-digital.json"),checks)
        save(stage/(group+"-manifest.json"),catalog)
    else:
        save(ROOT/"validation"/(group+"-digital.json"),checks)
        save(ROOT/"galleries"/group/"manifest.json",catalog)

def run(pilot,only=None):
    from phase2_common import GROUPS
    if only in GROUPS:
        from importlib import import_module
        rows=import_module("phase2_"+GROUPS[only][1]).examples()
        # The native T-track precedes its cross-gallery mounting alias.
        if pilot:rows=[rows[0]]
        prepare(only,rows,ROOT/".work"/("pilot" if pilot else "full"))
        return
    groups={"G02":[basic(1)],"G03":[bolt()],"G04":[basic_button()],"G13":[through(),counterbore()]}
    if not pilot:
        import importlib
        modules={"G02":"hinges","G03":"closures","G04":"actuators","G13":"cutouts","A":"demos"}
        groups={k:importlib.import_module(module).all_patterns() for k,module in modules.items() if not only or k==only}
    for g,p in groups.items():
        if not only or g==only:prepare(g,p,ROOT/".work"/("pilot" if pilot else "full"))
    if only is None:
        for g in GROUPS:run(pilot,g)

if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--pilot",action="store_true")
    from phase2_common import GROUPS
    ap.add_argument("--group",choices=(*FILES,*GROUPS))
    args=ap.parse_args()
    run(args.pilot,args.group)

