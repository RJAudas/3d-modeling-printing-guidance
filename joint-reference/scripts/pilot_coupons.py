"""Create exact-revision pilot crops and inspect their sliced Orca projects.
Run with Python 3.12, NumPy and manifold3d. Source NPZs are read-only.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import struct
import subprocess
import tempfile
from xml.etree import ElementTree as ET
from zipfile import ZipFile, ZIP_DEFLATED
import numpy as np
from geometry import box, M, mf

ROOT=Path(__file__).resolve().parents[1]
def read_source(path):
    with np.load(path) as data:
        return M(mf.Mesh(data["v"],data["f"].astype("I")))

def metadata(node,key,value):
    ET.SubElement(node,"metadata",key=key,value=str(value))

def input_plate(path,profile,parts):
    with ZipFile(profile) as src:
        cfg=src.read("Metadata/project_settings.config")
        types=src.read("[Content_Types].xml")
        rel=src.read("_rels/.rels")
    model=ET.Element("model",unit="millimeter",xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02")
    resources=ET.SubElement(model,"resources")
    build=ET.SubElement(model,"build")
    config=ET.Element("config")
    plate=ET.Element("plate")
    metadata(plate,"plater_id",1)
    metadata(plate,"plater_name",path.stem)
    for i,(name,m) in enumerate(parts.items(),1):
        data=m.to_mesh()
        obj=ET.SubElement(resources,"object",id=str(i),type="model",name=name)
        mesh=ET.SubElement(obj,"mesh")
        verts=ET.SubElement(mesh,"vertices")
        bounds=m.bounding_box()
        for x,y,z in data.vert_properties[:,:3]:
            ET.SubElement(verts,"vertex",x=str(float(x)),y=str(float(y)),z=str(float(z)))
        tris=ET.SubElement(mesh,"triangles")
        for a,b,c in data.tri_verts:
            ET.SubElement(tris,"triangle",v1=str(a),v2=str(b),v3=str(c))
        shift=(70+(i-1)*105-(bounds[0]+bounds[3])/2,120-(bounds[1]+bounds[4])/2,-bounds[2])
        ET.SubElement(build,"item",objectid=str(i),transform="1 0 0 0 1 0 0 0 1 "+" ".join(map(str,shift)))
        ob=ET.SubElement(config,"object",id=str(i))
        metadata(ob,"name",name)
        metadata(ob,"extruder",1)
        sub=ET.SubElement(ob,"part",id=str(i),subtype="normal_part")
        metadata(sub,"name",name)
        metadata(sub,"extruder",1)
        inst=ET.SubElement(plate,"model_instance")
        for key,value in [("object_id",i),("instance_id",0),("identify_id",i)]: metadata(inst,key,value)
    config.append(plate)
    with ZipFile(path,"w",ZIP_DEFLATED) as z:
        for name,content in [("[Content_Types].xml",types),("_rels/.rels",rel),("Metadata/project_settings.config",cfg),
                               ("3D/3dmodel.model",ET.tostring(model)),("Metadata/model_settings.config",ET.tostring(config))]:
            z.writestr(name,content)

def inspect(path):
    with ZipFile(path) as z:
        g=z.read("Metadata/plate_1.gcode").decode(errors="replace")
        cfg=json.loads(z.read("Metadata/project_settings.config"))
        info=ET.fromstring(z.read("Metadata/slice_info.config"))
        stats=ET.fromstring(z.read("Metadata/model_settings.config")).findall(".//mesh_stat")
        assert all(int(v)==0 for s in stats for v in s.attrib.values()),"Slicer repaired the input"
        names={o.get("identify_id"):o.get("name") for o in info.findall(".//plate/object")}
    # Count actual deposited wall segments and layers per labeled object.
    active=None
    feature=""
    height=0
    paths={}
    for line in g.splitlines():
        if line.startswith("; Z_HEIGHT:"): height=float(line.partition(":")[2])
        elif line.startswith("; FEATURE:"): feature=line.partition(":")[2].strip()
        elif line.startswith("; start printing object, unique label id:"):
            active=names.get(line.rsplit(":",1)[1].strip())
        elif line.startswith("; printing object "): active=line.split()[3]
        elif line.startswith("; stop printing object"): active=None
        elif active and feature in ("Outer wall","Inner wall") and line.startswith("G1 ") and (" X" in line or " Y" in line):
            length=re.search(r" E([0-9.]+)",line)
            if length and float(length[1])>0:
                ent=paths.setdefault(active,{"layers":set(),"Outer wall":0,"Inner wall":0})
                ent[feature]+=1
                ent["layers"].add(height)
    for ent in paths.values():
        heights=sorted(ent.pop("layers"))
        ent.update(wall_layers=len(heights),first_z_mm=heights[0],last_z_mm=heights[-1])
    assert paths and all(v["Outer wall"] for v in paths.values()),"Missing object extrusion evidence"
    return dict(filename=path.name,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),printer=cfg.get("printer_model"),
                material=cfg.get("filament_settings_id"),layer_mm=cfg["layer_height"],wall_paths=paths,
                zero_reported_repairs=bool(stats),physical="physical_test_pending")

def produce(args):
    out=ROOT/"exports"
    out.mkdir(exist_ok=True)
    qa=args.etsy/"boney-chest"/"qa"
    corner=qa/"five-piece-shell-half-snug-r001"
    rings=qa/"four-side-snap-demo-half-r001"
    corner_profile=next(corner.glob("BONEY*.3mf"))
    ring_profile=next(rings.glob("BONEY*.3mf"))
    crop=box(34,46,-33,-19,0,43)
    corners={n:(read_source(corner/(n+".npz")).scale((.5,.5,.5))^crop) for n in ("Front","Right")}
    pair={n:read_source(rings/(n+".npz")) for n in ("Wall ring","Lid ring")}
    # Preserve the original front hook, its relief, backing and entire keeper.
    single={n:m^box(-12,12,-32,-19,-15,12) for n,m in pair.items()}
    result={}
    with tempfile.TemporaryDirectory() as tmp:
        staging=Path(tmp)
        for jid,parts,profile in [("J01",corners,corner_profile),("J08",single,ring_profile),("J12",pair,ring_profile)]:
            for name,m in parts.items():
                assert m.volume()>0 and len(m.decompose())==1,(jid,name,m.volume(),len(m.decompose()))
            src=staging/(jid+"-input.3mf")
            input_plate(src,profile,parts)
            target=jid+"-matched-pilot.3mf"
            cmd=[str(args.orca),"--debug","2","--arrange","0","--slice","0","--export-3mf",target,
                 "--outputdir",str(staging),str(src)]
            log=staging/(jid+".log")
            with log.open("w") as stream:
                proc=subprocess.run(cmd,stdout=stream,stderr=subprocess.STDOUT,creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
            if proc.returncode or not (staging/target).exists():
                raise RuntimeError(log.read_text(errors="replace")[-3500:]+f" (exit {proc.returncode})")
            report=inspect(staging/target)
            assert len(report["wall_paths"])==2,report
            (out/target).write_bytes((staging/target).read_bytes())
            result[jid]=dict(**report,source_revision=profile.parent.name,
                             components={n:{"bounds_mm":m.bounding_box(),"volume_mm3":m.volume()} for n,m in parts.items()})
            print(jid,report["wall_paths"],flush=True)
    for jid in ("J04","J07"): result[jid]={"status":"fit_unresolved","physical":"physical_test_pending"}
    (ROOT/"tests"/"pilot-results.json").write_text(json.dumps(result,indent=2)+"\n")

if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--etsy",type=Path,required=True)
    cli.add_argument("--orca",type=Path,required=True)
    produce(cli.parse_args())

