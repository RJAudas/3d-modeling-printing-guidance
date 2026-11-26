"""Nominal constructive solids, in millimetres. Fit allowances are deliberately unbound."""
from dataclasses import dataclass, field
from math import sin, cos, radians
import numpy as np
import manifold3d as mf

M = mf.Manifold

def box(x0,x1,y0,y1,z0,z1):
    return M.cube((x1-x0,y1-y0,z1-z0)).translate((x0,y0,z0))

def outline(points):
    area = sum(x*v-y*u for (x,y),(u,v) in zip(points,points[1:]+points[:1]))
    return mf.CrossSection([points if area>0 else points[::-1]])

def prism(points, z0, z1):
    return outline(points).extrude(z1-z0).translate((0,0,z0))

def cylinder(r,z0,z1,x=0,y=0):
    return M.cylinder(z1-z0,r,r,64).translate((x,y,z0))

def xz(points,y0,y1):
    return prism(points,-y1,-y0).rotate((90,0,0))

def ring(x,y,t,z0,z1):
    return box(-x,x,-y,y,z0,z1)-box(t-x,x-t,t-y,y-t,z0-1,z1+1)

def turn(solid,angle,axis=(0,0,1),pivot=(0,0,0)):
    return solid.translate(tuple(-x for x in pivot)).rotate(tuple(a*angle for a in axis)).translate(pivot)

def fuse(*parts):
    return M.batch_boolean(parts,mf.OpType.Add)

@dataclass
class Step:
    part: str
    start: tuple = (0,0,0)
    end: tuple = (0,0,0)
    angles: tuple = (0,0)
    axis: tuple = (0,0,1)
    pivot: tuple = (0,0,0)
    against: tuple = ()
    flex: tuple = ()   # Only these interfaces have intended elastic contact.
    label: str = "Seat"

    def pose(self,solid,t):
        offset = tuple(a+(b-a)*t for a,b in zip(self.start,self.end))
        angle = self.angles[0]+(self.angles[1]-self.angles[0])*t
        return turn(solid,angle,self.axis,self.pivot).translate(offset)

@dataclass
class Example:
    parts: dict
    steps: list
    probes: list = field(default_factory=list)  # moved part, fixed part, translation, blocked?
    variants: dict = field(default_factory=dict)
    detail: dict = field(default_factory=dict)
    section_axis: int = 0
    section_at: float = 0

def slide(parts,mover,offset,**kwargs):
    return Example(parts,[Step(mover,offset,**kwargs)])

def hook(flex=0,grip=False):
    # Vertical cantilever. Root flare, nose entry ramp, horizontal retaining face.
    # Flex pose follows a clamped-beam shape; it is a travel illustration.
    profile=[(-2,-1),(3,-1),(3,0),(1.5,2),(1.5,9),(3.5,9),(3.5,9.8),(1.4,13),(-.5,13),(-.5,2)]
    h=xz(profile,-3,3)
    if grip:
        h+=box(-2.8,.4,-2.8,2.8,11,12.4)
    if flex:
        h=h.refine(3).warp(lambda v:(v[0]-flex*min(1,max(0,v[2]/13))**2,v[1],v[2]))
    return h

def latch(flex=0,blind=False):
    clip=box(-8,3,-5,5,-3,0)+hook(flex)
    keep=box(3.5,6,-5,5,0,14)+box(1.5,4,-5,5,6.8,9)
    if blind:
        keep+=box(-3,6,-5,5,14,16)
        keep+=box(-3,6,3.4,5,0,15)
        keep+=box(-3,6,-5,-3.4,0,15)
    return {"Clip":clip,"Keeper":keep}

def vertical_profile(kind):
    if kind=="T":
        return outline([(-2,-2),(2,-2),(2,2),(4.5,2),(4.5,4.5),(-4.5,4.5),(-4.5,2),(-2,2)])
    if kind=="tongue":
        return outline([(-3,-2),(3,-2),(3,3.6),(2.6,4),(-2.6,4),(-3,3.6)])
    if kind=="bulb":
        return mf.CrossSection.circle(3.2,64).translate((0,3.8))+outline([(-1.6,-2),(1.6,-2),(1.75,1.5),(-1.75,1.5)])
    return outline([(-2.1,-2),(2.1,-2),(2.1,0),(4.4,4.4),(-4.4,4.4),(-2.1,0)])

def rail(kind="dove",stop=False,corner=False):
    sec=vertical_profile(kind)
    taper=1.34 if kind=="wedge" else 1
    male=sec.extrude(24,scale_top=(taper,1))
    carrier=box(-4,4,-13,0,0,24) if corner else box(-8,8,-4,0,0,24)
    receiver=box(-9,9,0,9,-3 if stop else 0,24)
    entry=sec.extrude(2,scale_top=(1.17,1.14)).scale((taper,1,1)).translate((0,0,22))
    tool=male+entry
    if kind=="T":
        for x in (-3.8,3.8):
            tool+=cylinder(.55,0,24,x,4.4)
    return {"Rail":carrier+male,"Receiver":receiver-tool}

def keyed_stud():
    stem=cylinder(2,0,6)
    stud=box(-4,4,-4,4,-3,0)+stem+cylinder(4,5,7)
    cut=cylinder(4,0,7,-10)+box(-10,0,-2,2,0,7)+cylinder(2,0,7)
    plate=box(-16,6,-7,7,1,5)-cut
    return Example({"Stud":stud,"Plate":plate},[Step("Stud",(-10,0,-9),(-10,0,0),label="Pass head through entry"),Step("Stud",(-10,0,0),label="Slide to closed slot end")],
                   [("Stud","Plate",(0,0,-1),True),("Stud","Plate",(1,0,0),True)])

def detent():
    beam=box(-12,9,-3,0,0,4)+box(-14,-10,-8,0,0,4)+box(-14,11,-9,-7,0,4)
    bump=M.sphere(2.2,32).translate((6,-1,2))
    side=box(-14,14,0,5,-1,6)-bump
    return Example({"Spring slider":beam+bump,"Track":side},[Step("Spring slider",(-30,0,0),flex=("Track",))],section_axis=2,section_at=2)

def bayonet():
    # A true annular sector follows the trailing/leading edges of each lug.
    def sector(r0,r1,a,b,z0,z1):
        s=M.revolve(outline([(r0,z0),(r1,z0),(r1,z1),(r0,z1)]),144,b-a)
        return s.rotate((0,0,a))
    plug=cylinder(8.5,-4,13)+cylinder(10.4,13,16)
    socket=cylinder(13,0,13)-cylinder(9,-1,14)
    for a in (0,180):
        plug+=sector(7.9,11,a,a+12,3,5)
        socket-=sector(8,11.6,a-60,a-48,3,14)
        socket-=sector(8,11.6,a-60,a+12,3,5)
    return Example({"Plug":plug,"Socket":socket},[Step("Plug",(0,0,16),angles=(-60,-60),label="Insert lugs"),Step("Plug",angles=(-60,0),label="Turn 60 degrees to stop")],
                   [("Plug","Socket",(0,0,1),True)],section_axis=1,section_at=0)

def annular():
    body=cylinder(9,0,12)
    bead=M.revolve(outline([(8.8,6),(9.8,6.8),(9.8,7.5),(9,8.7)]),64)
    body+=bead
    cap=cylinder(11.2,3,14)-cylinder(9,2,12)
    cap-=bead
    cap-=M.revolve(outline([(8.8,2.9),(10.1,2.9),(9,4.5),(8.8,4.5)]),64)
    split=cap
    for a in range(0,360,90):
        split-=box(8,12,-.7,.7,2,9.3).rotate((0,0,a))
    return Example({"Cap":cap,"Body":body},[Step("Cap",(0,0,15),flex=("Body",))],
                   [("Cap","Body",(0,0,1),True)],{"Relieved skirt":{"Cap":split,"Body":body}})

def perimeter():
    base=ring(15,12,3,-3,0)
    rim=ring(19,16,2,6.8,10)
    for a,d in [(0,15),(180,15),(90,12),(270,12)]:
        base+=hook().translate((d-2,0,0)).rotate((0,0,a))
        ledge=box(d-.5,d+2.2,-3.6,3.6,6.8,9)
        rim+=ledge.rotate((0,0,a))
    return Example({"Wall rim":base,"Lid rim":rim},[Step("Lid rim",(0,0,18),flex=("Wall rim",))],
                   [("Lid rim","Wall rim",(0,0,1),True)],section_axis=1)

def hinge_parts():
    # Hinge axis +Y; leaves extend to opposite sides at closure.
    barrel=(cylinder(4.5,-5,5)-cylinder(3/cos(radians(180/64)),-6,6)).rotate((90,0,0))
    # Open towards +Z. The throat is narrower than the 6 mm pivot.
    barrel-=box(-2.4,2.4,-6,6,0,6)
    fixed=barrel+box(-12,-3.6,-5,5,-2.8,-.5)
    pin=cylinder(3,-8,8).rotate((90,0,0))
    for y in (-7.8,5):
        pin+=box(-2,13,y,y+2.8,-1.8,1.8)
    pin+=box(9,14,-7.8,7.8,-1.8,1.8)
    return fixed,pin

def conventional(i):
    if i==15:
        tab=box(-12,0,-4,4,0,14)+box(-1,5,-2.8,2.8,4,10)
        receiver=box(0,8,-10,10,0,14)-tab
        return slide({"Tenon":tab,"Mortise":receiver},"Tenon",(-14,0,0))
    if i==16:
        end=box(-12,-4,-4,0,0,20)
        side=box(-4,0,0,12,0,20)
        for n in range(5):
            tooth=box(-4,0,-4,0,n*4,(n+1)*4)
            if n%2==0: end+=tooth
            else: side+=tooth
        return slide({"End":end,"Side":side},"End",(-14,0,0))
    if i==17:
        piece=box(-13,0,-8,8,0,5)+box(-1,4,-2,2,0,5)+cylinder(3.8,0,5,4)
        return slide({"Lobed panel":piece,"Pocket panel":box(0,14,-8,8,0,5)-piece},"Lobed panel",(0,0,9))
    if i==18:
        low=box(-14,0,-5,5,0,8)+box(-1,7,-5,5,0,4)
        high=box(0,15,-5,5,0,8)-low
        return slide({"Upper lap":high,"Lower lap":low},"Upper lap",(0,0,10))
    key=prism([(-7,-4),(0,-2),(7,-4),(7,4),(0,2),(-7,4)],2,6)
    return Example({"Key":key,"Left":box(-14,0,-7,7,0,6)-key,"Right":box(0,14,-7,7,0,6)-key},[Step("Key",(0,0,9))],
                   [("Left","Key",(-1,0,0),True),("Key","Right",(0,0,6),False)],section_axis=2,section_at=4)

