"""Slice the control and both proposals with the r003 template, and verify the exported meshes."""
import json,hashlib,re,subprocess
from zipfile import ZipFile,ZIP_DEFLATED
from xml.etree import ElementTree as ET
from build_study import OUT,WORK,R3,CODES,PARTS,np
CENTER=np.array([0.,4.76837,0.])
PLACEMENTS=[(70,120,-14),(174,120,0)]
NAMES={"control":"01-approved-open-groove","round":"02-four-open-beads","hybrid":"03-open-hinge-and-front-lock"}
def sha(data):return hashlib.sha256(data).hexdigest()
def meshdata(code,i):return np.load(WORK/(code+"-"+str(i)+".npz"))
def write_input(code,folder):
    with ZipFile(R3/"pair/input.3mf") as z:pkg={k:z.read(k) for k in z.namelist()}
    xml=ET.fromstring(pkg["3D/3dmodel.model"]);ns=xml.tag.split("}")[0][1:]
    ET.register_namespace("",ns);ET.register_namespace("BambuStudio","http://schemas.bambulab.com/package/2021")
    tag=lambda s:"{"+ns+"}"+s
    if code!="control":
        for i,obj in enumerate(xml.findall("./{*}resources/{*}object")):
            data=meshdata(code,i);mesh=obj.find(tag("mesh"));vv=mesh.find(tag("vertices"));ff=mesh.find(tag("triangles"))
            vv.clear();ff.clear()
            center=CENTER.copy();center[2]=PLACEMENTS[i][2]
            for v in (data["v"].astype(float)-center)*2:
                ET.SubElement(vv,tag("vertex"),{c:f"{n:.12g}" for c,n in zip("xyz",v)})
            for f in data["f"]:ET.SubElement(ff,tag("triangle"),{f"v{k+1}":str(n) for k,n in enumerate(f)})
        pkg["3D/3dmodel.model"]=ET.tostring(xml,encoding='utf-8',xml_declaration=True)
    cfg=ET.fromstring(pkg["Metadata/model_settings.config"])
    cfg.find("plate/metadata[@key='plater_name']").set("value",NAMES[code]+" 50%")
    pkg["Metadata/model_settings.config"]=ET.tostring(cfg)
    template=folder/"input.3mf"
    with ZipFile(template,"w",ZIP_DEFLATED) as z:
        for k,b in pkg.items():z.writestr(k,b)
    return template

def readback(path,code):
    with ZipFile(path) as z:
        assert z.testzip() is None
        g=z.read("Metadata/plate_1.gcode")
        assert hashlib.md5(g).hexdigest()==z.read("Metadata/plate_1.gcode.md5").decode().strip().lower()
        cfg=z.read("Metadata/project_settings.config");settings=json.loads(cfg)
        plate=ET.fromstring(z.read("Metadata/slice_info.config")).find("plate")
        objects=plate.findall("object");assert len(objects)==2 and all(o.get("skipped")=="false" for o in objects)
        meta={m.get("key"):m.get("value") for m in plate.findall("metadata")}
        config=ET.fromstring(z.read("Metadata/model_settings.config"))
        stats=config.findall(".//mesh_stat")
        assert len(stats)==2 and all(int(v)==0 for m in stats for v in m.attrib.values())
        model=ET.fromstring(z.read("3D/3dmodel.model"))
        for i,item in enumerate(model.findall('{*}build/{*}item')):
            part=model.find(".//{*}object[@id='%s']/{*}components/{*}component"%item.get('objectid'))
            tf=np.fromstring(part.get("transform"),sep=' ');pl=np.fromstring(item.get("transform"),sep=' ')
            pth=next(v[1:] for k,v in part.attrib.items() if k.endswith('}path'))
            mesh=ET.fromstring(z.read(pth)).find(".//{*}object[@id='%s']/{*}mesh"%part.get('objectid'))
            v=np.array([[float(e.get(k)) for k in "xyz"] for e in mesh.findall("{*}vertices/{*}vertex")])
            f=np.array([[int(e.get(k)) for k in ("v1","v2","v3")] for e in mesh.findall("{*}triangles/{*}triangle")],dtype='I')
            v=(v@tf[:9].reshape(3,3)+tf[9:])@pl[:9].reshape(3,3)+pl[9:]
            assert np.allclose(pl[:9],np.eye(3).ravel()*.5) and abs(v[:,2].min())<.0001
            x,y,b=PLACEMENTS[i];v+=np.array([-x,4.76837-y,b])
            if code=="control":
                from build_study import R2
                orig=np.load((R2 if i==0 else R3)/(PARTS[i]+".npz"))
            else:orig=meshdata(code,i)
            assert np.allclose(v,orig['v'],atol=.00003,rtol=0) and np.array_equal(f,orig['f']),PARTS[i]
        seconds=int(meta['prediction']);grams=float(meta['weight'])
        hints=[s.decode() for s in g.splitlines() if b'printing time' in s[:85] or b'filament used [g]' in s[:85]]
        assert settings["wall_loops"]=="4" and settings["enable_support"]=="0"
        return dict(seconds=seconds,grams=grams,printer=settings["printer_model"],material=settings["filament_settings_id"],
            nozzle=settings["nozzle_diameter"],layer=settings["layer_height"],part_count=2,mesh_repairs=0,
            config_sha256=sha(cfg),sha256=sha(path.read_bytes()),gcode_estimates=hints)
def run():
    reports={}
    for code in CODES:
        folder=WORK/code;folder.mkdir(parents=True,exist_ok=True)
        src=write_input(code,folder);name=NAMES[code]+".3mf"
        with (folder/"slice.log").open("wb") as log:
            proc=subprocess.run([r"C:/Program Files/OrcaSlicer/orca-slicer.exe","--debug","2","--arrange","0","--slice","0","--export-3mf",name,"--outputdir",str(folder),str(src)],cwd=folder,stdout=log,stderr=subprocess.STDOUT,creationflags=subprocess.CREATE_NO_WINDOW,timeout=240)
        if proc.returncode:raise RuntimeError((folder/"slice.log").read_text(errors="replace")[-1600:])
        file=folder/name;reports[code]=readback(file,code);file.replace(OUT/name)
        print(code,reports[code],flush=True)
    with ZipFile(R3/"pair/input.3mf") as z:profile_sha=sha(z.read("Metadata/project_settings.config"))
    assert len({r["config_sha256"] for r in reports.values()})==1
    (OUT/"slice-results.json").write_text(json.dumps(dict(profile_input_sha256=profile_sha,plates=reports),indent=2)+"\n",encoding="utf8")
if __name__=="__main__":run()

