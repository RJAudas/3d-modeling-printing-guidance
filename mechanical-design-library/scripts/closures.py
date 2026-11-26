from common import *
from pilots import bolt
from geometry import latch
from actuators import coil
from cutouts import magnet
from pushpush import cam_pattern

def rotary_cam():
    frame=box(-8,8,-9,9,0,4)-bore(2.5,-1,5)
    tongue=stadium((0,0),(12,0),2.4,-3,0)+tube(2.5,-1,7)+box(-7,7,-2,2,4,6)
    keeper=box(11,17,-4,4,0,3)+box(15,18,-4,4,-6,2)
    for a in (0,90):
        block=box(8,11,-4,-2.4,-3,1) if a==0 else box(8,11,2.4,4,-3,1)
        foot=box(7,11,-4,-2.4,0,2) if a==0 else box(7,11,2.4,4,0,2)
        frame+=turn(block+foot,a)
    p={"Bearing frame":frame,"Cam and handle":tongue,"Lid keeper":keeper}
    e=Pattern("G03-002","Quarter-turn cam latch",p,"Hold a panel with a rotating cross tongue.",
        "Assemble handle to the shaft through the frame; the tongue and handle shoulders flank the bearing.",
        "Turn the handle a quarter-turn before withdrawing the panel.","The tongue blocks movement of the keeper toward −Z. Stops limit shaft angle.",
        "Check shaft roots and the backed keeper. This version supplies no draw-in preload.",section=(1,0))
    # Handle and shaft have a keyed transverse assembly interface.
    upper=box(-7,7,-2,2,4,6)-box(-1.5,1.5,-1,1,3,7)
    shaft=stadium((0,0),(12,0),2.4,-3,0)+tube(2.5,-1,4)+box(-1.5,1.5,-1,1,3,8.3)
    pin=tube(.75,-2.8,3,"y",(0,0,6.75))+tube(1.15,2.8,3.8,"y",(0,0,6.75))
    shaft-=bore(.75,-3,3,"y",(0,0,6.75))
    p.pop("Cam and handle");p.update({"Shaft and tongue":shaft,"Keyed handle":upper,"Handle pin":pin})
    e.insert("Shaft and tongue",(0,0,-12),("Bearing frame",)).insert("Keyed handle",(0,0,8),("Shaft and tongue","Bearing frame"))
    e.insert("Handle pin",(0,8,0))
    e.travel("Quarter turn and return",lambda t:{**p,**{n:turn(p[n],90*triangle(t)) for n in ("Shaft and tongue","Keyed handle","Handle pin")}},samples=33)
    e.unresolved="Confirm cross-pin retention in the installed enclosure."
    e.probe("Transverse pin captures the handle",upper.translate((0,0,.8)),pin)
    return e.probe("Keeper meets locked tongue",keeper.translate((0,0,-1)),shaft)

def toggle():
    def centre(a):
        b=np.array((5*cos(radians(a)),5*sin(radians(a))))
        return b,np.array((b[0]-sqrt(25**2-b[1]**2),0.))
    aclose=-12
    frame=(tube(4,-3,0)+box(-9,3,-5,2,-3,0))-bore(1.35,-4,1)
    base_screw=tube(1.35,-3,.2)+tube(1.7,0,2)+tube(2.5,2,3)
    handle=stadium((0,0),(14,0),2.5,0,3)-bore(1.7,-1,4)
    handle-=bore(2.5,2,4)
    handle-=bore(1.35,-1,4,at=(5,0,0))
    link_screw=tube(1.35,0,3.2,at=(5,0,0))+tube(1.7,3,6,at=(5,0,0))+tube(2.5,6,7.5,at=(5,0,0))
    stop=turn(box(10,13,-4,-2.5,0,3),aclose)
    frame+=stop+turn(box(-1,13,-4,0,-2,0),aclose)
    frame-=bore(1.35,-4,1)
    def state(angle):
        b,c=centre(angle)
        keeper=box(-4,4,-4,4,0,3)+tube(1.7,2.8,6)+tube(2.5,6,7.4)
        link=stadium(b,c,2.8,3,6)-bore(1.7,2,7,at=(*b,0))-bore(1.7,2,7,at=(*c,0))
        link-=box(c[0]-1.85,c[0]+1.85,-4,0,2.5,6.5)
        return {"Base":frame,"Handle":turn(handle,angle),"Hook link":link,"Keeper":keeper.translate((*c,0)),
                "Base shoulder screw":base_screw,"Crank shoulder screw":turn(link_screw,angle)}
    e=Pattern("G03-004","Over-center draw latch",state(aclose),"Draw two members together and carry tension into an over-centre stop.",
      "Pin the handle to the base, engage the open hook with the keeper post, and lower the handle past dead centre.",
      "Lift through alignment, slacken the link and unhook it sideways.",
      "With the keeper pulled toward −X, the crank beyond centre drives into the lower stop.",
      "A rigid two-pin model establishes travel. Actual clamp preload requires a compliant load path.",section=(2,4.5),
      dimensions={"crank_mm":5,"link_mm":25,"angles_deg":[65,0,-12]},hardware=("Base shoulder screw","Crank shoulder screw"),
      unresolved="Shoulder screws are thread-envelope proxies. Specify mating threads and clamp compliance in the target before printing.")
    e.insert("Base shoulder screw",(0,0,12),("Base","Handle"))
    e.insert("Crank shoulder screw",(0,0,12),("Handle","Hook link"))
    e.travel("Draw past dead centre and reopen",lambda t:state(65-77*triangle(t)),samples=49,views=(0,.25,65/154,.5,1))
    e.probe("Over-centre stop",state(-14)["Handle"],frame)
    return e

def magcatch():
    f=magnet();p=dict(f.parts)
    p["Steel strike"]=tube(5,7,8.5)
    e=Pattern("G03-005","Magnetic catch",p,"Hold a removable panel against a concealed disc magnet.",
       f.installation+" Align the steel strike over the pocket roof.","Lift the strike against the magnetic attraction. Remove the edge shutter for hardware service.",
       "The roof retains the magnet. Attraction supplies panel retention.",
       "Check polarity, roof thickness, magnet seating and lift force with actual hardware.",hardware=("Magnet proxy","Steel strike"),dependencies=("G13-009",),section=(1,0))
    e.insert("Magnet proxy",(0,-18,0),("Carrier",))
    return e.travel("Lift and reseat strike",lambda t:{**p,"Steel strike":p["Steel strike"].translate((0,0,7*triangle(t)))})

def squeeze():
    def state(q,lift=0):
        def half(sign):
            beam=hook(6*q,True).translate((11,0,0))
            keep=latch()["Keeper"].translate((11,0,lift))
            if sign<0:return beam.mirror((1,0,0)),keep.mirror((1,0,0))
            return beam,keep
        a,b=half(1);c,d=half(-1)
        pad_limit=11-2.8-6*(12.4/13)**2
        body=box(-14,14,-4,4,-3,0)+a+c+box(-pad_limit,pad_limit,-2,2,-1,12.4)
        lid=b+d+box(-17,17,4,6,7+lift,12+lift)
        return {"Squeeze clip":body,"Receiver bridge":lid}
    e=Pattern("G03-006","Squeeze-release catch",state(0),"Release a lid only when opposed catches are squeezed.",
       "Push the receiver over both outward hooks until the retaining shoulders seat.",
       "Pinch the two pads inward, lift the receiver, then release.",
       "Both shoulders oppose lift. The two finger pads bottom against the central post at full squeeze.",
       "Check flexure-root load paths, pinch access and simultaneous recovery.",section=(1,0))
    e.insert("Receiver bridge",(0,0,18),flex=(("Squeeze clip","Receiver bridge"),))
    e.travel("Squeeze both hooks",lambda t:state(t))
    e.travel("Lift while held",lambda t:state(1,18*t))
    return e.probe("Resting shoulders catch",e.parts["Receiver bridge"].translate((0,0,1)),e.parts["Squeeze clip"])

def flex_release(q):
    # A guided tongue follows the hook shoulder. An integral leaf returns the
    # external pad; the relief window preserves the structural keeper ledge.
    stroke=4*q
    clip=box(-8,3,-5,5,-3,0)+hook().refine(4).warp(lambda v:(v[0]-stroke*min(1,max(0,v[2]/9))**2,v[1],v[2]))
    wall=latch()["Keeper"]-box(2,8,-2.1,2.1,9.25,11.8)
    support=box(4,13,-17,-14,9.25,12)+box(4,6,-16,-3,9.3,12)
    # Outer cheeks form a finger recess and an independent rearward stroke stop.
    guard=box(5,15,-5,-3.4,8,13)+box(5,15,3.4,5,8,13)
    pad=box(11,13,-3,3,9.3,11.5)+box(3.5,12,-1.9,1.9,9.3,11.5)
    beam=box(11,12.4,-15,-2.6,9.3,11.5).refine(4).warp(lambda v:(v[0]-stroke*min(1,max(0,(v[1]+14)/11))**2,v[1],v[2]))
    stop=box(6,7,-3.4,-2.1,9.3,11.5)
    return {"Fixed hook":clip,"Button keeper":wall+support+guard+stop+beam+pad.translate((-stroke,0,0))}
    
def push_latch():
    p=flex_release(0)
    e=Pattern("G03-008","Push-button release latch",p,"Click a cover shut and press a recessed button to release it.",
       "Install the guided integral pad with its keeper. Lower the keeper over the hook ramp to seat the ledge.",
       "Press the pad inward to retract the shoulder, lift the keeper, then let both printed flexures recover.",
       "A backed hook arrests lift. The guard cheeks flank the control; the inner stop limits inward travel.",
       "Test the pad beam and hook separately before evaluating the assembled return and release effort.",
       dependencies=("J14","G04-003","G13-013"),section=(1,0),dimensions={"button_stroke_mm":4,"nominal_hook_overlap_mm":2})
    e.insert("Button keeper",(0,0,19),flex=(("Button keeper","Fixed hook"),))
    e.travel("Press to clear shoulder",lambda t:flex_release(t))
    def lift(t):
        s=flex_release(1)
        return {**s,"Button keeper":s["Button keeper"].translate((0,0,18*t))}
    e.travel("Withdraw while released",lift)
    return e.probe("Locked shoulder blocks lift",p["Button keeper"].translate((0,0,.75)),p["Fixed hook"])

def slam():
    body=box(-17,-4,-4,4,3,11)-box(-18,-3,-2.5,2.5,5,9.5)
    nose=xz([(-10,5),(4,5),(4,5.5),(0,9.5),(-10,9.5)],-2.5,2.5)+tube(1.1,-23,-9,"x",(0,0,7))
    seat=box(-20,-18,-4,4,3,11)-bore(1.1,-21,-17,"x",(0,0,7))
    body+=seat+box(-20,-13,-4,-2.8,3,5)
    keeper=box(.5,8,-3,3,2,5)+box(6,8,-3,3,2,12)
    def state(d,q):
        spring=coil(1.7,8-q,.28,3).rotate((0,90,0)).translate((-18,0,7))
        return {"Guide":body,"Ramped bolt":nose.translate((-q,0,0)),"Keeper":keeper.translate((0,0,d)),"Return spring":spring}
    def cam(d):
        if d<=0 or d>=7.5:return 0
        return max(0,min(3.5,9.5-(2+d)-.5))
    e=Pattern("G03-009","Push-to-close slam latch",state(0,0),"Close a lid against a spring-loaded rigid bolt.",
       "Feed the bolt and return coil into the guide, fit its rear seat, then lower the keeper onto the ramp.",
       "Pull the rear stem to retract the nose before lifting the keeper.",
       "The ramp retracts on closure. A separate lower shoulder blocks lift after spring return.",
       "Select a real compression spring and check seating, guide friction and re-engagement.",hardware=("Return spring",),section=(1,0))
    e.travel("Close on bolt ramp",lambda t:state(10*(1-t),cam(10*(1-t))),kind="assembly",samples=51)
    e.travel("Pull then lift",lambda t:state(12*max(0,2*t-1),4*min(1,2*t)))
    return e.probe("Keeper cannot lift at rest",keeper.translate((0,0,1)),nose)

def wedgekey():
    key=prism([(-10,-2),(10,-2),(10,1),(-10,3)],0,3)
    key+=box(-14,-9,-3,3,0,3)
    # Open channel in a split mounting shoe, backed by a lid keeper.
    base=box(-11,-2,-5,5,-2,6)-box(-13,0,-3,3.2,0,3)
    keeper=box(0,10,-5,5,-2,6)-key
    # Retracted key remains trapped by the mounted guide and a removable tail pin.
    tail=box(-36,-12,-3,3,0,3)
    slot=stadium((-33,0),(-21,0),1, -.1,3.1)
    key+=tail-slot
    gate=tube(1,-2,5,at=(-33,0,0))+tube(2,5,6,at=(-33,0,0))
    base+=box(-36,-9,-5,5,-2,5)-box(-37,-8,-3,3,0,3)
    base-=bore(1,-3,6,at=(-33,0,0))
    lock=tube(.85,-5,5,"y",(-8,0,1.5))+tube(1.5,5,6.3,"y",(-8,0,1.5))
    cross=bore(.85,-7,7,"y",(-8,0,1.5))
    base-=cross;key-=cross
    e=Pattern("G03-012","Captive wedge key",{"Guide":base,"Seam keeper":keeper,"Wedge key":key,"Gate pin":gate,"Locking pin":lock},
       "Lock two pre-positioned panels across a seam.","Bring the two shoes together, drive the key along +X and insert the transverse locking pin.",
       "Pull the locking pin, then retract the key 12 mm to clear the seam. Remove the gate pin only for service.",
       "The cross pin blocks back-out. A separate pin through the elongated tail slot keeps the retracted key captive.",
       "Check the narrow key section and extraction access at the stop.",dependencies=("J19",),section=(1,0))
    e.parts["Guide"]-=key
    e.insert("Wedge key",(-24,0,0),("Guide","Seam keeper")).insert("Gate pin",(0,0,12))
    e.insert("Locking pin",(0,12,0))
    e.travel("Retract and reseat",lambda t:{**e.parts,"Locking pin":lock.translate((0,12,0)),"Wedge key":key.translate((-12*triangle(t),0,0))})
    e.probe("Locking pin blocks reverse travel",key.translate((-1,0,0)),lock)
    e.probe("Tail slot stops withdrawal",key.translate((-13,0,0)),gate)
    return e.probe("Key blocks lid lift",keeper.translate((0,0,1)),e.parts["Wedge key"])

def all_patterns():
    return [bolt(),rotary_cam(),alias("G03-003","Releasable snap hook","J14"),toggle(),magcatch(),squeeze(),
            alias("G03-007","Bayonet closure","J10"),push_latch(),slam(),cam_pattern("G03-010"),
            alias("G03-011","Detent catch","J09"),wedgekey()]

