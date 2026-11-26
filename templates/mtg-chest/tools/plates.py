"""Build native Orca objects, material volumes, local modifiers and plates from this scene."""
from pathlib import Path
import hashlib
import json
import math
import zipfile
import xml.etree.ElementTree as ET
import numpy as np
from geometry import ROOT


def metadata(parent, key, value):
    ET.SubElement(parent,"metadata",key=key,value=str(value))


def settings(node):
    return {m.get("key"):m.get("value") for m in node.findall("metadata")}


def rot(angles):
    out=np.eye(3)
    for i,deg in enumerate(angles):
        a=math.radians(deg)
        c,s=round(math.cos(a),12),round(math.sin(a),12)
        mat=np.eye(3)
        u,v=(i+1)%3,(i+2)%3
        mat[u,u]=mat[v,v]=c
        mat[v,u],mat[u,v]=s,-s
        out=mat@out
    return out


def category(profile):
    if profile=="Lid": return "Roof"
    if profile in ("Front","Back","Left","Right"): return "Walls"
    if profile=="CAM05 base": return "Cam base"
    if "CAM" in profile: return "Dock and lock"
    if "tub" in profile: return "Latched tubs"
    if "topper" in profile: return "Snug arch toppers"
    return "Upright V23 holders"


def arrange(parts):
    plates=[]
    for cat in ("Roof","Walls","Cam base","Dock and lock","Latched tubs","Snug arch toppers","Upright V23 holders"):
        group=[p for p in parts if p["category"]==cat]
        # Place the largest footprints first. Reserve brim space and the bed exclusion polygon.
        group.sort(key=lambda p:-np.prod(p["extent"][:2]))
        bins=[]
        for p in group:
            w,h,z=p["extent"]
            pad=8 if cat=="Walls" or cat=="Upright V23 holders" else 4
            w,h=w+2*pad,h+2*pad
            if z>250 or w>254 or h>254:
                raise ValueError(f"{p['name']} exceeds the P1S build volume including print clearance")
            for i in range(len(bins)+1):
                if i==len(bins):
                    bins.append(dict(name=cat,items=[],rects=[(-1,-1,19,29)]))
                plate=bins[i]
                rects=plate["rects"][:]
                if cat=="Walls":
                    rects.append((192,194,255,255))
                xs=sorted({1,*[r[2]+1 for r in rects]})
                ys=sorted({1,*[r[3]+1 for r in rects]})
                pos=next(((x,y) for y in ys for x in xs if x+w<=255 and y+h<=255 and
                    all(x+w<=a or b>=y+h or x>=c or y>=d for a,b,c,d in rects)),None)
                if pos:
                    x,y=pos
                    plate["items"].append((p,x+pad,y+pad))
                    plate["rects"].append((x,y,x+w,y+h))
                    break
                if not plate["items"]:
                    raise ValueError(f"No safe P1S placement for {p['name']} including exclusions and prime tower")
        plates.extend(bins)
    if len(plates)>36:
        raise ValueError("Layout exceeds Orca's 36 plates per project")
    return plates


def write_mesh(out,v,f):
    out.write(b'<mesh><vertices>')
    for j in range(0,len(v),4096):
        out.write(''.join('<vertex x="%.8f" y="%.8f" z="%.8f"/>'%tuple(p) for p in v[j:j+4096]).encode())
    out.write(b'</vertices><triangles>')
    for j in range(0,len(f),4096):
        out.write(''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(p) for p in f[j:j+4096]).encode())
    out.write(b'</triangles></mesh>')


def make_project(work,spec,output):
    with zipfile.ZipFile(ROOT/"assets/plate-layout.zip") as ref, zipfile.ZipFile(output,'x',zipfile.ZIP_DEFLATED,compresslevel=1) as z:
        for key in ('[Content_Types].xml','_rels/.rels'):
            z.writestr(key,ref.read(key))
        config=ET.Element("config")
        presets={settings(o)['name']:o for o in ET.fromstring(ref.read('Metadata/model_settings.config')).findall('object')}
        process=json.loads(ref.read('Metadata/project_settings.config'))
        groups=[]
        next_id=1
        for main in [m for m in spec['meshes'] if m['role']=='part']:
            name=main['name']
            members=[main]+[m for m in spec['meshes'] if m['parent']==name and m['role']!='part']
            profile=main['profile']
            rotation=list(main['rotation'])
            if profile in ('Right','Left'): rotation[2]+=90
            matrix=rot(rotation)
            shapes=[]
            for m in members:
                with np.load(work/m['file']) as d:
                    v=d['v']@matrix.T
                    f=d['f'].copy()
                shapes.append((next_id,m,v,f))
                next_id+=1
            points=np.vstack([v for _,m,v,_ in shapes if m['role']!='modifier'])
            mn,mx=points.min(0),points.max(0)
            for _,_,v,_ in shapes:
                v-=mn
            group=dict(id=next_id,name=name,shapes=shapes,extent=mx-mn,category=category(profile))
            groups.append(group)
            obj=ET.SubElement(config,'object',id=str(next_id))
            next_id+=1
            opts=settings(presets[profile])
            opts['name']=name
            for k,val in opts.items():
                metadata(obj,k,val)
            for pid,m,v,f in shapes:
                sub=ET.SubElement(obj,'part',id=str(pid),subtype='modifier_part' if m['role']=='modifier' else 'normal_part')
                metadata(sub,'name',m['name'])
                metadata(sub,'extruder',2 if m['role']=='film' else 1)
                if m['role']=='film': metadata(sub,'sparse_infill_density','100%')
                if m['role']=='modifier': metadata(sub,'wall_loops',4)
        plates=arrange(groups)
        ncols=math.ceil(math.sqrt(len(plates)))
        build=ET.Element('build')
        for idx,plate in enumerate(plates):
            pn=ET.SubElement(config,'plate')
            metadata(pn,'plater_id',idx+1)
            metadata(pn,'plater_name',plate['name'])
            for g,x,y in plate['items']:
                x+=(idx%ncols)*307.2
                y-=(idx//ncols)*307.2
                inst=ET.SubElement(pn,'model_instance')
                for k,val in [('object_id',g['id']),('instance_id',0),('identify_id',g['id'])]:
                    metadata(inst,k,val)
                ET.SubElement(build,'item',objectid=str(g['id']),transform=f'1 0 0 0 1 0 0 0 1 {x:.6f} {y:.6f} 0',printable='1')
        with z.open('3D/3dmodel.model','w',force_zip64=True) as out:
            out.write(b'<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" xmlns:BambuStudio="http://schemas.bambulab.com/package/2021"><metadata name="BambuStudio:3mfVersion">1</metadata><resources>')
            for g in groups:
                parts=ET.Element('components')
                for pid,m,v,f in g['shapes']:
                    out.write(f'<object id="{pid}" type="model">'.encode())
                    write_mesh(out,v,f)
                    out.write(b'</object>')
                    ET.SubElement(parts,'component',objectid=str(pid))
                out.write(f'<object id="{g["id"]}" type="model">'.encode()+ET.tostring(parts)+b'</object>')
            out.write(b'</resources>'+ET.tostring(build)+b'</model>')
        process['wipe_tower_x']=['202']*len(plates)
        process['wipe_tower_y']=['200']*len(plates)
        z.writestr('Metadata/project_settings.config',json.dumps(process))
        z.writestr('Metadata/model_settings.config',ET.tostring(config))
    return [dict(name=p['name'],parts=[g['name'] for g,_,_ in p['items']]) for p in plates]


def verify(path,plan,spec):
    report=[]
    with zipfile.ZipFile(path) as z:
        bad=z.testzip()
        if bad: raise ValueError('Corrupt 3MF member '+bad)
        model=ET.fromstring(z.read('Metadata/model_settings.config'))
        named={settings(o)['name'] for o in model.findall('object')}
        expected={n for p in plan for n in p['parts']}
        check_names={m['name'] for m in spec['meshes'] if m['role']=='modifier'}
        seen=set()
        for obj in model.findall('object'):
            parent=settings(obj)['name']
            require=[m for m in spec['meshes'] if m['parent']==parent]
            found={settings(p).get('name'):p for p in obj.findall('part')}
            for m in require:
                part=found.get(m['name'])
                if part is None:
                    raise ValueError(f"Missing editable volume {parent} / {m['name']}")
                opts=settings(part)
                if m['role']=='modifier':
                    if part.get('subtype')!='modifier_part' or opts.get('wall_loops')!='4':
                        raise ValueError(f"Four-loop modifier lost: {m['name']}")
                    seen.add(m['name'])
                if m['role']=='film' and opts.get('extruder')!='2':
                    raise ValueError(f"PLA interface assignment lost: {m['name']}")
        if seen!=check_names:
            raise ValueError("Local reinforcement membership changed in Orca")
        repairs=('edges_fixed','degenerate_facets','facets_removed','facets_added','facets_reversed','backwards_edges')
        for stat in model.iter('mesh_stat'):
            if any(int(stat.get(key,'0')) for key in repairs):
                raise ValueError(f'Orca changed mesh topology: {stat.attrib}')
        if expected!=named: raise ValueError(f'Editable object readback differs: {named^expected}')
        plates=ET.fromstring(z.read('Metadata/slice_info.config')).findall('plate')
        if len(plates)!=len(plan): raise ValueError('Wrong plate count after slicing')
        for i,(p,expect) in enumerate(zip(plates,plan),1):
            d=settings(p)
            obs=p.findall('object')
            if d['index']!=str(i) or d['outside']!='false' or {o.get('name') for o in obs}!=set(expect['parts']) or any(o.get('skipped')!='false' for o in obs):
                raise ValueError(f'Incomplete slice on plate {i}: {d}, {len(obs)} objects')
            key=f'Metadata/plate_{i}.gcode'
            with z.open(key) as s:
                digest=hashlib.file_digest(s,'md5').hexdigest()
            if digest!=z.read(key+'.md5').decode().strip().lower():
                raise ValueError(f'G-code checksum mismatch on plate {i}')
            filaments=[dict(slot=f.get("id"),material=f.get("type"),grams=float(f.get("used_g"))) for f in p.findall("filament")]
            if expect["name"]=="Walls" and any(n in ("Right","Left") for n in expect['parts']):
                if not any(f["material"]=="PLA" and f["grams"]>0 for f in filaments):
                    raise ValueError("Orca omitted the modeled rail-toe interface")
            report.append(dict(**expect,seconds=int(d['prediction']),grams=float(d['weight']),gcode_md5=digest,
                               filaments=filaments,warnings=[w.get('msg') for w in p.findall('warning')]))
    return report

