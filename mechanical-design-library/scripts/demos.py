"""Application fixtures reuse the gallery solids on shared physical datums."""
from functools import lru_cache
from common import *
from geometry import latch
from closures import flex_release
from hinges import barrel
from pilots import plunger,depressed
from actuators import coil,right_angle
from cutouts import all_patterns as features,horizontal

def chest():
    old=joints.chest()
    walls={n:p for n,p in old.parts.items() if n not in ("Collar","Lid")}
    axis=joints.PIVOT
    def front(s):return s.rotate((0,0,-90)).translate((17,-34,35))
    def swing_lid(s,a):return turn(s,-a,(1,0,0),axis)
    def sector(start,end):
        face=outline([(7,47),(11,47),(11,50),(7,50)])
        return M.revolve(face,144,end-start).rotate((0,0,start)).rotate((0,90,0)).translate(axis)
    rotor=sector(250,270)+box(43,50,28,31,37,39)
    stop=sector(75,150)+box(45,50,45.5,48,32.5,39.5)+box(45,50,30,48,32,34.8)
    fixed,lid=old.parts["Collar"],old.parts["Lid"]
    @lru_cache(maxsize=192)
    def parts(button,q):
        if button:
            ck=flex_release(q)
            collar=(fixed-front(hook()))+front(ck["Fixed hook"])
            cover=(lid-front(latch()["Keeper"]))+front(ck["Button keeper"])
        else:
            collar=fixed if not q else (fixed-front(hook()))+front(hook(6*q))
            cover=lid
        return collar+stop,cover+rotor
    def pose(b,q,a):
        c,l=parts(b,q)
        return {**walls,"Collar":c,"Lid":swing_lid(l,a)}
    p=pose(True,0,0)
    e=Pattern("A02","Interchangeable lid closures",p,"Compare a manual hook and a recessed button release on the same hinged enclosure.",
        "Lower the left wall, slide in the floor, lower the right wall, seat the independent collar, then snap the lid into the rear bearing.",
        "Press the recessed front pad before swinging the lid. For teardown, remove the lid, release both structural collar hooks and reverse wall assembly.",
        "The lid hook blocks lift and its snap pivot is axially captured. The outboard stop bears at 100 degrees. The collar retains the wall seams independently.",
        "Print wall and latch trials before applying decorative changes. Keep the rear sweep, access wells and collar release pads clear.",
        dependencies=("A01","J20","J21","G02-002","G03-003","G03-008","G02-010"),section=(0,17),
        dimensions={"pivot_xyz_mm":axis,"opening_deg":100,"button_stroke_mm":4,"latch_datum_xyz_mm":[17,-34,35]})
    e.variants["Manual hook on common interface"]=pose(False,0,0)
    for st in old.steps[:5]:
        fixed_parts={k:p[k] for k in st.against}
        e.travel(st.label,lambda t,s=st,f=fixed_parts:{**f,s.part:s.pose(p[s.part],t)},
                 compliant=tuple((st.part,k) for k in st.flex),kind="assembly",views=(0,1))
    for b,label in ((True,"Button"),(False,"Manual hook")):
        e.travel(label+" release",lambda t,b=b:pose(b,t,0))
        e.travel(label+" open and close",lambda t,b=b:pose(b,1,100*triangle(t)),samples=51)
    e.travel("Remove structural collar after lid",lambda t:{**walls,"Collar":(joints.chest_hardware(True,False)[0]+stop).translate((0,0,40*t))},kind="assembly",views=(0,1))
    for a,b,d,blocked in old.probes:
        if blocked:e.probe(a+" retained by "+b,p[a].translate(d),p[b])
    e.probe("Opening stop beyond 100 degrees",swing_lid(parts(True,1)[1],102),parts(True,1)[0])
    e.probe("Closed lid held against opening",swing_lid(parts(True,0)[1],2),parts(True,0)[0])
    storage=box(-40,40,-25,25,7,31)
    e.tools={"Storage envelope":storage,"Front finger approach":box(14,20,-56,-47,43.9,47),
        "Protected lid relief zone":box(-13,13,-3,3,52,54),"Rear sweep witness at 50 degrees":swing_lid(lid,50)}
    e.unresolved="A01-scale interface fixture with an 80 × 50 × 24 mm storage witness. Size the internal clearance and service opening for the intended contents. Confirm access, clip recovery and stop strength."
    return e

def actuator_panel():
    receiver=box(-41,41,-20,20,-19,-16)-box(-38,38,-17,17,-20,-15)
    receiver+=box(-40,40,17,20,-24,-18)+box(-9,9,-6,19,-24,-22)
    receiver-=box(-2,2,-2,2,-25,-21)
    frame=box(-40,40,-19,19,-16,-13)-box(-36,36,-15,15,-17,-12)
    frame+=box(-39,39,15,18,-15,18)
    receiver+=box(-42,42,-22,22,-16,-12)-box(-40,40,-19,19,-17,-11)
    receiver+=box(-42,42,-22,22,-18,-16)-box(-38,38,-17,17,-19,-15)
    yoke=box(-40,40,-25,-22,-16,-13)
    for x in (-38.3,38.3):
        path=bore(1,-26,25,"y",(x,0,-14.5))
        receiver-=path
        frame-=path
        yoke+=tube(1,-23,22,"y",(x,0,-14.5))+tube(.69,21.9,23,"y",(x,0,-14.5))+tube(1,23,23.8,"y",(x,0,-14.5))
    clip=(housing(1.75,.69,22,23,"y",(38.3,0,-14.5))-box(38.3,41,21,24,-15,-14))
    witness=box(-6,6,-5,5,-11,-9)+box(-2,2,-2,2,-30,-10)
    witness-=box(-3,3,-3,3,-28.7,-27.4)-box(-1.35,1.35,-1.35,1.35,-29,-27)
    flag=box(-3,3,-3,3,-28.7,-27.4)-box(-1.35,1.35,-1.35,1.35,-29,-27)-box(0,4,-1,1,-29,-27)
    def arrange(mount,parts,support,stroke):
        return {"Receiver":receiver,"Module frame":frame+support+parts[mount],"Service yoke":yoke,"Yoke clip":clip,
                "Output witness":witness.translate((0,0,-stroke)),"Indicator clip":flag.translate((0,0,-stroke)),
                **{n:s for n,s in parts.items() if n!=mount}}
    def linear(q,spring):
        p=depressed(plunger(),q)
        if spring:p["Compression spring"]=coil(6.8,10-4*q).translate((0,0,2))
        mount=box(-8,8,8.8,16,-1,1)
        return arrange("Guide",p,mount,4*q)
    roll=barrel()
    def rocker(q):
        a=14*q
        parts={n:(turn(s,a) if n=="Moving leaf" else s).rotate((-90,0,0)).translate((-17,-11,-7)) for n,s in roll.items()}
        support=box(-33,-27,7,16,-9,-5)
        stroke=17*sin(radians(a))+2*cos(radians(a))-2
        return arrange("Fixed leaf",parts,support,stroke)
    side=right_angle()
    def elbow(q):
        solids=side.travels[-1].pose(q/2)
        p={n:s.rotate((0,90,0)).translate((12.5,0,14)) for n,s in solids.items()}
        support=box(12.5,14.5,8.8,16,9,16)
        return arrange("Guide",p,support,4*q)
    e=Pattern("A03","Interchangeable actuator panel",linear(0,False),"Compare four input cartridges against one guided mechanical witness.",
        "Lower a cartridge into the receiver rebate. Feed the twin service pins from the front through both flange rails, then clip the right tip.",
        "Press or rock the input and watch the square flag below the frame. Reset the witness by hand or orient the fixture so gravity keeps the flag in contact.",
        "The rebate locates the cartridge and the clipped service yoke blocks lift. The receiver guides the indicator and its lower shoulder prevents pull-through.",
        "Keep the indicator channel clear. Spring cartridges require the designated external coils. Inspect each module in isolation.",
        section=(1,0),dependencies=("G04-001","G04-002","G02-001","G04-009","G13-014"),
        dimensions={"flange_mm":[80,38,3],"linear_stroke_mm":4,"rocker_rotation_deg":14})
    e.insert("Output witness",(0,0,25),("Receiver",))
    e.insert("Indicator clip",(-10,0,0),("Output witness",),flex=(("Indicator clip","Output witness"),))
    e.insert("Module frame",(0,0,27),("Receiver",))
    e.insert("Service yoke",(0,-50,0),("Receiver","Module frame"))
    e.insert("Yoke clip",(-7,0,0),("Service yoke",),flex=(("Yoke clip","Service yoke"),))
    e.probe("Yoke captures cartridge flange",e.parts["Module frame"].translate((0,0,1)),yoke)
    for title,fn in [("Plain plunger",lambda q:linear(q,False)),("Coil-return plunger",lambda q:linear(q,True)),("Pivot lever",rocker),("Right-angle input",elbow)]:
        e.variants[title]=fn(0)
        e.travel(title+" drives flag",lambda t,f=fn:f(triangle(t)),samples=25)
    e.hardware=("Compression spring","Return coil")
    e.unresolved="The flag follows the input under gravity or manual bias. Verify spring return, pin and clip handling, and actual cartridge exchange."
    return e

def board():
    selected={e.id:e for e in features()}
    specs=[("Round roof","G13-010",True),("Peaked roof","G13-010",False),("Flat seat","G13-003",False),("Conical seat","G13-004",False),
           ("Blind floor","G13-002",False),("Trapped nut","G13-007",False),("Shielded button","G13-013",False),("Captured disc","G13-009",False)]
    p={};hardware=[];helpers={}
    for i,(label,pid,round_roof) in enumerate(specs):
        ref=selected[pid];parts=ref.variants["Round horizontal control"] if round_roof else ref.parts
        shift=((i%4-1.5)*36,(i//4-.5)*40,0)
        for n,s in parts.items():
            name=label+" - "+n
            p[name]=s.translate(shift)
            if n in ref.hardware:hardware.append(name)
        if "Cutter" in ref.tools:
            cut=horizontal(False)[1] if round_roof else ref.tools["Cutter"]
            helpers[label+" cutter"]=cut.translate(shift)
    e=Pattern("A04","Engineering feature test board",p,"Compare eight separate coupons with their mating envelopes in the intended print orientation.",
      "Select one coupon by label. Feed its gauge along its bore or pocket entry and inspect the seating surface in section.",
      "Withdraw the removable proxy along the original access direction.","Shoulders locate hardware. Pocket roofs trap side-loaded elements.",
      "Print horizontal bores on their feet. Keep head seats, closed floors and access wells facing up. The disk and nut require actual hardware.",
      hardware=tuple(hardware),tools=helpers,dependencies=tuple(dict.fromkeys(p for _,p,_ in specs)),section=(1,-20))
    e.unresolved="Separate digital comparison coupons. Fit-dependent models require target-specific inputs before print release."
    return e

def all_patterns():return [chest(),actuator_panel(),board()]

