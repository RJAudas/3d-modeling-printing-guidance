"""Joint definitions and the shared mechanical interface for the demonstration chest."""
from geometry import *

def snaprail(blind=False):
    p=rail(stop=True)
    def place(s):
        return s.rotate((180,0,90)).translate((13.5,-1.5,19))
    unit=latch(blind=blind)
    p["Rail"]+=place(unit["Clip"])+box(7,15,-4,0,19,22)
    p["Receiver"]+=place(unit["Keeper"])
    p["Receiver"]-=box(8.4,9.2,0,1.6,18.9,25)
    return p

def hinge():
    fixed,pin=hinge_parts()
    return Example({"Pivot leaf":pin,"Socket leaf":fixed},
                   [Step("Pivot leaf",(0,0,14),flex=("Socket leaf",),label="Press into throat"),
                    Step("Pivot leaf",angles=(0,-90),axis=(0,1,0),label="Open")],
                   [("Pivot leaf","Socket leaf",(0,1,0),True)],section_axis=1)

# Chest datum at base centre. All values are demonstration stock and construction
# dimensions. Matching faces share one boundary. No printer gap is assigned.
HEIGHT=32
XRAIL=43
YSEAM=27
FLOOR=box(-42,42,-29,29,5,7)
CARD_PROBE=box(-36,36,-24,24,8,31)
PIVOT=(0,38,39)
def wall_rail(x,sign,entry=False):
    sec=vertical_profile("dove")
    body=sec.extrude(HEIGHT-2).translate((0,0,2))
    if entry:
        body+=sec.extrude(2,scale_top=(1.17,1.12)).translate((0,0,HEIGHT-2))
    if sign<0: body=body.mirror((0,1,0))
    return body.translate((x,sign*YSEAM,0))

def collar_hook(s,sign):
    part=s.rotate((180,0,-90)).translate((0,35.5,HEIGHT))
    return part if sign>0 else part.mirror((0,1,0))

def endwall(sign):
    panel=box(-48,48,27,34,0,HEIGHT)
    # Slot runs through the right end so the floor can enter horizontally.
    panel-=box(-42,49,26,29,5,7)
    for x in (-XRAIL,XRAIL): panel-=wall_rail(x,1,True)
    # Recess terminates under a solid shoulder. Tab tip has outside finger access.
    panel-=box(-3.7,3.7,31.7,35,18,23)
    panel-=collar_hook(hook(),1)
    return panel if sign>0 else panel.mirror((0,1,0))

def sidewall(sign):
    panel=box(40,46,-27,27,0,HEIGHT)
    for ysign in (-1,1): panel+=wall_rail(XRAIL,ysign)
    if sign<0:
        return panel.mirror((1,0,0))-FLOOR
    return panel-box(39,42,-30,30,-1,7)

def chest_hardware(release_collar=False,release_lid=False):
    collar=ring(48,34,7,32,35)
    for sign in (-1,1):
        bracket=box(-5,5,31,38,32,35)
        if sign<0: bracket=bracket.mirror((0,1,0))
        collar+=bracket+collar_hook(hook(6 if release_collar else 0,grip=True),sign)
    # Independent hinge carrier and slotted C barrel. Pivot runs along X.
    def axle(r,x0,x1):
        return cylinder(r,x0,x1).rotate((0,90,0)).translate(PIVOT)
    bearing=axle(4.5,-5,5)-axle(3/cos(radians(180/64)),-6,6)
    bearing-=box(-6,6,35.6,40.4,39,46)
    collar+=bearing+box(-5,5,32.2,39,32,35.2)
    # Front hook is offset from the collar release, which remains accessible.
    def front(s):
        return s.rotate((0,0,-90)).translate((17,-34,35))
    collar+=front(hook(6 if release_lid else 0))+box(12,22,-37,-30,32,35)
    # Arched roof has a continuous underside and thin arch-shaped end panels.
    ys=np.linspace(-32,32,33)
    arc=[(float(y),35+14*(1-(y/32)**2)) for y in ys]
    outer=arc+[(32,35),(-32,35)]
    # Build open arch shell as a band, avoiding coincident polygon end points.
    band=[(y,z+3) for y,z in arc]+list(reversed(arc))
    def across(poly,x0,x1):
        return prism(poly,x0,x1).transform(((0,0,1,0),(1,0,0,0),(0,1,0,0)))
    roof=across(band,-46,46)
    for a,b in [(-46,-43),(43,46)]:
        roof+=across(arc,a,b)
    roof+=ring(46,32,3,35,37)
    pin=axle(3,-9,9)
    for a,b in [(-9,-5),(5,9)]:
        pin+=box(a,b,29.8,39,37.1,40.4)
    # Open access well behind the latch also clears the flexed nose during swing.
    roof-=box(11,23,-33,-23,34,49)
    lid=roof+pin
    keeper=front(latch()["Keeper"])
    bridge=box(12,22,-40,-29,48.95,51.5)
    # A backed strap connects the keeper to the front rim outside the hook.
    strap=box(10,13.5,-32,-29,36.5,50)+box(20.5,24,-32,-29,36.5,50)
    lid+=keeper+bridge+strap
    return collar,lid

def chest():
    p={"Front":endwall(-1),"Back":endwall(1),"Left":sidewall(-1),"Floor":FLOOR,"Right":sidewall(1)}
    p["Collar"],p["Lid"]=chest_hardware()
    steps=[Step("Left",(0,0,35),against=("Front","Back"),label="Lower first side"),
           Step("Floor",(95,0,0),against=("Front","Back","Left"),label="Feed bottom from right"),
           Step("Right",(0,0,35),against=("Front","Back","Left","Floor"),label="Lower final side over base"),
           Step("Collar",(0,0,40),against=tuple(list(p)[:5]),flex=("Front","Back"),label="Seat collar and clips"),
           Step("Lid",(0,0,20),against=tuple(list(p)[:6]),flex=("Collar",),label="Seat hinge and front catch"),
           Step("Lid",angles=(0,-100),axis=(1,0,0),pivot=PIVOT,against=tuple(list(p)[:6]),flex=("Collar",),label="Release front catch and open")]
    probes=[("Floor","Right",(2,0,0),True),("Floor","Left",(-2,0,0),True),
            ("Floor","Back",(0,0,1),True),("Floor","Front",(0,0,-1),True),
            ("Left","Collar",(0,0,1),True),("Right","Collar",(0,0,1),True),
            ("Right","Back",(0,0,-1),True),("Collar","Back",(0,0,1),True),
            ("Collar","Front",(0,0,1),True)]
    e=Example(p,steps,probes,section_axis=0,section_at=17)
    # Relief on exterior panels, fully outside the protected interface zone.
    badge=xz([(-6,9),(0,8),(6,9),(6,16),(0,20),(-6,16)],-36,-33.5).translate((-16,0,0))
    flute=box(45,47.5,-9,9,13,17)
    roof_trim=box(-6,6,-3,3,50.7,53.2)
    e.variants["Interchangeable relief"]={**p,"Front":p["Front"]+badge,
                                         "Right":p["Right"]+flute,"Lid":p["Lid"]+roof_trim}
    return e

def build():
    all_examples={}
    r=slide(rail(),"Rail",(0,0,28))
    r.probes=[("Rail","Receiver",(0,-1,0),True),("Rail","Receiver",(0,0,1),False)]
    r.variants={"Stopped rail":rail(stop=True),"Right angle corner":rail(stop=True,corner=True)}
    all_examples[1]=r
    for i,kind in [(2,"wedge"),(3,"T"),(4,"tongue"),(5,"bulb")]:
        ex=slide(rail(kind,stop=i==2),"Rail",(0,0,28))
        ex.probes=[("Rail","Receiver",(0,-1,0),i!=4),("Rail","Receiver",(0,0,-1),i==2)]
        all_examples[i]=ex
    all_examples[6]=keyed_stud()
    all_examples[7]=slide(snaprail(),"Rail",(0,0,28),flex=("Receiver",))
    all_examples[7].probes=[("Rail","Receiver",(0,0,1),True),("Rail","Receiver",(0,0,-1),True)]
    all_examples[7].variants["Shielded catch"]=snaprail(True)
    all_examples[8]=slide(latch(),"Clip",(0,0,-18),flex=("Keeper",))
    all_examples[8].variants={"Release travel illustration":latch(4.5),"Shielded catch":latch(blind=True)}
    all_examples[8].probes=[("Clip","Keeper",(0,0,-1),True)]
    all_examples[9]=detent()
    all_examples[9].probes=[("Spring slider","Track",(-1,0,0),True)]
    all_examples[10]=bayonet()
    all_examples[11]=annular()
    all_examples[12]=perimeter()
    all_examples[13]=hinge()
    catch=latch()
    catch["Clip"]+=box(-8,6,-5,5,-3,0)
    catch["Keeper"]+=box(3.5,7,-5,5,0,7)
    catch["Clip"]+=box(-3,.4,-3,3,11.5,12.8)
    all_examples[14]=slide(catch,"Keeper",(0,0,17),flex=("Clip",))
    all_examples[14].probes=[("Keeper","Clip",(0,0,1),True)]
    for i in range(15,20): all_examples[i]=conventional(i)
    all_examples[15].probes=[("Tenon","Mortise",(-2,0,0),False),("Tenon","Mortise",(0,0,1),True)]
    all_examples[16].probes=[("End","Side",(-2,0,0),False),("End","Side",(0,0,1),True)]
    all_examples[17].probes=[("Lobed panel","Pocket panel",(-1,0,0),True),("Lobed panel","Pocket panel",(0,0,1),False)]
    all_examples[18].probes=[("Upper lap","Lower lap",(0,0,1),False),("Upper lap","Lower lap",(0,0,-1),True)]
    a=chest()
    walls={k:v for k,v in a.parts.items() if k not in ("Lid","Collar")}
    all_examples[20]=Example(walls,a.steps[:3],a.probes[:4],section_axis=0)
    all_examples[21]=Example({**walls,"Collar":a.parts["Collar"]},a.steps[3:4],a.probes[4:6]+a.probes[7:],section_axis=0)
    all_examples[4].variants["Captive bottom"]={"Panel edge":FLOOR,"Grooved back":walls["Back"]}
    all_examples["A01"]=a
    return {f"J{k:02d}" if isinstance(k,int) else k:v for k,v in all_examples.items()}

