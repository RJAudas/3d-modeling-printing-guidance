"""Shared metadata and small geometric operations for the foundational galleries."""
from copy import copy
from common import *

GROUPS = {
    "G05": ("Slides and linear guides", "slides"), "G06": ("Springs and compliant mechanisms", "springs"),
    "G07": ("Ratchets, detents and indexing", "indexing"), "G14": ("Structural reinforcement", "reinforcement"),
    "G15": ("Fasteners and hardware integration", "hardware"), "G16": ("Mounting and attachment systems", "mounts"),
    "G17": ("Ergonomics and user interaction", "grips"), "G18": ("Printability and manufacturing patterns", "manufacturing"),
}
def filename(group):
    return group+"-"+GROUPS[group][0].lower().replace(",", "").replace(" ", "-")

def study(pid, title, parts, intent, action, limits, printing, *, terms, dims, fit="not_applicable", deps=(), hardware=(), section=(1,0)):
    e=Pattern(pid,title,parts,intent,action,"",limits,printing,dependencies=deps,hardware=hardware,section=section,dimensions=dims,fit=fit)
    e.terms=terms.split(" | ")
    return e

def original(pid):
    if pid.startswith("G05"):
        import phase2_slides
        return phase2_slides.examples()[int(pid[-3:])-1]
    if pid=="G02-006":
        from hinges import living
        return living()
    from cutouts import all_patterns
    return next(e for e in all_patterns() if e.id==pid)

def reuse(pid,title,source,terms):
    e=copy(original(source))
    e.id=pid; e.title=title; e.canonical=source
    e.dependencies=(source,); e.terms=terms.split(" | ")
    return e

def stroke(e, part, vector, name="Travel", count=25):
    p=e.parts
    return e.travel(name,lambda t:{**p,part:p[part].translate(tuple(t*x for x in vector))},samples=count,views=(0,.5,1))

def baseline(e,name,part):
    e.variants[name]={"Comparison":part}
    return e

def planar_band(points, width, z0, z1, segments=24):
    # Union capsules to retain a round inside and outside transition at sampled turns.
    def disk(point):
        return mf.CrossSection.circle(width/2,segments).translate(point)
    sections=[disk(tuple(p)) for p in points]
    links=[(a+b).hull() for a,b in zip(sections,sections[1:])]
    profile=mf.CrossSection.batch_boolean(links,mf.OpType.Add)
    return profile.extrude(z1-z0).translate((0,0,z0))


