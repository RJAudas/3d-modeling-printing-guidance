from phase2_common import *

def cycle(t):
    """Lift, advance one pitch, lower."""
    return (min(1,3*t,3*(1-t)), float(np.clip(3*t-1,0,1)))

def follow_flank(moving, pawl_at):
    # Follow the first clear pivot angle against the evaluated tooth, with human bias.
    if (moving^pawl_at(0)).volume()<1e-8:return pawl_at(0)
    low,high=0.,1.
    assert (moving^pawl_at(high)).volume()<1e-8
    for _ in range(16):
        mid=(low+high)/2
        if (moving^pawl_at(mid)).volume()>1e-8:low=mid
        else:high=mid
    return pawl_at(high)

def linear():
    points=[(-18,0),(18,0),(18,3)]
    for end in range(18,-18,-6):points.extend([(end,6),(end-6,3)])
    rack=xz(points,-3,3)
    pivot=(-5,0,10)
    pawl=xz([(0,3),(1.25,4.2),(1.25,7),(-4.3,11.1),(-6.3,9.6),(0,6.2)],-2,2)
    pawl=(pawl+tube(1.8,-2,2,"y",pivot))-bore(1,-3,3,"y",pivot)
    stand=box(-7,-3,3.6,5.6,0,10)+tube(1,-2.4,5.5,"y",pivot)
    p={"Rack":rack,"Pivoted pawl":pawl,"Pivot stand":stand}
    e=study("G07-001","Linear ratchet and pawl",p,"Advance a toothed strip and block reverse travel with an engaged pawl.",
        "Slide the pawl onto the stand pin along Y. Lift its tip by hand, advance the rack one pitch, then lower it.",
        "The steep flank blocks reverse travel while the pawl is held down. The exposed pin permits axial removal.",
        "Print the toothed strip and pawl on their broad sides. Inspect the tooth corner and pivot bore.",
        terms="only let a slider go one way | sawtooth rack",dims={"pitch_mm":6,"tooth_rise_mm":3,"pivot_radius_mm":1},fit="pivot_fit_unresolved")
    e.insert("Pivoted pawl",(0,-10,0),("Pivot stand",))
    def pose(t):
        lift,advance=cycle(t)
        return {**p,"Rack":rack.translate((-6*advance,0,0)),"Pivoted pawl":swing(pawl,-43*lift,pivot,(0,1,0))}
    e.travel("Lift, advance, engage",pose,samples=37,views=(0,.5,1))
    def forward(t):
        strip=rack.translate((-6*t,0,0))
        return {**p,"Rack":strip,"Pivoted pawl":follow_flank(strip,lambda u:swing(pawl,-43*u,pivot,(0,1,0)))}
    e.travel("Follow tooth under manual bias",forward,samples=37,views=(0,.5,1))
    return e.probe("Reverse flank with pawl engaged",rack.translate((.45,0,0)),pawl)

def rotary():
    pitch=2*pi/12
    points=[]
    for i in range(12):
        a=i*pitch
        for u in np.linspace(0,1,9):points.append(((8+3*u)*cos(a+pitch*u),(8+3*u)*sin(a+pitch*u)))
    wheel=prism(points,2,5)-bore(2,1,6)
    pin=(13,-5)
    mount=bar((0,0),pin,3,0,2)+tube(2,1,6)+tube(1.2,1,6,at=(*pin,0))
    pawl=prism([(8,0),(11.45,0),(12.2,-5.6),(14.5,-5.5),(12.65,1.4),(9.4,1)],2,5)
    pawl=(pawl+tube(2.2,2,5,at=(*pin,0)))-bore(1.2,1,6,at=(*pin,0))
    p={"Pivot plate":mount,"Ratchet wheel":wheel,"Pawl":pawl}
    e=study("G07-002","Rotary ratchet and pawl",p,"Advance a wheel one tooth and block reverse rotation at the steep flank.",
        "Drop the wheel and pawl onto their posts. Swing the pawl clear, turn the wheel one pitch and return the pawl.",
        "The pawl must be engaged manually. The open top permits lift-off; no return spring is fitted.",
        "Print broad faces down. Inspect the tip, tooth flanks and post roots.",terms="one-way wheel | manual indexing pawl",
        dims={"teeth":12,"pitch_degrees":30,"wheel_thickness_mm":3},fit="pivot_fit_unresolved",deps=("G02-001",),section=(2,3))
    e.insert("Ratchet wheel",(0,0,9),("Pivot plate",));e.insert("Pawl",(0,0,9),("Pivot plate","Ratchet wheel"))
    def pose(t):
        lift,advance=cycle(t)
        return {**p,"Ratchet wheel":turn(wheel,-30*advance),"Pawl":turn(pawl,-55*lift,pivot=(*pin,0))}
    e.travel("Lift, index, engage",pose,samples=49,views=(0,.5,1))
    def forward(t):
        disk=turn(wheel,-30*t)
        return {**p,"Ratchet wheel":disk,"Pawl":follow_flank(disk,lambda u:turn(pawl,-55*u,pivot=(*pin,0)))}
    e.travel("Follow tooth under manual bias",forward,samples=49,views=(0,.5,1))
    return e.probe("Blocked reverse rotation",turn(wheel,3),pawl)

def detent(rotary=False):
    if rotary:
        track=tube(12,0,4)
        for i in range(8):
            a=i*pi/4;track-=tube(2,-1,5,at=(12*cos(a),12*sin(a),0))
        tip=tube(1.6,0,4,at=(11.6,0,0))+box(12.7,18,-.7,.7,0,4)
        p={"Index disk":track,"Manual follower":tip}
        def pose(t):
            lift,advance=cycle(t)
            return {"Index disk":turn(track,-45*advance),"Manual follower":tip.translate((2.2*lift,0,0))}
        title="Rotary indexing detent";dims={"positions":8,"pitch_degrees":45};deps=("G02-008","J09")
    else:
        track=box(-15,15,-6,2,0,4)+box(-15,15,1,5,0,1)
        for x in (-9,-3,3,9):track-=tube(2.1,.95,5,at=(x,2,0))
        tip=tube(1.7,1,4,at=(-3,1.6,0))+box(-3.7,-2.3,2.7,8,1,4)
        p={"Pocket strip":track,"Manual follower":tip}
        def pose(t):
            lift,advance=cycle(t)
            return {**p,"Manual follower":tip.translate((6*advance,2.2*lift,0))}
        title="Linear bump detent";dims={"positions":4,"pitch_mm":6};deps=("J09",)
    e=study("G07-004" if rotary else "G07-003",title,p,"Locate a moving member at successive rounded pockets.",
        "Guide the follower by hand. Lift it clear, move one position, then reseat the rounded tip.",
        "Rounded contact resists movement under bias. The exposed follower can withdraw freely.",
        "Print on the broad faces. Inspect rounding and repeatability at both seats.",terms="click positions | rounded follower",
        dims=dims,fit="follower_clearance_unresolved",deps=deps,section=(2,2))
    e.insert("Manual follower",(8,0,0) if rotary else (0,8,0))
    return e.travel("Withdraw and index",pose,samples=31,views=(0,.5,1))

def index_pin():
    bed=box(-16,16,-5,5,0,3)+box(-16,16,-6,-4,0,6)+box(-16,16,4,6,0,6)
    for x in (-8,0,8):bed-=bore(1.5,-1,4,at=(x,0,0))
    carriage=box(-3,3,-4,4,3,6)-bore(1.5,2,7)
    pin=tube(1.5,0,7)+tube(2.5,6.5,8.5)
    p={"Guide and holes":bed,"Carriage":carriage,"Index pin":pin}
    e=study("G07-005","Index pin and hole array",p,"Hold a carriage at a hole position until a removable pin is withdrawn.",
        "Lower the carriage between the rails, align its bore and insert the pin. Lift the pin above the base before sliding.",
        "The pin bridges two parts and blocks translation. Its head permits withdrawal.",
        "Print the base flat. Inspect hole alignment, pin diameter and the layers across its shear plane.",
        terms="hold until I remove a pin | hole array",dims={"hole_pitch_mm":8,"pin_diameter_mm":3},fit="pin_fit_unresolved",section=(1,0))
    e.insert("Carriage",(0,0,8),("Guide and holes",));e.insert("Index pin",(0,0,9))
    def pose(t):
        lift,a=cycle(t);return {**p,"Carriage":carriage.translate((8*a,0,0)),"Index pin":pin.translate((8*a,0,5*lift))}
    e.travel("Pull pin and reposition",pose,samples=37,views=(0,.5,1))
    return e.probe("Pin blocks carriage translation",pin.translate((.4,0,0)),bed)

def notches():
    points=[(-15,3)]
    for x in (-12,-6,0,6,12):points.extend([(x-2,3),(x,1.2),(x+2,3)])
    rack=xz([(-15,0),(15,0),(15,3)]+points[::-1],-3,3)
    finger=xz([(-1.8,2.82),(0,1.2),(1.8,2.82),(2,3.4),(2,7),(-2,7)],-2,2)
    e=study("G07-006","Notched positioning rack",{"Rack":rack,"Locator":finger},
        "Seat a removable locator at discrete positions along a symmetric rack.","Lift the locator, move one pitch and lower it into the next V.",
        "Inclined faces locate in both directions while held down. Upward travel remains free.",
        "Print on the rack side and check notch corners.",terms="positioning comb | V-notch locator",dims={"pitch_mm":6,"notch_depth_mm":1.8},fit="locator_fit_unresolved")
    e.insert("Locator",(0,0,7))
    def pose(t):
        lift,a=cycle(t);return {"Rack":rack,"Locator":finger.translate((6*a,0,3*lift))}
    e.travel("Lift and reseat",pose,views=(0,.5,1))
    return e.probe("Seated flank",finger.translate((.5,0,0)),rack)

def examples():return [linear(),rotary(),detent(),detent(True),index_pin(),notches()]

