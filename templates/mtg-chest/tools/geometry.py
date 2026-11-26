from pathlib import Path
import hashlib
import io
import json
import math
import sys
import zipfile
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
if sys.platform=="win32" and sys.version_info[:2]==(3,12):
    sys.path.insert(0,str(ROOT/"vendor"))
import manifold3d as mf
from layout import layout

M=mf.Manifold
SEAM=84.4
STROKE=5.5072825
WALL_BOTTOM=4.35


def box(lo, hi):
    lo,hi=np.array(lo),np.array(hi)
    return M.cube((hi-lo).tolist()).translate(lo.tolist())


def union(parts):
    return M.batch_boolean(list(parts),mf.OpType.Add)


def solid(v,f):
    result=M(mf.Mesh64(np.ascontiguousarray(v,dtype=np.float64),np.array(f,dtype=np.uint64,order='C',copy=True)))
    if result.status()!=mf.Error.NoError or result.volume()<=0:
        raise ValueError(f"Expected a closed, outward-wound solid: {result.status()}")
    return result


def matched():
    parts={}
    with zipfile.ZipFile(ROOT/"assets/reference-meshes.zip") as z:
        for group in json.loads(z.read("collections.json")):
            for s in group["objects"]:
                data=z.read(s["mesh"])
                if hashlib.sha256(data).hexdigest()!=s["sha256"]:
                    raise ValueError(s["name"]+" failed asset verification")
                with np.load(io.BytesIO(data)) as d:
                    obj=solid(d["v"],d["f"])
                parts[int(Path(s["mesh"]).stem)]=obj.transform(s.get("matrix",np.eye(4))[:3])
    return parts


def reference_masks():
    """Read the original shaped four-wall modifiers from the P1S project's native mesh table."""
    import xml.etree.ElementTree as ET
    with zipfile.ZipFile(ROOT/"assets/plate-layout.zip") as archive:
        model=ET.fromstring(archive.read('3D/3dmodel.model'))
        groups=ET.fromstring(archive.read('Metadata/model_settings.config'))
    resources={n.get('id'):n for n in model.findall('.//{*}resources/{*}object')}
    found={}
    for group in groups.findall('object'):
        for part in group.findall('part'):
            if part.get('subtype')!='modifier_part':
                continue
            name=part.find("metadata[@key='name']").get('value')
            mesh=resources[part.get('id')]
            v=[[float(e.get(k)) for k in ('x','y','z')] for e in mesh.findall('.//{*}vertex')]
            f=[[int(e.get(k)) for k in ('v1','v2','v3')] for e in mesh.findall('.//{*}triangle')]
            found[name]=solid(v,f)
    return found


def reinforcement(b,a,l):
    masks=reference_masks()
    def add(parent,name,shape):
        if (b.solids[parent]^shape).volume()<1:
            raise ValueError("Reinforcement misses its part: "+name)
        profile=next(m['profile'] for m in b.meshes if m['name']==parent)
        b.add(name,shape,"Reinforcement",profile,role="modifier",parent=parent)

    # The stored print meshes are XY-centered and grounded after print rotation.
    def uncenter(shape,donor):
        bounds=np.array(donor.bounding_box()).reshape(2,3)
        return shape.translate((*bounds[:,:2].mean(axis=0),bounds[0,2]))

    for k,direction in enumerate(('right','rear','left','front')):
        name='CAM05 base - '+direction+' bolt guide'
        guide=uncenter(masks[name],a[1])
        delta=(l['cx']-77,l['cy']-57)[k%2]
        if delta>0:
            local=guide.rotate((0,0,-90*k))
            lo,hi=np.array(local.bounding_box()).reshape(2,3)
            hi[0]+=delta
            guide=radial(box(lo,hi),k)
        add('Cam base',direction.capitalize()+' bolt guide reinforcement',guide)
    add('Cam base','Cam detent spring and anchor reinforcement',
        uncenter(masks['CAM05 base - cam detent spring and anchor'],a[1]))
    reference_wheel=a[2].rotate((0,0,-9.46)).rotate((180,0,0))
    for feature in ['cam slot '+str(i) for i in range(1,5)]+['detent tab']:
        mask=uncenter(masks['CAM05 wheel - '+feature],reference_wheel)
        add('Cam wheel',feature.capitalize()+' reinforcement',mask.rotate((180,0,0)).rotate((0,0,9.46)))
    for bay in l['bays']:
        name='R'+bay['key'].replace(',',' C')
        x,y=bay['x'],bay['y']
        half=bay['change_mm']/2
        spring=uncenter(masks['Right latched tub - front spring and anchor'],a[10])
        add(name+' tub',name+' spring and root reinforcement',spring.translate((x,y-half,0)))
        for label,sign in [('rear hood +15',1),('rear hood +61',1),('front catch +38',-1)]:
            mask=masks['CAM03 rear-hook dock - '+label].translate((x-38,y+sign*half,15))
            add('Dock',name+' '+label+' reinforcement',mask)


def mid_length(obj, delta):
    """Remove an equidistant band or extrude its section. End features translate rigidly."""
    if abs(delta)<1e-8:
        return obj
    # Rotate Y into Z, so the slice can be extruded in its native XY plane.
    s=obj.rotate((90,0,0))
    cut=max(0,-delta/2)
    plus=s.trim_by_plane((0,0,1),cut-.0001).translate((0,0,delta/2))
    minus=s.trim_by_plane((0,0,-1),cut-.0001).translate((0,0,-delta/2))
    parts=[plus,minus]
    if delta>0:
        parts.append(s.slice(0).extrude(delta).translate((0,0,-delta/2)))
    return union(parts).rotate((-90,0,0))


def radial(obj,k,offset=0):
    return obj.translate((offset,0,0)).rotate((0,0,90*k))


def elongate_bolt(obj,k,delta):
    straight=obj.rotate((0,0,-90*k))
    if delta < 1e-8:
        return obj
    cut=45.
    # Extrude a uniform backed blade section well outside the follower and wheel.
    s=straight.translate((-cut,0,0)).rotate((0,-90,0))
    plus,minus=s.split_by_plane((0,0,1),0)
    stretched=union([minus,s.slice(0).extrude(delta),plus.translate((0,0,delta))])
    return radial(stretched.rotate((0,90,0)),k,cut)


def vault(cx,cy,bottom,margin=0):
    # Straight side faces and a shallow barrel roof above the loaded arches.
    # The extra stock envelope extends the eaves in both horizontal directions.
    yz=[(-cy-margin,bottom),(cy+margin,bottom)]
    for y in np.linspace(cy+margin,-cy-margin,65):
        z=174-18*(min(abs(y),cy)/cy)**2+margin
        yz.append((y,z))
    cross=mf.CrossSection([np.asarray(yz)],mf.FillRule.EvenOdd)
    return cross.extrude(2*(cx+margin)).transform([[0,0,1,-cx-margin],[1,0,0,0],[0,1,0,0]])


def check_overlap(a,b,label,tolerance=.008):
    vol=max(0.,(a^b).volume())
    if vol>tolerance:
        raise ValueError(f"{label}: {vol:.4f} cubic millimetres of overlap")
    return vol


def source_fit(source,datum,cx,cy,limits):
    src=source.translate((-np.array(datum)).tolist())
    required=vault(cx,cy,.2,12)
    # Also check the source footprint at the functional base.
    def fits(scale):
        return (required-src.scale((scale,)*3)).volume()<.001
    scale=1.
    if not fits(scale):
        low=1.
        while scale<128 and not fits(scale):
            low=scale
            scale*=1.2
        if not fits(scale):
            raise ValueError("No continuous stock around the supplied datum; align or repair the source")
        for _ in range(18):
            mid=(low+scale)/2
            if fits(mid): scale=mid
            else: low=mid
        scale+=.0001
    scaled=src.scale((scale,)*3)
    bounds=np.array(scaled.bounding_box()).reshape(2,3)
    dims=bounds[1]-bounds[0]
    if limits and np.any(dims>np.asarray(limits)+1e-6):
        raise ValueError(f"Uniform shell scale {scale:.4f} needs {dims.round(2).tolist()} mm; finished size limit {limits}")
    return scaled,scale,dims.tolist()


class Build:
    def __init__(self,folder):
        self.folder=folder
        self.solids={}
        self.meshes=[]

    def add(self,name,s,group,profile,rotation=(0,0,0),role="part",parent=None):
        if s.status()!=mf.Error.NoError or s.volume()<=0:
            raise ValueError("Invalid geometry: "+name)
        shells=[b for b in s.decompose() if abs(b.volume())>.00001]
        if role!="modifier" and len(shells)!=1:
            raise ValueError(f"{name} has disconnected bodies: {[round(b.volume(),3) for b in shells]}")
        s=shells[0] if len(shells)==1 else s
        mesh=s.to_mesh64()
        file=f"part-{len(self.meshes)+1:03d}.npz"
        np.savez_compressed(self.folder/file,v=np.array(mesh.vert_properties)[:,:3],f=mesh.tri_verts)
        self.solids[name]=s
        self.meshes.append(dict(name=name,file=file,group=group,profile=profile,rotation=rotation,
                                role=role,parent=parent or name))
        return s


def interior(build,assets,l):
    cx,cy=l['cx'],l['cy']
    dock=assets[7].trim_by_plane((0,0,-1),-17.5)
    chassis=assets[1]^box((-75,-55,-1),(75,55,18))
    plate=box((-cx+1.5,-cy+1.5,15),(cx-1.5,cy-1.5,17.5))
    # Retain the complete screw and locator bores of the source plate.
    cover=dock+(plate-box((-74,-54,14),(74,54,18)))
    upper=(assets[7]^box((.1,-56,17.5),(76,56,31))).translate((-38,0,0))
    # Original raised seat contains service holes. Fill and re-drill at the fixed cam datum.
    for x in (-60,60):
        for y in (-42,42):
            if x>0:
                upper+=M.cylinder(3,3.8,3.8,64).translate((x-38,y,17.5))
    loads=[]
    for bay in l['bays']:
        d=bay['change_mm']
        name="R"+bay['key'].replace(","," C")
        off=(bay['x'],bay['y'],0)
        seat=mid_length(upper,d).translate(off)
        cover+=seat
        tub,arch,lid=[mid_length(assets[i],d).translate(off) for i in (10,11,12)]
        holder=assets[13].translate((off[0],off[1]-24-d/2,0))
        specs=[(" tub",tub,"Right latched tub",(0,0,0)),(" arch",arch,"Right topper container",(0,-90,0)),
               (" arch lid",lid,"Right topper lid",(0,90,0)),(" V23 holder",holder,"Right V23 commander holder",(0,0,0))]
        for suffix,obj,profile,rotation in specs:
            build.add(name+suffix,obj,"Card bays",profile,rotation)
        check_overlap(tub,holder,name+" holder in front groove")
        check_overlap(tub,arch,name+" topper seat")
        check_overlap(arch,lid,name+" closed arch lid")
        width=bay['sleeve_width_mm']/2
        card=box((off[0]-width,off[1]-29-d/2+.5,22.6),
                 (off[0]+width,off[1]-29-d/2+.5+bay["deck_mm"],22.6+bay['sleeve_height_mm']))
        for part in [tub,arch,holder]:
            check_overlap(card,part,name+" deck clearance")
        loads.append((bay,union([tub,arch,lid,holder]),tub))
    # Restore screwdriver access at the four unchanged countersink locations.
    for x in (-60,60):
        for y in (-42,42):
            cover-=M.cylinder(18,3.8,3.8,64).translate((x,y,17.5))
    build.add("Dock",cover,"Cam and dock","CAM03 rear-hook dock")
    build.add("Cam wheel",assets[2],"Cam and dock","CAM05 wheel",(180,0,0))
    build.add("Center spacer",assets[8],"Cam and dock","CAM02 center spacer")
    for k in range(4):
        delta=(cx-77,cy-57)[k%2]
        bolt=elongate_bolt(assets[3+k],k,delta)
        build.add(f"Bolt {k+1}",bolt,"Cam and dock",f"CAM05 bolt-{k}",(180,0,0))
        # Extend the existing slide bed and side bearing faces. Cover backs the blade.
        start=(75,55)[k%2]
        if delta>.001:
            rail=box((start-.2,-9,2),(start+delta,9,15))-box((start-.3,-5.16,8.55),(start+delta+.1,5.16,15.1))
            chassis+=radial(rail,k)
    for i,(bay,loaded,tub) in enumerate(loads):
        check_overlap(tub,cover,bay['key']+" dock fit")
        other=union([v[1] for j,v in enumerate(loads) if j!=i])
        # Release front tooth, tilt about the rear pin, then draw forward and lift.
        py=bay['y']+49.5+bay['change_mm']/2
        thumb=box((bay['x']-5,bay['y']-69-bay['change_mm']/2,30),
                  (bay['x']+14,bay['y']-52.5-bay['change_mm']/2,64))
        check_overlap(thumb,other,bay['key']+" occupied latch approach")
        # Displace the free spring toward the tub, using the Boney 1.45 mm release shape.
        # The mask isolates the front beam, thumb pad and tooth at the relocated datum.
        def squeeze(vertices):
            p=np.array(vertices)
            x=p[:,0]-bay['x']
            y=p[:,1]-bay['y']+bay['change_mm']/2
            selected=(x>-15)&(x<15)&(y<-48.5)&(p[:,2]<37)
            u=np.clip((x+14)/19,0,1)
            p[selected,1]+=1.45*(u*u*(3-2*u))[selected]
            return p
        released=tub.warp_batch(squeeze)
        release_angle=max(8.,math.degrees(math.asin(99*math.sin(math.radians(8))/(99+bay['change_mm']))))
        bay['release_angle_deg']=release_angle
        for angle in np.linspace(0,release_angle,25):
            tilted=loaded.translate((0,-py,-23.3)).rotate((-angle,0,0)).translate((0,py,23.3))
            check_overlap(tilted,other,bay['key']+" occupied tilt path")
            rocked=released.translate((0,-py,-23.3)).rotate((-angle,0,0)).translate((0,py,23.3))
            check_overlap(rocked,cover,bay['key']+" released tilt past dock")
        for t in np.linspace(0,1,9):
            check_overlap(tilted.translate((0,-10*t,0)),other,bay['key']+" occupied withdrawal")
            check_overlap(rocked.translate((0,-10*t,0)),cover,bay['key']+" rear lug withdrawal")
        for height in (0,3,10,30,80,150):
            check_overlap(tilted.translate((0,-10,height)),other,bay['key']+" released tub lift")
    return chassis,cover,union([v[1] for v in loads])


def shell(build,a,source,cx,cy):
    hollow=(source-vault(cx,cy,-2)).trim_by_plane((0,0,1),WALL_BOTTOM)
    roof,lower=hollow.split_by_plane((0,0,1),SEAM)
    lower=lower.trim_by_plane((0,0,-1),-(SEAM-.2))
    station=cy+3.
    far=max(abs(x) for x in source.bounding_box())+200
    outline=[(-far,-far),(far,-far),(far,-station),(cx+0.1,-station),(cx-1.2,-cy+.5),(-cx+1.2,-cy+.5),(-cx-.1,-station),(-far,-station)]
    end=mf.CrossSection([np.asarray(outline)],mf.FillRule.EvenOdd)
    def prism(section):
        return section.extrude(SEAM+5)
    front_mask=prism(end)
    front=lower^front_mask
    back=lower^front_mask.mirror((0,1,0))
    gap_mask=prism(end.offset(.3))
    middle=lower-gap_mask-gap_mask.mirror((0,1,0))
    right,left=middle.split_by_plane((1,0,0),0)
    walls=[right,back,left,front]
    toe=SEAM-67.6
    for endsign,ei in [(-1,3),(1,1)]:
        for sign,si in [(-1,2),(1,0)]:
            mat=[[1,0,0,sign*(cx+5.5)],[0,endsign,0,endsign*station],[0,0,1,toe]]
            rail=a[16].transform(mat)
            walls[ei]-=a[17].transform(mat)
            walls[si]+=rail
            # Support only the projecting toe. A PLA cap separates its underside.
            x=sign*(cx+5.5)
            y=endsign*(station+3.0)
            name=("Right","Back","Left","Front")[si]
            for role,z0,z1 in [("support",WALL_BOTTOM,toe-.4),("film",toe-.4,toe)]:
                block=box((x-3.5,y-1.9,z0),(x+3.5,y+1.9,z1))
                build.add(f"{name} toe {endsign:+d} {role}",block,"Modeled supports",name,role=role,parent=name)
    masks=[]
    sockets=[]
    for k,name in enumerate(("Right","Back","Left","Front")):
        c=(cx,cy)[k%2]
        start=23 if k%2==0 else 18
        place=lambda i:radial(a[i],k,c+1.0).translate((0,0,SEAM))
        walls[k]=((walls[k]+place(start))-place(start+1))+place(start+2)
        roof=(roof+place(start+3))-place(start+4)
        masks.append(radial(box((c-1,-(28 if k%2==0 else 50),SEAM-.1),(c+10,(28 if k%2==0 else 50),SEAM+21)),k))
        # The captured socket includes its tapered lip and retention shoulder.
        socket=radial(a[9],k,c-77)
        pocket=box((76.99,-6,8.54),(80.5,6,11.86))-a[9]
        walls[k]-=radial(pocket,k,c-77)
        walls[k]+=socket
        sockets.append(socket)
        build.add(name,walls[k],"Shell",name)
    build.add("Lid",roof,"Shell","Lid")
    xmin,ymin,_,xmax,ymax,_=roof.bounding_box()
    masks.append(roof^box((xmin-1,ymin-1,SEAM-.1),(xmax+1,ymax+1,SEAM+3.2)))
    build.add("Lid rim reinforcement",union(masks),"Reinforcement","Lid",role="modifier",parent="Lid")
    for i in range(4):
        for j in range(i):
            check_overlap(walls[i],walls[j],f"wall corners {i} {j}")
        check_overlap(walls[i],roof,"seated lid to wall")
        if (walls[i]^roof.translate((0,0,1))).volume()<1:
            raise ValueError("Open-groove hook failed to retain the lid")
    for side in (walls[0],walls[2]):
        for height in np.linspace(0,SEAM,29):
            for end in (walls[1],walls[3]):
                check_overlap(side.translate((0,0,height)),end,"dovetail insertion")
    return union([roof,*walls]),sockets


def trestles(build,ref,cx,cy):
    mesh=ref.to_mesh64()
    v=np.array(mesh.vert_properties)[:,:3]
    x0,y0,z0=v.min(axis=0)
    x1,y1,_=v.max(axis=0)
    # Find the crown of the reference rail at each sampled Y; keep the fork underneath.
    keys=np.unique(np.round(v[:,1],4))
    top=np.array([v[np.isclose(v[:,1],y,rtol=0,atol=.00006),2].max() for y in keys])
    keep=top>128
    for i,x in enumerate(np.linspace(-cx+10,cx-10,max(2,math.ceil((2*cx-20)/20)+1))):
        p=v.copy()
        p[:,0]+=x-(x0+x1)/2
        p[:,1]=(v[:,1]-(y0+y1)/2)*(2*cy-9)/(y1-y0)
        roof=174-18*(p[:,1]/cy)**2
        crown=np.interp(v[:,1],keys[keep],top[keep])
        p[:,2]=SEAM+(v[:,2]-z0)/(crown-z0)*(roof-.24-SEAM)
        stand=solid(p,mesh.tri_verts)
        check_overlap(stand,build.solids["Lid"],"roof support intersects lid")
        build.add(f"Roof fork {i+1}",stand,"Modeled supports","Lid",role="support",parent="Lid")


def construct(cfg,source_path,work):
    l=layout(cfg)
    cx,cy=l['cx'],l['cy']
    a=matched()
    with np.load(source_path) as data:
        v=data['v']
        source=solid(v,data['f'])
        if len(source.decompose())!=1:
            raise ValueError("Choose or repair one solid chest")
        datum=cfg.get("datum_mm",[*((v.max(0)+v.min(0))/2)[:2],v[:,2].min()])
    source,scale,dims=source_fit(source,datum,cx,cy,cfg.get("max_finished_mm"))
    b=Build(work)
    chassis,dock,loaded=interior(b,a,l)
    exterior,sockets=shell(b,a,source,cx,cy)
    sole=source.trim_by_plane((0,0,-1),-4)-box((-74.9,-54.9,-1),(74.9,54.9,5))
    # Preserve the visible seam gap while giving the shell a positive hard stop.
    # The integral land carries the weight; its chamfered pilot registers X and Y.
    outer=mf.CrossSection.square((2*cx+6,2*cy+6),True)
    inside=mf.CrossSection.square((2*cx-6,2*cy-6),True)
    bearing=(outer-inside).extrude(WALL_BOTTOM-3.9).translate((0,0,3.9))
    pilot=mf.CrossSection.square((2*cx-.6,2*cy-.6),True)
    straight=(pilot-inside).extrude(1.6).translate((0,0,WALL_BOTTOM))
    lead=pilot.extrude(.8,scale_top=((cx-1.1)/(cx-.3),(cy-1.1)/(cy-.3))).translate((0,0,WALL_BOTTOM+1.6))
    lead-=inside.extrude(4).translate((0,0,WALL_BOTTOM))
    base=b.add("Cam base",union([chassis,sole,bearing,straight,lead]),"Cam and dock","CAM05 base")
    if (base^exterior.translate((0,0,-.05))).volume()<1:
        raise ValueError("Shell bearing does not stop downward travel")
    reinforcement(b,a,l)
    trestles(b,a[28],cx,cy)
    check_overlap(base,dock,"base and dock")
    for k,name in enumerate(('Right','Back','Left','Front')):
        if (b.solids[name].translate((0,0,1))^b.solids[f'Bolt {k+1}']).volume()<1:
            raise ValueError('Locked socket does not retain '+name)
    for h in [0,.35,1,4,9,18,32,55,76,96,124,155]:
        raised=exterior.translate((0,0,h))
        check_overlap(raised,loaded,"shell extraction over occupied bays")
        check_overlap(raised,base,"shell extraction over base")
        check_overlap(raised,dock,"shell extraction over dock")
    # Check the complete angular interval, including the two end dwells.
    rigid_base=base-box((-47,-10,6),(-40,-4,12))
    for angle in np.linspace(9.46,70.54,63):
        t=np.clip((angle-16)/50,0,1)
        dr=-STROKE*t*t*(3-2*t)
        wheel=a[2].rotate((0,0,angle-9.46))
        check_overlap(wheel,dock,"wheel under dock")
        check_overlap(wheel,a[8],"wheel and spacer")
        # The fixed CAM05 ball intentionally cams over the tab near the locked stop.
        check_overlap(wheel,rigid_base,"wheel bearing and hard stops",.02)
        for k in range(4):
            dx,dy=[(1,0),(0,1),(-1,0),(0,-1)][k]
            bolt=b.solids[f"Bolt {k+1}"].translate((dx*dr,dy*dr,0))
            for label,host in [("cam follower",wheel),("socket",sockets[k]),("slide bed",base),("backing",dock)]:
                check_overlap(bolt,host,f"{label} at {angle:.2f}")
            if angle==70.54:
                for h in [0,1,3,6,12]:
                    check_overlap(bolt,exterior.translate((0,0,h)),"retracted bolt during shell lift")
    result=dict(layout=l,meshes=b.meshes,datum=list(map(float,datum)),shell_scale=scale,dimensions_mm=dims,
                sample_counts=dict(cam_angles=63,shell_lift=12,occupied_tilt_per_bay=25,side_wall_slide=29),
                physical_print="untested")
    (work/"assembly.json").write_text(json.dumps(result,indent=2))
    return result

