from common import *
from pilots import plunger,depressed,basic_button
from cutouts import guarded_guide
from hinges import barrel

def coil(radius,height,wire=.52,turns=3):
    # Closed triangulated tube swept around a helix. Both ends have planar caps.
    centres=[];verts=[];faces=[];sides=10;count=turns*28+1
    for i in range(count):
        t=i/(count-1);a=2*pi*turns*t
        radial=np.array([cos(a),sin(a),0.])
        tangent=np.array([-2*pi*turns*radius*sin(a),2*pi*turns*radius*cos(a),height-2*wire])
        tangent/=np.linalg.norm(tangent)
        side=np.cross(tangent,radial)
        centre=radius*radial+[0,0,wire+(height-2*wire)*t]
        for j in range(sides):
            b=2*pi*j/sides
            verts.append(centre+wire*(cos(b)*radial+sin(b)*side))
        if i:
            for j in range(sides):
                u=(i-1)*sides+j;v=(i-1)*sides+(j+1)%sides
                faces.extend([(u,v,u+sides),(v,v+sides,u+sides)])
    for j in range(1,sides-1):
        faces.append((0,j+1,j))
        last=(count-1)*sides;faces.append((last,last+j,last+j+1))
    return M(mf.Mesh(np.array(verts,"f"),np.array(faces,"I")))

def spring_button():
    p=plunger()
    def state(q):
        return {**depressed(p,q),"Compression spring":coil(6.8,10-4*q).translate((0,0,2))}
    e=Pattern("G04-002","Spring-return push button",state(0),"Reset a guided plunger after a momentary press.",
        "Place the coil around the guide, insert the stem from above and fit the lower clip.",
        "Press to the mechanical stop, then allow spring recovery. Remove the clip for service.",
        "The flange and clip limit motion. A separate compression spring provides return.",
        "Use the selected spring's real free and solid lengths and verify return force.",hardware=("Compression spring",),
        dependencies=("G04-001",),section=(1,0),dimensions={"stroke_mm":4,"spring_space_mm":[6,10]})
    e.insert("Plunger",(0,0,18),("Guide","Compression spring"))
    return e.travel("Compression and return",lambda t:state(triangle(t)))

def flex_button():
    base=box(-19,-14,-8,8,0,13)+box(-19,10,-8,8,0,2)
    # A stopped travel under the integral pad prevents unlimited bending.
    base+=box(0,5,-4,4,1,7)
    arm=box(-15,4,-3,3,10,11.5)+box(-2,7,-5,5,10,14)+box(0,3,-2,2,9,11)
    def posed(q):
        bent=arm.refine(5).warp(lambda v:(v[0],v[1],v[2]-2*q*min(1,max(0,(v[0]+14)/14))**2))
        return {"Flexure frame":base+bent}
    e=Pattern("G04-003","Integral flexure button",posed(0),"Press a panel pad to move an integral output nose.",
        "Print the frame and flexure together; leave the space under the beam clear.","Release the pad for elastic return.",
        "The pad is rooted in the frame. A pedestal bounds travel at 2 mm.",
        "Choose orientation for continuous material at the root and test recovery and fatigue.",section=(1,0))
    return e.travel("Illustrative pad deflection",lambda t:posed(triangle(t)))

def lever(i):
    p=barrel()
    fixed=p["Fixed leaf"];moving=p["Moving leaf"]
    moving-=box(10,18,-3,3,15,23)
    # The actuator pad and short output on opposite sides share the central knuckle.
    moving+=box(11,21,-4,4,8.2,14)
    if i==4:moving+=box(-15,-3.9,-2,2,8.2,14)
    else:moving+=box(3.5,7,0,11,8.2,14)
    # Remove central stock from the fixed spine for the second pad; carry it outboard instead.
    if i==4:
        fixed-=box(-18,-5,-3,3,7.335,14.665)
        fixed+=box(-17,-14,-9,0,0,7)+box(-17,-14,-9,0,15,22)+box(-17,-14,-9,-7,0,22)
    # Stop blocks contact the moving pad corners at the specified end rotations.
    angles=(-12,12) if i==4 else (0,18)
    contact=box(14,18,-2,2,13,15)
    moving+=contact
    tower=box(13,19,-10,10,16.5,19)+box(12,19,-10,-7,16,23)+box(-16,17,-10,-7,22,24)+box(-16,-13,-9,0,19,24)
    for a,sgn in zip(angles,(-1,1)):
        # Stop posts terminate on leading pad faces.
        post=box(16,18,4 if sgn>0 else -6,6 if sgn>0 else -4,8.4,18)
        tower+=turn(post,a)
    fixed+=tower
    p.update({"Fixed leaf":fixed,"Moving leaf":moving})
    title="Two-sided rocker" if i==4 else "Pivot lever actuator"
    e=Pattern(f"G04-{i:03}",title,p,"Drive an output with a finger pad on a captured pivot.",
        "Interleave the pivot, insert the headed pin and snap on its clip.","Rock back by hand; remove the clip and pin to service.",
        "A captured Z pivot controls motion; end faces limit the pad travel.","Check fingertip clearance, pin support and the output sweep.",
        dependencies=("G02-001",),section=(2,10),dimensions={"angle_limits_deg":angles})
    e.insert("Headed pin",(0,0,30),("Fixed leaf","Moving leaf"))
    return e.travel("Pad and output sweep",lambda t:{**p,"Moving leaf":turn(moving,angles[0]+(angles[1]-angles[0])*triangle(t))},samples=29)

def thumbslide():
    # Through T guide, with one removable end cheek attached in the host product.
    from geometry import rail
    p=rail("T",stop=True)
    p["Rail"] = p["Rail"].trim_by_plane((0,0,-1),-14)+box(-6,6,-7,-3,4,11)
    p["Rail"]+=box(-3,3,-10,-6,6,9)
    cap=box(-9,9,-5,9,24,27)-box(-3,3,-5,1,23,28)
    p["End cheek"]=cap
    e=Pattern("G04-005","Sliding thumb actuator",p,"Deliver ten millimetres of short linear thumb travel.",
        "Slide the shortened T carrier down the open end and retain the end cheek in the host frame.",
        "Remove the cheek to service the carrier.","The T head retains transverse load. Lower floor and upper cheek terminate the stroke.",
        "Check the roof of the T channel, finger pad roots and external cheek fastening.",dependencies=("J03",),section=(2,7))
    e.insert("Rail",(0,0,30),("Receiver",))
    return e.travel("Traverse guide",lambda t:{**p,"Rail":p["Rail"].translate((0,0,10*triangle(t)))})
    
def rotary():
    frame=housing(6,3,0,7)+box(-12,-4,-3,3,0,7)
    spindle=tube(3,-3,8)+tube(9,7,10)
    for a in range(0,360,30):spindle+=turn(box(8,10,-1.1,1.1,7,10),a)
    spindle+=box(-2.2,2.2,-1.7,1.7,-9,-2)
    clip=housing(4.3,3,-1,0)-box(0,5,-2.6,2.6,-2,1)
    spindle-=housing(4,2.6,-1,0)
    clip=housing(4.3,2.6,-1,0)-box(0,5,-2,2,-2,1)
    p={"Bearing plate":frame,"Selector":spindle,"Snap ring":clip}
    e=Pattern("G04-007","Rotary thumbwheel selector",p,"Turn a retained shaft with a keyed output.",
        "Lower the keyed output through the journal before fitting the split ring.","Turn freely or remove the lower ring for service.",
        "Wheel shoulder and ring prevent axial walkout. The rectangular output transmits rotation.",
        "Inspect the ring groove and repeat angular motion with the actual load.",section=(1,0),dependencies=("G02-001",))
    e.insert("Selector",(0,0,20),("Bearing plate",))
    return e.travel("Turn keyed output",lambda t:{**p,**{n:turn(p[n],120*triangle(t)) for n in ("Selector","Snap ring")}})

def right_angle():
    p=plunger(True)
    # At plunger rest the diagonal x=z+15 bears on the follower. A downward input
    # of q pushes its complementary shoulder q mm toward +X.
    wedge=xz([(-1,-15),(0,-15),(6,-9),(6,-8.5),(-1,-8.5)],-2,2)
    key_profile=[(-1,-8.8),(1,-8.8),(1,-9.55),(1.6,-9.55),(1.6,-10.15),(-1.6,-10.15),(-1.6,-9.55),(-1,-9.55)]
    wedge=(wedge+box(-2,2,-3,3,-10.6,-9)).trim_by_plane((0,0,-1),9)-xz(key_profile,-4,4)
    p["Plunger"]+=xz(key_profile,-1.5,1.5)
    p["Wedge shoe"]=wedge
    follower=xz([(1,-14),(8,-14),(8,-11),(4,-11)],-2,2)+tube(1.3,7,23,"x",(0,0,-12.5))
    frame=p["Guide"]+box(13,17,-4,4,-17,-8)+box(13,17,-4,4,-10,1)+box(8,17,-4,4,0,2)
    frame-=bore(1.3,11,20,"x",(0,0,-12.5))
    p["Guide"]=frame;p["Output follower"]=follower
    def state(q):
        travel=4*q
        spring=coil(2.25,5-travel,.22,2).rotate((0,90,0)).translate((8+travel,0,-12.5))
        return {**depressed(p,q),"Wedge shoe":wedge.translate((0,0,-travel)),"Output follower":follower.translate((travel,0,0)),"Return coil":spring}
    e=Pattern("G04-009","Perpendicular motion actuator",state(0),"Turn a vertical button stroke into a horizontal output.",
        "Install the follower and return coil into the output bearing, then seat the keyed button and clip. Attach its wedge below the guide.",
        "The side coil returns the follower against the ramp; remove the wedge/clip for service.",
        "A 45-degree contact surface gives 1:1 nominal displacement. The guide carries side load.",
        "Test sliding friction, coil solid height and actual return force.",dependencies=("G04-001",),hardware=("Return coil",),section=(1,0))
    e.insert("Wedge shoe",(0,-12,0),("Plunger",))
    e.unresolved="The keyed shoe needs lateral capture in its surrounding housing. Verify follower preload, friction and return."
    e.travel("Ramp drives lateral output",lambda t:state(triangle(t)),samples=29)
    return e

def guarded():
    p=plunger();p["Guide"]=guarded_guide()[0]
    e=Pattern("G04-010","Guarded release button",p,"Recess a service control below an external contact plane.",
        "Feed the stem through the recessed bearing and snap the underside clip into its groove.",
        "Reach the cap through the finger recess, press and reset.","Rim stands 2 mm above the resting cap. Clip and guide define its travel.",
        "Check fingertip reach and actual accidental-contact susceptibility.",dependencies=("G04-001","G13-013"),section=(1,0))
    e.insert("Plunger",(0,0,20),("Guide",))
    e.probe("Retainer arrests outward travel",p["Clip"].translate((0,0,.5)),p["Guide"])
    e.probe("Cap stops on guide",p["Plunger"].translate((0,0,-4.5)),p["Guide"])
    return e.travel("Press below rim",lambda t:depressed(p,triangle(t)))

def all_patterns():
    from pushpush import cam_pattern
    return [basic_button(),spring_button(),flex_button(),lever(4),thumbslide(),lever(6),rotary(),cam_pattern("G04-008"),right_angle(),guarded()]

