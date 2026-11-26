from phase2_common import *
from cutouts import magnet

def cleat():
    rail=xz([(-5,0),(2,0),(2,11),(-3,6),(-3,18),(-5,18)],-11,11)
    plate=xz([(-3,6),(2,11),(2,2),(5,2),(5,20),(-3,20)],-9,9)
    e=study("G16-001","French cleat",{"Wall cleat":rail,"Hanging plate":plate},"Lower an angled cleat to support a plate under gravity.",
        "Lower the plate vertically onto the bevel. Lift above the hook before pulling away.",
        "The seated bevel resists outward pull under downward load. The plate can lift off or slide sideways.",
        "Lay the end profile on the bed. Inspect the bevel, back plates and fastener access in the target mount.",
        terms="hang a plate on the wall | bevel cleat",dims={"bevel_rise_mm":5,"bevel_run_mm":5},fit="flank_allowance_unresolved")
    e.insert("Hanging plate",(0,0,17))
    return e.probe("Outward pull when seated",plate.translate((.6,0,0)),rail)

def edge():
    rail=box(-3,0,-12,12,0,14)
    hook=xz([(-5.5,8),(-3,8),(-3,14),(0,14),(0,3),(4,3),(4,16.5),(-5.5,16.5)],-4,4)
    e=study("G16-003","Hook-over-edge mount",{"Mating edge":rail,"Edge hook":hook},
        "Hang from the top of a thin plate with a single rigid hook.","Drop the hook over the top edge. Lift before pulling it outward.",
        "The crown carries downward load. The return leg blocks outward pull while seated; sliding along the edge remains free.",
        "Lay the hook on its side. Inspect crown roots and measure the target edge thickness.",
        terms="hook over a rim | hang over an edge",dims={"demo_edge_mm":3,"hook_width_mm":8},fit="edge_allowance_unresolved")
    e.insert("Edge hook",(0,0,15));return e.probe("Return leg blocks pull",hook.translate((.5,0,0)),rail)

def pegboard():
    panel=box(-3,0,-11,11,0,24)-box(-4,1,-3,3,8,17)
    # A return behind the panel clears the slot in the tilted removal pose.
    profile=[(-6,19),(-4,19),(-4,10),(2.3,10),(2.3,2),(3,2),(8,6),(9,4),(4,0),(0,0),(0,8),(-6,8)]
    hook=xz(profile,-2,2)
    e=study("G16-005","Pegboard hook",{"Perforated panel":panel,"Hook":hook},
        "Rotate a rear tang through an opening and seat the hook against the panel.",
        "Raise the hook 5 mm and tilt it 55 degrees, feed the tang through the slot, then rotate and lower the foot. Reverse to remove.",
        "The tang overlaps the rear face. The slot floor supports the tine; the front foot limits tipping.",
        "Print the hook on its side. Match the actual panel thickness and opening before adaptation.",
        terms="perforated panel hook | insert and rotate",dims={"demo_panel_thickness_mm":3,"opening_width_height_mm":[6,9]},fit="panel_fit_unresolved")
    pivot=(0,0,9)
    def pose(t):
        feed=max(0,1-2*t)*14;angle=-55*min(1,2*(1-t))
        return {"Perforated panel":panel,"Hook":swing(hook,angle,pivot,(0,1,0)).translate((feed,0,5*min(1,2*(1-t))))}
    e.travel("Feed tilted tang and rotate home",pose,kind="assembly",samples=61,views=(0,.5,1))
    return e.probe("Tang overlaps back face",hook.translate((1.3,0,0)),panel)

def magnetic():
    src=magnet();p={**src.parts}
    p["Target plate"]=box(-9,9,-7,7,7,10)-bore(4.5,6,8)
    p["Steel target envelope"]=tube(4.5,7,8)
    e=study("G16-006","Magnetic attachment plate",p,"Bring a magnet carrier against a mating plate with a flush steel target.",
        "Side-load the disc and shutter, bond the target in its pocket, then lower the target plate. Lift or peel to release.",
        "Attraction depends on the field through the carrier roof. A steel target has no pole requirement. Side slip remains possible.",
        "Print the target recess up by turning that plate over. Check roof thickness, pocket access and the actual hardware.",
        terms="magnetic mounting plate | detachable magnetic mount",dims={"magnet_OD_thickness_mm":[8,3],"demo_target_OD_thickness_mm":[9,1]},
        fit="target_fit_and_attachment_unresolved",hardware=("Magnet proxy","Steel target envelope"),deps=("G15-004",))
    e.travels.extend(src.travels)
    e.insert("Steel target envelope",(0,0,-6),("Target plate",))
    e.travel("Bring mating faces together",lambda t:{n:s.translate((0,0,10*(1-t))) if n in ("Target plate","Steel target envelope") else s for n,s in p.items()},kind="assembly",views=(0,1))
    return e

def examples():
    return [cleat(),reuse("G16-002","Keyhole hanger","G13-006","hang from a screw | headed stud mount"),edge(),
        reuse("G16-004","Rail-mounted slide-on plate","G05-003","slide a plate onto a rail | mounting track"),pegboard(),magnetic()]

