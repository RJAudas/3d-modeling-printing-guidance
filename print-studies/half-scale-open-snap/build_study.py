"""Build matched half-scale rim trials. Distances are physical millimetres on the plate."""
from pathlib import Path
from math import sin,cos,radians
import os
import hashlib,json,sys
import numpy as np
import manifold3d as mf

OUT=Path(__file__).resolve().parent
WORK=OUT/".work"
qa_path=os.environ.get("OPEN_SNAP_QA_DIR")
if not qa_path:
    raise SystemExit("Set OPEN_SNAP_QA_DIR to the directory containing the r002 and r003 reference trials.")
QA=Path(qa_path).resolve()
R3=QA/"four-side-lock-demo-half-r003"
R2=QA/"four-side-lock-demo-half-r002"
sys.path.insert(0,str(R2))
import lock_geometry as original
old=original.old
M=mf.Manifold
SITES=original.sites
PARTS=("Wall ring","Lid ring")
CODES=("control","round","hybrid")
RAD=2.05
GAP=.22
AXIAL=.24
HALF_WIDTH=6.
BACK_RADIUS=4.6
AZ=3.5

def load_npz(path):
    with np.load(path) as d:return M(mf.Mesh(d['v'],d['f'].astype('I')))

def trim_box(r0,z0,r1,z1,span,at=0):
    return M.cube((r1-r0,z1-z0,span)).translate((r0,z0,at-span/2))

def shape(points,width,blend=.08):
    return original.shape(points,width,[blend]*len(points))

def save_npz(file,s):
    pieces=sorted(s.decompose(),key=lambda p:abs(p.volume()),reverse=True)
    assert pieces and all(abs(p.volume())<1e-7 for p in pieces[1:])
    s=pieces[0]
    for tol in (0,.00002,.00005,.0001):
        if tol:s=s.simplify(tol)
        m=s.to_mesh();v=m.vert_properties[:,:3].copy();f=m.tri_verts.copy()
        out=M(mf.Mesh(v,f))
        tri=v[f].astype(float)
        if out.status()==mf.Error.NoError and len(out.decompose())==1 and len(np.unique(v,axis=0))==len(v) and np.min(np.linalg.norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]),axis=1))>1e-10:
            np.savez_compressed(file,v=v,f=f);return out
    raise ValueError(file)

def stock():
    # Reproduce the neutral perimeter used by the original snap-ring generator.
    cache=OUT/"stock.npz"
    if cache.exists():
        with np.load(cache) as d:return [M(mf.Mesh(d[k+"v"],d[k+"f"].astype("I"))) for k in ("w","l")]
    raw=np.load(old.source_path);v=raw["v"]*.5;v[:,2]-=v[:,2].min()
    shell=M(mf.Mesh(v,raw["f"].astype("I"))).translate((0,0,-old.SEAM))
    polygons=shell.slice(-.012).to_polygons()
    inner=min(polygons,key=lambda p:np.sum(p[:,0]*np.roll(p[:,1],-1)-p[:,1]*np.roll(p[:,0],-1)))
    cap=old.cross(inner).offset(2.55,circular_segments=48)
    pad=[(-12.1,1.9),(-10.1,3.65),(10.1,3.65),(12.1,1.9),(12.1,-1),(-12.1,-1)]
    for origin,r,t in SITES.values():
        cap+=old.cross([np.array(origin)+np.array(t)*u+np.array(r)*x for u,x in pad])
    band=shell^cap.extrude(old.WALL+old.LID+.4).translate((0,0,-old.WALL-.2))
    blanks=[band^old.box(-55,-50,lo,55,55,hi) for lo,hi in [(-old.WALL,0),(0,old.LID)]]
    data={}
    for k,s in zip(("w","l"),blanks):
        m=s.simplify(.00004).to_mesh();data[k+"v"]=m.vert_properties[:,:3];data[k+"f"]=m.tri_verts
    np.savez_compressed(cache,**data)
    return stock()

def reference():
    return [load_npz(R2/"Wall ring.npz"),load_npz(R3/"Lid ring.npz")]

def mount(body,site,shift=0):
    return original.mount(body.translate((0,0,shift)),site)

def circular_profile(cx,cz,radius):
    return [(cx+radius*cos(radians(a)),cz+radius*sin(radians(a))) for a in np.linspace(0,360,97)[:-1]]

def profile(points,width):
    return old.cross(points).extrude(width).translate((0,0,-width/2))

def bead(cx,cz,width):
    return profile(circular_profile(cx,cz,RAD),width)

def socket(cx,cz,width,outward):
    # Single land from 55 degrees below the equator to 95 degrees above it.
    # No second jaw. All material beyond the cavity-side opening is cut away.
    s=1 if outward else -1
    a0=-55;rr=RAD+GAP
    arc=[(cx+s*rr*cos(radians(a)),cz+rr*sin(radians(a))) for a in np.linspace(a0,95,41)]
    lo=arc[0][1];hi=cz+rr+1.45
    xback=cx+s*(rr+1.50);tip=arc[0][0]
    shell=profile([*arc,(arc[-1][0],hi),(xback,hi),(xback,0),(tip+s*.70,0),(tip,lo-.28)],width)
    return shell

def round_site(wall,lid,site):
    width=12.;cx=-.46;cz=3.5
    _,relief,_,_,backer=original.features(width)
    stem=shape([(.4,-11),(1.75,-11),(1.75,-9),(1.06,-8.1),(.24,-7.25),(.24,cz),
                (-1.16,cz),(-1.16,-7.22),(-1.47,-8.32),(-1.52,-9.1)],width,.18)
    tab=stem+bead(cx,cz,width)
    guide=socket(cx,cz,width+1.8,True)
    # Restore a continuous backing only outside the bearing at this site.
    cut=trim_box(-7,-.02,cx+RAD+GAP+1.36,cz+RAD+GAP+1.31,width+.48)
    # Clear the pocket above the bearing for geometry integrated into the band.
    wall=(wall+mount(backer,site)-mount(relief,site))+mount(tab,site)
    lid=(lid-mount(cut,site))+mount(guide,site)
    return wall,lid

def hinge_side(wall,lid):
    cx=BACK_RADIUS;cz=AZ;site="Back"
    for offset in (-16,16):
        # Two short solid journals on sloped, integral external pedestals.
        post=shape([(1.0,-6.7),(2.25,-6.7),(cx+1.15,-3.2),(cx+1.15,cz),
                    (cx-1.15,cz),(cx-1.15,-1.5),(1.0,-3.1)],12,.18)
        wall+=mount(post+bead(cx,cz,12),site,offset)
        rec=socket(cx,cz,12-.0,False)
        # Outer ends of these caps constrain travel along the hinge axis.
        for sign in (-1,1):
            cheek=shape([(.8,0),(cx+.45,0),(cx+.65,1.15),(cx+.65,cz+RAD+GAP+1.45),(.8,cz+RAD+GAP+1.45)],1.6,.15)
            rec+=cheek.translate((0,0,sign*(6+AXIAL+.8)))
            rec+=trim_box(.87,cz+RAD+GAP+.65,cx,cz+RAD+GAP+1.30,2.4,sign*6.3)
        lid-=mount(trim_box(-2,-.01,7,cz+RAD+GAP+1.31,12+2*AXIAL),site,offset)
        lid+=mount(rec,site,offset)
    return wall,lid

def make():
    WORK.mkdir(exist_ok=True)
    base=reference()
    w,l=stock()
    rounded=(w,l)
    for side in SITES:rounded=round_site(*rounded,side)
    # Matched, exact front hook, root relief, keeper and backing from r003.
    front_region=mount(trim_box(-9,-15,8,17,51),"Front")
    hybrid=hinge_side((w-front_region)+(base[0]^front_region),(l-front_region)+(base[1]^front_region))
    allparts={}
    for name,pair in zip(CODES,(base,rounded,hybrid)):
        packed=[save_npz(WORK/(name+"-"+str(i)+".npz"),s) for i,s in enumerate(pair)]
        allparts[name]=packed
        print(name,[round(s.volume(),2) for s in packed],"seated overlap",round((packed[0]^packed[1]).volume(),5),flush=True)
    return allparts
if __name__=="__main__":make()

