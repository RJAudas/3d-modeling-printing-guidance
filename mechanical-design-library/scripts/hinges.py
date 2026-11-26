from common import *

def barrel(count=3,length=22,axis_radius=2.3):
    step=length/count
    leaves=[]
    for side in (0,1):
        direction=-1 if side==0 else 1
        leaf=box(5.4,17,-2,2,0,length)
        for k in range(side,count,2):
            lo,hi=k*step,(k+1)*step
            knuckle=housing(4.5,axis_radius,lo,hi)
            leaf+=knuckle+box(3.7,6,-2,2,lo,hi)
        leaves.append(leaf if direction>0 else leaf.mirror((1,0,0)))
    pin=tube(axis_radius,-2.4,length)+tube(3.6,length,length+2)+tube(1.6,-3.6,-2.4)+tube(axis_radius,-4.7,-3.6)
    clip=housing(3.5,1.6,-3.6,-2.4)-box(0,5,-1.25,1.25,-4,-2)
    return {"Fixed leaf":leaves[0],"Moving leaf":leaves[1],"Headed pin":pin,"Removable clip":clip}

def pivot_cycle(p,angle=85):
    return lambda t:{**p,"Moving leaf":turn(p["Moving leaf"],angle*triangle(t))}

def basic(i,count=3,length=22):
    p=barrel(count,length)
    title="Barrel and knuckle hinge" if i==1 else "Continuous piano hinge"
    e=Pattern(f"G02-{i:03}",title,p,"Hang a serviceable lid with distributed bearing surfaces.",
        "Interleave both leaves at the shared Z axis, feed the headed pin from above, then push the split clip into its lower groove.",
        "Remove the split clip sideways, lift the pin and separate the leaves.",
        "Alternating knuckles carry transverse loads. The head and clip oppose axial escape.",
        "Orient the leaves for strong roots. Long pins require straightness and end access through the full hinge.",
        section=(1,0),dimensions={"knuckles":count,"length_mm":length,"pin_radius_mm":2.3,"sweep_deg":85})
    e.insert("Headed pin",(0,0,length+7),("Fixed leaf","Moving leaf"))
    e.insert("Removable clip",(-9,0,0),flex=(("Removable clip","Headed pin"),))
    e.travel("Swing and return",pivot_cycle(p),samples=41)
    e.probe("Head prevents downward escape",p["Headed pin"].translate((0,0,-1)),p["Fixed leaf"])
    e.probe("Groove shoulder meets clip",p["Headed pin"].translate((0,0,1)),p["Removable clip"])
    return e

def lift_off():
    fixed=box(-14,0,-3,3,-3,0)+tube(4,-3,0)+tube(2.5,0,13)
    leaf=housing(5,2.5,0,11)+box(4,17,-2,2,0,11)
    p={"Post leaf":fixed,"Socket leaf":leaf}
    e=Pattern("G02-003","Lift-off hinge",p,"Remove a door by lifting it along the axis.",
        "Lower the socket onto the integral post until the shoulder seats.","Lift beyond the post tip, then move sideways.",
        "The post restrains lateral translation. Upward axial travel remains available.","Check socket backing and the space needed above the post.",section=(1,0))
    e.insert("Socket leaf",(0,0,18)).travel("Rotate on seated shoulder",lambda t:{**p,"Socket leaf":turn(leaf,110*triangle(t))})
    return e.probe("Shoulder stops descent",leaf.translate((0,0,-1)),fixed)

def offset_hinge():
    # Hinge axis along Y, behind the rear edge and above the lid underside.
    f,m=joints.hinge_parts()
    f=f.mirror((1,0,0)); m=m.mirror((1,0,0))
    bracket=box(9,14,-5,5,-12,-.7)+box(-30,14,-7,7,-14,-11)
    hull=xz([(-34,-3),(-10,-3),(-10,.5),(-22,3.8),(-34,2)],-8,8)
    p={"Frame bracket":f+bracket,"Arched lid":m+hull}
    e=Pattern("G02-005","Concealed offset pivot",p,"Clear a thick rear lip while hiding the bearing inside a lid.",
        "Press the lid pivot into the internal C carrier before enclosing its sides.","Open the lid and spread the accessible throat.",
        "The offset pivot has one rotational degree of freedom. End cheeks limit axial drift.",
        "Inspect the rear edge and finger pinch area early in the opening sweep.",dependencies=("J13",),section=(1,0))
    e.insert("Arched lid",(0,0,18),flex=(("Arched lid","Frame bracket"),))
    e.travel("Rear-edge sweep",lambda t:{**p,"Arched lid":swing(p["Arched lid"],90*triangle(t))},samples=49)
    return e

def living():
    profile=[(-20,0),(-5,0),(-3,.85),(3,.85),(5,0),(20,0),(20,3),(5,3),(3,1.55),(-3,1.55),(-5,3),(-20,3)]
    part=xz(profile,-5,5)
    def pose(t):
        # Bend the neutral axis across the web, rotate the rigid outer leaf around its end tangent.
        angle=radians(50*triangle(t))
        if angle<1e-8:return {"Web and leaves":part}
        def bend(v):
            x,y,z=v
            if x < -3:return v
            a=angle*min(1,(x+3)/6)
            R=6/angle
            u=max(0,x-3)
            return (-3+R*sin(a)+u*cos(a)-(z-1.2)*sin(a),y,1.2+R*(1-cos(a))+u*sin(a)+(z-1.2)*cos(a))
        return {"Web and leaves":part.refine(5).warp(bend)}
    e=Pattern("G02-006","Living hinge",{"Web and leaves":part},"Fold a one-piece cover for occasional opening.",
        "Print the two leaves and connecting web together.","Flex back to rest. The ligament is integral.",
        "Continuity across the web holds the leaves together.","Orient paths across the web and test the actual material, transition and cycle use.",
        section=(1,0),dimensions={"web_span_mm":6,"web_section_mm":.7})
    return e.travel("Illustrative web curvature",pose)

def friction():
    p=barrel()
    # Split the moving knuckle opposite its root, provide two compression ears and a screw passage.
    leaf=p["Moving leaf"]-box(-7,0,-.65,.65,7.3,14.7)
    for a,b in [(-3,-.65),(.65,3)]:leaf+=box(-9,-3,a,b,8.2,13.8)
    axle=(-6.5,0,11)
    leaf-=bore(1.5,-6,6,"y",axle)
    screw=tube(1.5,-4,4,"y",axle)+tube(2.5,3,4.5,"y",axle)
    nut=M.cylinder(2,2.8,2.8,6).rotate((-90,0,0)).translate((-6.5,-5,11))-bore(1.5,-6,-2,"y",axle)
    # Give the ears a free angular sweep by shortening the stationary spine near the centre.
    p["Fixed leaf"]-=box(-11,-4,-5,5,7.34,14.66)
    p.update({"Moving leaf":leaf,"Clamp screw":screw,"Clamp nut":nut})
    e=Pattern("G02-007","Adjustable friction hinge",p,"Set bearing drag with a split clamp.",
        "Assemble the barrel pin and clip. Put the screw and nut through the split clamp ears.","Back off the clamp before withdrawing the pin.",
        "Axial capture comes from the pin and clip. Screw preload controls drag.","Hardware is a dimensional proxy. Check housing flex, torque and holding angle on the actual parts.",
        hardware=("Clamp screw","Clamp nut"),dependencies=("G02-001",),section=(2,11))
    e.insert("Clamp screw",(0,12,0),("Moving leaf",))
    return e.travel("Swing clamped leaf",lambda t:{**p,**{n:turn(p[n],25*triangle(t)) for n in ("Moving leaf","Clamp screw","Clamp nut")}})

def indexed():
    p=barrel()
    # A toothed annular sector is carried below the leaf; the finger is fixed to the frame.
    z=-6
    disk=tube(11,z-2,z)-bore(4,z-3,z+1)
    for a in range(0,91,30):
        disk-=tube(1.8,z-3,z+1,at=(11*cos(radians(a)),11*sin(radians(a)),0))
    p["Moving leaf"]+=disk+box(5.7,8,-1.5,1.5,z-1,1)
    beam=box(11,13,-12,0,z-2,z)+tube(1.55,z-2,z,at=(11,0,0))
    # Attach via a bypass around the sector, clear of the moving leaf's height.
    arm=box(-12,13,-15,-12,z-2,z)+box(-13,-11,-14,.5,z-2,z)+box(-14,-11,-1,1,z-2,.5)
    p["Fixed leaf"]+=arm+beam
    e=Pattern("G02-008","Indexed detent hinge",p,"Index a lid at successive angles.",
        "Assemble the pivot with the sector under the frame finger, then install the pin and clip.","Rotate to cam the flexible tip out of each pocket.",
        "The detent resists rotation at 30 degree intervals. Pin shoulders retain the hinge.","Test the finger root, wear, backlash and indexing torque.",dependencies=("G02-001","J09"),section=(2,-7))
    e.insert("Headed pin",(0,0,30),("Fixed leaf","Moving leaf"))
    return e.travel("Index across three pockets",pivot_cycle(p,-90),compliant=(("Fixed leaf","Moving leaf"),),samples=61,views=(0,1/6,1/3,.5,1))

def stops():
    p=barrel()
    tab=box(6,10,-1.2,1.2,-5,-2)
    p["Moving leaf"]+=tab+box(6,8,-1,1,-4,1)
    stops=[box(5.5,10,-3,-1.2,-5,-2),turn(box(5.5,10,1.2,3,-5,-2),75)]
    base=tube(12,-8,-6)-bore(4,-9,-5)
    for s in stops:base+=s+ s.translate((0,0,-2))
    p["Fixed leaf"]+=base+box(-10,-7,-1,1,-7,1)
    e=Pattern("G02-010","Stop-limited pivot",p,"Bound a lid's opening at two hard structural stops.",
        "Interleave the leaves with the tongue between the stop blocks. Fit the pin and clip.","Remove the clip and pin to separate.",
        "Broad blocks intercept the tongue at zero and 75 degrees.","Inspect tongue contact width and backing before applying load.",dependencies=("G02-001",),section=(2,-3))
    e.insert("Headed pin",(0,0,30),("Fixed leaf","Moving leaf"))
    e.travel("Between hard stops",pivot_cycle(p,75),samples=39)
    for a in (-2,77):e.probe(f"Stop at {a} degrees",turn(p["Moving leaf"],a),p["Fixed leaf"])
    return e

def double():
    fixed=box(-17,0,-3,3,-4,-1)+tube(4,-4,-1)+tube(2.3,-1,6)+tube(3.6,5,7)
    fixed+=box(-12,26,-2,11,-6,-3.8)+box(23,27,8,12,-5,12)
    link=stadium((0,0),(16,0),4,-1,5)-bore(2.3,-2,8)
    # Open the first journal radially for snap installation behind the end head.
    link-=box(-6,0,-1.7,1.7,-2,6)
    link+=tube(2.3,4.5,12,at=(16,0,0))+tube(3.6,11,13,at=(16,0,0))
    leaf=housing(4,2.3,5,11,at=(16,0,0))+box(19.3,34,-2,2,5,11)
    leaf-=box(10,16,-1.7,1.7,4,12)
    p={"Frame":fixed,"Intermediate link":link,"Lid leaf":leaf}
    def cycle(t):
        u=triangle(t); a=-60*min(1,u*2); b=105*max(0,u*2-1)
        return {**p,"Intermediate link":turn(link,a),"Lid leaf":turn(turn(leaf,b,pivot=(16,0,0)),a)}
    e=Pattern("G02-011","Double-pivot hinge",p,"Move a lid outward around an obstructing rim before folding it back.",
        "Snap the two open sockets radially over their independent headed posts.","Spread each socket and withdraw in reverse.",
        "Two independent Z axes remain free. The illustrated sequence is one operator-selected path.",
        "Check both throat strains and the intermediate link roots.",dependencies=("J13",),section=(1,0))
    e.insert("Lid leaf",(12,0,0),("Intermediate link",),flex=(("Lid leaf","Intermediate link"),))
    e.probe("Folding the lid first hits the rim",turn(leaf,45,pivot=(16,0,0)),fixed)
    return e.travel("First axis then second axis",cycle,samples=49,views=(0,.25,.5,.75,1))

def all_patterns():
    p=barrel()
    del p["Removable clip"]
    p["Headed pin"]=tube(2.3,-1,23)+tube(4,-2,0)+tube(4,22,24)
    pip=Pattern("G02-009","Print-in-place captive hinge",p,"Print a trapped pivot in the assembly pose.",
        "Co-print leaves and double-headed pin. Inspect separability and trapped bridging before use.",
        "The heads permanently capture the pin.","Both pin shoulders limit axial escape.",
        "Manufacturing separation inputs and fusion behaviour are unresolved. Nominal bearing boundaries are inspection geometry.",
        dependencies=("G02-001",),section=(1,0),unresolved="Print-in-place separation gaps and physical breakaway are unresolved.")
    pip.travel("Intended post-release swing",pivot_cycle(p))
    for sign in (-1,1):pip.probe("Head captures pin "+str(sign),p["Headed pin"].translate((0,0,sign)),p["Fixed leaf"])
    return [basic(1),alias("G02-002","Pinless snap-fit hinge","J13"),lift_off(),basic(4,9,72),offset_hinge(),living(),friction(),indexed(),pip,stops(),double()]

