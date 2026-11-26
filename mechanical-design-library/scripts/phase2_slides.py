from phase2_common import *
from geometry import vertical_profile

def channel(stop=False):
    rail=box(-18,18,-6,6,0,7)-box(-19,19,-4,4,2,8)
    if stop: rail+=box(15,18,-5,5,0,7)
    p={"Channel":rail,"Slider":box(-12,-2,-4,4,2,8)}
    e=study("G05-006" if stop else "G05-001","Simple travel stop" if stop else "Rectangular channel slide",p,
        "Stop a translating block against an end shoulder." if stop else "Guide a block in one direction while allowing it to lift out.",
        "Feed the slider from the open left end. Lift it off or reverse the feed to remove it.",
        "The shoulder stops forward travel. The open top permits lift-out." if stop else "Sidewalls guide the slider. Lift and endwise withdrawal remain free.",
        "Print the channel upright, open face up. Inspect side seams, the floor and slider edges.",
        terms="stop this slide at the end | end shoulder" if stop else "slide back and forth | open linear guide",
        dims={"channel_length_mm":36,"slider_width_mm":8,"stroke_mm":17 if stop else 15},fit="running_face_allowance_unresolved",section=(0,-7))
    e.insert("Slider",(-18,0,0))
    stroke(e,"Slider",(17 if stop else 15,0,0))
    if stop:e.probe("Overtravel beyond end face",p["Slider"].translate((17.3,0,0)),rail)
    else:e.probe("Transverse displacement",p["Slider"].translate((0,.5,0)),rail)
    return e

def captive(kind):
    t=kind=="T";profile=vertical_profile(kind)
    def section(s,a,b):
        return s.extrude(b-a).translate((0,0,a)).transform([[0,0,1,0],[1,0,0,0],[0,-1,0,6]])
    rail=box(-18,18,-9,9,-1,6)-section(profile,-19,19)
    head=section(profile,-12,-2)+box(-12,-2,-7,7,6,9)
    p={"Track":rail,"Carriage plate":head}
    e=study("G05-003" if t else "G05-002","Captive T-track slide" if t else "Captive dovetail slide",p,
        "Guide a flat carriage repeatedly while shoulders capture it across the rail.",
        "Feed the head through an open end. Slide back out through either end.",
        "The undercut blocks lift. The open ends allow axial escape; long contact faces can bind.",
        "Print the track on its end to expose the profile. Check the lip and sliding faces for seams.",
        terms="T-slot carriage | captive T rail" if t else "slide without pulling out sideways | dovetail carriage",
        dims={"rail_length_mm":36,"carriage_length_mm":10,"stroke_mm":16},deps=("J03" if t else "J01",),
        fit="running_flank_allowance_unresolved",section=(0,-6))
    e.insert("Carriage plate",(-18,0,0));stroke(e,"Carriage plate",(16,0,0))
    return e.probe("Lift against track lips",head.translate((0,0,.5)),rail)

def rod():
    shaft=tube(3,-18,18,"x",(0,0,5))
    sleeve=housing(5,3,-12,-2,"x",(0,0,5))
    e=study("G05-004","Round rod and sleeve",{"Rod":shaft,"Sleeve":sleeve},
        "Slide a sleeve along a round rod with free rotation about the same axis.",
        "Thread the sleeve over either rod end. Slide off to remove.","A single round rod cannot index rotation or stop axial escape.",
        "Stand the sleeve on its annular end. Inspect the bore and the rod seam.",
        terms="linear bushing | shaft sleeve",dims={"rod_diameter_mm":6,"sleeve_length_mm":10,"stroke_mm":16},fit="radial_running_allowance_unresolved",section=(0,-6))
    e.insert("Sleeve",(-20,0,0));stroke(e,"Sleeve",(16,0,0))
    return e.probe("Cross-axis displacement",sleeve.translate((0,.5,0)),shaft)

def square():
    outer=box(-16,14,-6,6,0,12)-box(-17,15,-4,4,2,10)
    inner=box(-12,15,-4,4,2,10)-box(-13,16,-2.5,2.5,3.5,8.5)
    e=study("G05-005","Telescoping square tubes",{"Outer sleeve":outer,"Inner sleeve":inner},
        "Extend a nested tube while its square faces maintain angular alignment.",
        "Insert the inner tube from the right. Extend 16 mm, leaving 10 mm of overlap; continue out for removal.",
        "Flat faces prevent continuous roll. There is no end stop.","Stand both tubes on open ends. Check corners, wall seams and play.",
        terms="extend without rotating | nested square sleeves",dims={"outer_width_mm":12,"inner_width_mm":8,"extended_overlap_mm":10},fit="running_face_allowance_unresolved",section=(0,0))
    e.insert("Inner sleeve",(28,0,0));stroke(e,"Inner sleeve",(16,0,0))
    return e.probe("Roll against square bore",swing(inner,6,(0,0,6),(1,0,0)),outer)

def examples():
    return [channel(),captive("dove"),captive("T"),rod(),square(),channel(True)]

