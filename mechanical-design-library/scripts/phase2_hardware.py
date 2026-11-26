from phase2_common import *

def bolt():
    foot=box(-10,10,-7,7,0,3)-bore(2,-1,4)
    top=box(-8,8,-7,7,3,6)-bore(2,2,7)
    washer=housing(4.5,2,6,7)
    fastener=tube(2,-4,7.15)+M.cylinder(2.8,3.8,3.8,6).translate((0,0,7))
    nut=M.cylinder(3,3.8,3.8,6).translate((0,0,-3))-bore(2,-4,0.5)
    p={"Bottom plate":foot,"Upper plate":top,"Washer envelope":washer,"Bolt envelope":fastener,"Nut envelope":nut}
    e=study("G15-003","Through-bolt and washer seat",p,"Spread a bolt-head load over a flat washer seat on two aligned plates.",
        "Stack the two plates, place the washer, feed the bolt, then approach from below with the nut. Remove in reverse.",
        "External threads supply clamp force. The smooth envelopes show access; verify actual hardware and wrench swing.",
        "Print plates broad face down. Inspect annular bearing area and bore alignment.",terms="bolt two plates | spread load with washer",
        dims={"illustrative_shank_diameter_mm":4,"illustrative_washer_OD_mm":9,"hardware_basis":"Nominal unthreaded placeholders; measure selected hardware."},
        hardware=("Washer envelope","Bolt envelope","Nut envelope"),fit="hardware_and_allowance_unresolved",section=(1,0))
    e.insert("Upper plate",(0,0,9),("Bottom plate",));e.insert("Washer envelope",(0,0,9),("Upper plate",))
    e.insert("Bolt envelope",(0,0,14),("Upper plate","Bottom plate","Washer envelope"));return e.insert("Nut envelope",(0,0,-7))

def pinseat():
    base=box(-11,11,-6,6,0,2)
    for x in (-7,4):
        base+=box(x,x+3,-3.8,3.8,1,7)+tube(3.8,x,x+3,"x",(0,0,7))
    base-=bore(1.6,-13,13,"x",(0,0,7))
    pin=tube(1.6,-8,7,"x",(0,0,7))+tube(2.7,7,8.7,"x",(0,0,7))
    e=study("G15-005","Removable pin seat",{"Aligned ears":base,"Headed pin envelope":pin},
        "Align a removable external pin through two ears.","Feed the shank from the right until the head seats; pull the head to remove it.",
        "The head stops travel in one direction. The reverse path is open.","Print the ears upright. Inspect bore roofs, ear roots and axial access.",
        terms="alignment ears | metal pin seat",dims={"illustrative_pin_OD_mm":3.2,"ear_thickness_mm":3,"hardware_basis":"Generic headed pin envelope"},deps=("G02-001",),
        hardware=("Headed pin envelope",),fit="radial_pin_allowance_unresolved",section=(1,0))
    e.insert("Headed pin envelope",(22,0,0))
    return e.probe("Head exceeds ear bore",pin.translate((-.5,0,0)),base)

def bearing():
    block=box(-15,15,-15,15,0,10)-bore(10,-1,4)-bore(11,3,11)
    proxy=housing(11,4,3,10)
    # Backside punch access reaches the stationary outer ring at two opposed points.
    for x in (-10.15,10.15):block-=tube(.8,-1,3.1,at=(x,0,0))
    e=study("G15-006","Bearing seat and shoulder",{"Bearing block":block,"608-2RSH envelope":proxy},
        "Support the stationary outer ring on an annular shoulder with rear removal access.",
        "Lower the bearing into the face recess. Press the outer ring evenly through the two rear openings for removal.",
        "The shoulder stops inward travel. Outward retention and housing fit require the actual application.",
        "Print opening up. Check shoulder flatness, bore roundness and access behind the outer ring.",
        terms="seat a bearing | outer ring abutment",dims={"component":"SKF 608-2RSH","ID_OD_width_mm":[8,22,7],"shoulder_opening_mm":20,
        "source":"https://static.chipdip.ru/lib/982/DOC028982614.pdf"},hardware=("608-2RSH envelope",),fit="housing_allowance_unresolved")
    e.insert("608-2RSH envelope",(0,0,11))
    return e.probe("Outer ring seats against shoulder",proxy.translate((0,0,-.4)),block)

def examples():
    return [reuse("G15-001","Heat-set insert seat","G13-008","brass insert | threaded insert boss"),
        reuse("G15-002","Captive hex nut pocket","G13-007","keep a nut from turning | side-fed nut"),bolt(),
        reuse("G15-004","Magnet recess","G13-009","seat a disc magnet | magnet pocket"),pinseat(),bearing()]

