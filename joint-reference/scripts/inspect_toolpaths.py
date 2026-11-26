"""Check deposited path crossings on the three matched pilot plates at their actual print scale."""
import json
from pathlib import Path
import re
from zipfile import ZipFile
from xml.etree import ElementTree as ET
from collections import defaultdict
import numpy as np

root=Path(__file__).resolve().parents[1]
receipts=json.loads((root/"tests/pilot-results.json").read_text())
param=re.compile(r"([XYE])([-+]?(?:\d*\.\d+|\d+))")
result={}
for jid in ("J01","J08","J12"):
    r=receipts[jid]
    with ZipFile(root/"exports"/r["filename"]) as archive:
        cfg=json.loads(archive.read("Metadata/project_settings.config"))
        info=ET.fromstring(archive.read("Metadata/slice_info.config"))
        labels={o.get("identify_id"):o.get("name") for o in info.findall(".//plate/object")}
        lines=archive.read("Metadata/plate_1.gcode").decode().splitlines()
    dims=r["components"]
    offset=np.array(list(map(float,cfg["extruder_offset"][0].split("x"))))
    shifts={}
    for i,(part,data) in enumerate(dims.items()):
        b=np.array(data["bounds_mm"])
        shifts[part]=(np.array([70+105*i,120])-(b[:2]+b[3:5])/2-offset,b[2])
    hits=defaultdict(list)
    x=y=h=0.
    active=None
    role=""
    for line in lines:
        if line.startswith("; Z_HEIGHT:"): h=float(line.partition(":")[2])
        elif line.startswith("; FEATURE:"):role=line.partition(":")[2].strip()
        elif line.startswith("; start printing object, unique label id:"):active=labels.get(line.rsplit(":",1)[-1].strip())
        elif line.startswith("; printing object "):
            active=line.partition("; printing object ")[2].partition(" id:")[0]
        elif line.startswith("; stop printing object"):active=None
        elif line.startswith(("G0 ","G1 ")):
            fields={k:float(v) for k,v in param.findall(line)}
            X,Y=fields.get("X",x),fields.get("Y",y)
            if active in shifts and role in ("Inner wall","Outer wall") and fields.get("E",0)>0:
                shift,z0=shifts[active]
                a,b=np.array([x,y])-shift,np.array([X,Y])-shift
                if jid=="J01" and role=="Outer wall" and h in (10.2,26.,40.):
                    cross_y=-27.15
                    if min(a[1],b[1])<=cross_y<max(a[1],b[1]):
                        t=(cross_y-a[1])/(b[1]-a[1])
                        xx=a[0]+t*(b[0]-a[0])
                        if 1.2<xx-39.5<3.5:hits[f"{active} / flank / Z{h:g}"].append(round(float(xx),4))
                elif jid!="J01" and abs(h+z0-5.4)<.001:
                    sites=[("front",0,-24.23163,0,-1)]
                    if jid=="J12":sites+= [("back",0,33.76837,0,1),("left",-39,4.76837,-1,0),("right",39,4.76837,1,0)]
                    for name,cx,cy,nx,ny in sites:
                        axis=0 if ny else 1
                        value=cx if ny else cy
                        if min(a[axis],b[axis])<=value<max(a[axis],b[axis]):
                            point=a+(b-a)*((value-a[axis])/(b[axis]-a[axis]))
                            radial=(point[0]-cx)*nx+(point[1]-cy)*ny
                            low,high=(-1.6,.6) if active=="Wall ring" else (.2,4.1)
                            if low<radial<high:hits[f"{active} / {name} / local Z5.4"].append(round(float(radial),4))
            x,y=X,Y
    expected=6 if jid=="J01" else 2 if jid=="J08" else 8
    assert len(hits)==expected and all(hits.values()),(jid,dict(hits))
    result[jid]=dict(units="mm",quantity="Deposited wall centerline crossings at named model sections",
                     samples={k:sorted(set(v)) for k,v in sorted(hits.items())})
(root/"tests/pilot-toolpaths.json").write_text(json.dumps(result,indent=2)+"\n")
print({k:len(v["samples"]) for k,v in result.items()})

