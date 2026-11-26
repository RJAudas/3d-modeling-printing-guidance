"""Inspect representative paths on the inherited diagnostic plate without editing the profile."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from zipfile import ZipFile
import numpy as np
from phase2_common import G01, ROOT
from pilot_coupons import input_plate, inspect
from build import save
import phase2_slides,phase2_springs,phase2_indexing,phase2_reinforcement,phase2_hardware,phase2_mounts,phase2_grips,phase2_manufacturing

def witnesses():
    m=phase2_manufacturing.examples()
    return {
        "G05-003":{"Track_on_end":phase2_slides.captive("T").parts["Track"].rotate((0,90,0))},
        "G06-001":{"Leaf_on_side":phase2_springs.cantilever(0).rotate((90,0,0))},
        "G07-002":{"Toothed_wheel":phase2_indexing.rotary().parts["Ratchet wheel"]},
        "G14-002":{"Gusset":phase2_reinforcement.examples()[1].parts["Featured sample"]},
        "G15-006":{"Outer_ring_seat":phase2_hardware.bearing().parts["Bearing block"]},
        "G16-005":{"Hook_on_side":phase2_mounts.pegboard().parts["Hook"].rotate((90,0,0))},
        "G17-002":{"Texture":phase2_grips.wheel()},
        "G18-001":{"Peaked":m[0].parts["Sample"],"Round":m[0].variants["Round horizontal control"]["Sample"]},
        "G18-002":{"Sloped":m[1].parts["Sloped underside"],"Ledge":m[1].variants["Horizontal underside"]["Comparison"]},
        "G18-003":{"Bridge":m[2].parts["Bridge sample"]},
        "G18-004":{"Membrane":m[3].parts["Print with membrane"],"Open":m[3].variants["After removal"]["Comparison"]},
        "G18-005":{"Upright_flat":m[4].variants["Independent print poses"]["Upright with lap"],"Shelf_flat":m[4].variants["Independent print poses"]["Shelf with lap"]},
        "G18-006":{"Relieved":m[5].parts["Relieved edges"],"Square":m[5].variants["Square edge"]["Comparison"]},
    }

def inspect_local(gcode,solids,key,settings):
    from collections import Counter
    offset=np.array([float(n) for n in settings["extruder_offset"][0].split("x")])
    shifts={}
    for i,(name,s) in enumerate(solids.items()):
        bounds=np.array(s.bounding_box());shifts[name]=np.array([70+105*i,120])-(bounds[:2]+bounds[3:5])/2-offset
    positions={};counts={name:Counter() for name in solids};last=np.zeros(2);extrude=re.compile(r"([XYE])([-+.\d]+)")
    active=role="";layer=0.
    for line in gcode.splitlines():
        if line.startswith("; Z_HEIGHT:"):layer=float(line.partition(":")[2])
        elif line.startswith("; FEATURE:"):role=line.partition(":")[2].strip()
        elif line.startswith("; printing object "):active=line.split()[3]
        elif line.startswith("; stop printing object"):active=""
        elif line.startswith("; start printing object, unique label id:"):
            active=list(solids)[int(line.rsplit(":",1)[1])-1]
        elif line.startswith(("G0 ","G1 ")):
            p=dict(extrude.findall(line));pt=np.array([float(p.get(axis,last[j])) for j,axis in enumerate("XY")])
            if active in shifts and float(p.get("E",0))>0 and not np.array_equal(pt,last):
                counts[active][role]+=1
                # Witness actual deposition through the center of the membrane/slot.
                if key in ("G18-004","G18-003"):
                    origin=shifts[active];a,b=last-origin,pt-origin;v=b-a
                    u=np.clip(-np.dot(a,v)/np.dot(v,v),0,1)
                    if np.linalg.norm(a+u*v)<1.35:positions.setdefault(active,set()).add(round(layer,2))
                if key=="G06-001" and abs(layer-3)<.015 and role in ("Inner wall","Outer wall"):
                    a,b=last-shifts[active],pt-shifts[active]
                    if min(a[0],b[0])<=9<max(a[0],b[0]):
                        u=(9-a[0])/(b[0]-a[0]);positions.setdefault(active,set()).add(round(a[1]+u*(b[1]-a[1]),2))
            last=pt
    result={"object_extrusion_segments":{k:dict(v) for k,v in counts.items()}}
    if key=="G18-004":
        assert 5.2 in positions["Membrane"] and not positions.get("Open")
        result["membrane_center_deposition_z_mm"]=sorted(positions["Membrane"])
        result["cleared_control_center_layers"]=len(positions.get("Open",[]))
    if key=="G18-003":
        assert min(positions["Bridge"])>7
        result["first_slot_center_deposition_z_mm"]=min(positions["Bridge"])
    if key=="G06-001":
        result["leaf_section_extrusion_tracks_at_x9_z3"]=len(positions["Leaf_on_side"])
        assert result["leaf_section_extrusion_tracks_at_x9_z3"]>=2
    return result

def run(orca):
    profile=G01/"exports/J12-matched-pilot.3mf"
    with ZipFile(profile) as z:cfg=z.read("Metadata/project_settings.config")
    samples={}
    with tempfile.TemporaryDirectory() as tmp:
        folder=Path(tmp)
        for key,solids in witnesses().items():
            src=folder/(key+"-input.3mf");out=folder/(key+".3mf");input_plate(src,profile,solids)
            with ZipFile(src) as z:assert z.read("Metadata/project_settings.config")==cfg
            proc=subprocess.run([orca,"--debug","2","--arrange","0","--slice","0","--export-3mf",out.name,"--outputdir",tmp,str(src)],
                capture_output=True,cwd=tmp,creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
            if proc.returncode:raise RuntimeError((proc.stdout+proc.stderr)[-1500:])
            info=inspect(out);assert set(info["wall_paths"])==set(solids)
            with ZipFile(out) as z:
                code=z.read("Metadata/plate_1.gcode").decode(errors="replace");settings=json.loads(z.read("Metadata/project_settings.config"))
            info.update(inspect_local(code,solids,key,settings));samples[key]=info;print("Sliced",key,flush=True)
    save(ROOT/"validation/phase2-slices.json",dict(profile="../joint-reference/exports/J12-matched-pilot.3mf",
          template_settings_sha256=hashlib.sha256(cfg).hexdigest(),purpose="Diagnostic nominal solids. Physical print pending.",samples=samples))

if __name__=="__main__":run(sys.argv[1])

