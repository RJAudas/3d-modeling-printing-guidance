"""Shared Phase 1 construction contracts. Dimensions are nominal millimetres."""
from pathlib import Path
import sys
from dataclasses import dataclass, field
from math import cos, sin, radians, pi, sqrt
from itertools import combinations
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
G01=ROOT.parent/"joint-reference"
sys.path.insert(0,str(G01/"scripts"))
from geometry import M,mf,box,cylinder,outline,prism,xz,turn,ring,hook,fuse
from build_joint_library import solid_mesh, crop_section
import examples as joints

FILES={"G02":"G02-hinges-and-pivots","G03":"G03-locks-latches-and-catches",
       "G04":"G04-buttons-and-actuators","G13":"G13-holes-cutouts-and-pockets","A":"phase1-assemblies"}
TITLES={"G02":"Hinges and pivots","G03":"Locks, latches and catches","G04":"Buttons and actuators",
        "G13":"Holes, cutouts and pockets","A":"Mechanical assemblies"}
FIT="Etsy Modeling/skill_packages/design-durable-fdm-parts/SKILL.md#guide-entry-seat-progressively-and-retain-deliberately"
EPS=1e-4

def tube(r,lo,hi,axis="z",at=(0,0,0)):
    s=cylinder(r,lo,hi)
    if axis=="x":s=s.rotate((0,90,0))
    if axis=="y":s=s.rotate((-90,0,0))
    return s.translate(at)

def bore(r,lo,hi,axis="z",at=(0,0,0)):
    # Circumscribe the intended circular datum for angular sampling of polygonal bearings.
    return tube(r/cos(pi/64),lo,hi,axis,at)

def housing(outer,inner,lo,hi,axis="z",at=(0,0,0)):
    return tube(outer,lo,hi,axis,at)-bore(inner,lo-1,hi+1,axis,at)

def stadium(a,b,r,z0,z1):
    return (tube(r,z0,z1,at=(*a,0))+tube(r,z0,z1,at=(*b,0))).hull()

def bar(a,b,r,z0,z1):
    return stadium(a,b,r,z0,z1)

def offset(parts,shift):
    return {n:s.translate(shift) for n,s in parts.items()}

def swing(s,deg,pivot=(0,0,0),axis=(0,1,0)):
    return turn(s,deg,axis,pivot)

def triangle(t):
    return 1-abs(2*t-1)

@dataclass
class Travel:
    name:str
    pose:object    # normalized progress -> installed solids at this point
    samples:int=17
    compliant:tuple=()
    kind:str="operation"
    views:tuple=(0,.5,1)

@dataclass
class Pattern:
    id:str
    title:str
    parts:dict
    use:str
    installation:str
    release:str
    retention:str
    printing:str
    travels:list=field(default_factory=list)
    probes:list=field(default_factory=list)
    hardware:tuple=()
    tools:dict=field(default_factory=dict)
    variants:dict=field(default_factory=dict)
    dependencies:tuple=()
    canonical:str=""
    unresolved:str=""
    section:tuple=(0,0)
    dimensions:dict=field(default_factory=dict)
    # Nominal rigid fixtures share boundary datums. No manufactured allowance is assigned.
    fit:str="unresolved"
    def travel(self,name,fn,**kw):
        self.travels.append(Travel(name,fn,**kw))
        return self
    def insert(self,part,shift,against=None,flex=()):
        p=self.parts
        fixed={n:p[n] for n in (against if against is not None else p) if n!=part}
        def pose(t):
            return {**fixed,part:p[part].translate(tuple(k*(1-t) for k in shift))}
        return self.travel("Install "+part,pose,compliant=flex,kind="assembly",views=(0,1))
    def probe(self,name,moved,against):
        self.probes.append((name,moved,against))
        return self

def alias(jid,title,legacy):
    e=joints.build()[legacy]
    from catalog_data import GUIDE
    g=GUIDE[legacy]
    p=Pattern(jid,title,e.parts,g.use,g.access,g.access,g.retention,g.print_note,canonical=legacy,
              section=(e.section_axis,e.section_at))
    for st in e.steps:
        def pose(t,s=st):
            return {**e.parts,s.part:s.pose(e.parts[s.part],t)}
        p.travel(st.label,pose,compliant=tuple((st.part,n) for n in st.flex),kind="assembly" if st==e.steps[0] else "operation")
    for a,b,v,blocked in e.probes:
        if blocked:p.probe(a+" against "+b,e.parts[a].translate(v),e.parts[b])
    return p

