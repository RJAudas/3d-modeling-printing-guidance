from common import *

def plunger(keyed=False):
    stem=tube(3,-9,12)
    if keyed:stem-=box(2,4,-5,5,-10,13)
    bore_shape=stem.translate((0,0,-1))
    plate=(box(-10,10,-9,9,0,2)+tube(5,0,8))-bore_shape
    groove=housing(3.6,2,-2,0)
    stem-=groove
    stem+=tube(8.8,12,15)
    clip=housing(4.2,2,-2,0)-box(0,5,-1.55,1.55,-3,1)
    return {"Guide":plate,"Plunger":stem,"Clip":clip}

def depressed(p,t):
    return {**p,**{n:p[n].translate((0,0,-4*t)) for n in ("Plunger","Clip")}}

def basic_button():
    p=plunger()
    e=Pattern("G04-001","Captive linear plunger",p,"Transmit a short push through an enclosure wall.",
        "Feed the stem down through the guide. Snap the clip onto the exposed groove from the side.",
        "Remove the clip laterally before lifting the stem. Reset the plain plunger by hand.",
        "The clip limits outward travel and the cap stops against the guide after 4 mm.",
        "Inspect the guide bore in the intended pose and the clip's net section.",section=(1,0),dimensions={"stroke_mm":4,"guide_length_mm":8})
    e.insert("Plunger",(0,0,21),("Guide",)).insert("Clip",(-12,0,0),flex=(("Clip","Plunger"),))
    e.travel("Press and manually reset",lambda t:depressed(p,triangle(t)))
    e.variants["Keyed stem and matching guide"]=plunger(True)
    e.probe("Head contacts guide beyond stroke",p["Plunger"].translate((0,0,-4.5)),p["Guide"])
    return e.probe("Clip arrests outward travel",p["Clip"].translate((0,0,1)),p["Guide"])

def bolt():
    body=box(-19,7,-5,5,0,7)-box(-20,8,-2.5,2.5,1,5)-box(-20,5,-1.5,1.5,4,8)
    pin=tube(2,-6,6,"y",(-16,0,3))+tube(3,5,7,"y",(-16,0,3))
    body-=bore(2,-8,8,"y",(-16,0,3))
    bolt=box(-14,10,-2.5,2.5,1,5)+box(-5,-2,-1.4,1.4,4,8)+box(-6,-1,-3,3,7.5,10)
    keeper=box(13,21,-5,5,0,7)-box(12,22,-2.5,2.5,1,5)
    p={"Guide":body,"Bolt":bolt,"Keeper":keeper,"Service pin":pin}
    e=Pattern("G03-001","Sliding bolt",p,"Hold a lid shut with a thumb-operated cross bolt.",
        "Slide the bolt through the guide from −X, then fit the transverse service pin. Mount the keeper across the seam.",
        "Withdraw 7 mm to clear the keeper. Pull the service pin to remove the bolt.",
        "The guide roof captures the bolt. The pin and the slot end bound its stroke. The keeper resists lift in shear.",
        "Check guide roof bridging, keeper backing and service-pin retention in the surrounding enclosure.",section=(1,0),dimensions={"stroke_mm":7,"seated_overlap_mm":4})
    e.insert("Bolt",(-32,0,0),("Guide",)).insert("Service pin",(0,14,0),("Guide","Bolt"))
    e.travel("Extend into keeper and retract",lambda t:{**p,"Bolt":bolt.translate((7*triangle(t),0,0))})
    return e.probe("Locked bolt blocks keeper lift",keeper.translate((0,0,1)),bolt.translate((7,0,0)))

def feature(i,title,cut,proxy,why,install,release,print_note,stock=None,axis=0,extra=None):
    if stock is None:stock=box(-13,13,-10,10,0,9)
    parts={"Sample":stock-cut,**(proxy or {})}
    e=Pattern(f"G13-{i:03}",title,parts,why,install,release,
              "Functional seating and access are shown against the cut sample.",print_note,
              tools={"Uncut stock":stock,"Cutter":cut},hardware=tuple((proxy or {}).keys()),section=(axis,0))
    if extra:e.variants.update(extra)
    return e

def through():
    e=feature(1,"Through-hole",tube(3,-2,11),{"Gauge pin":tube(3,-3,12)},
        "Pass a shaft through both faces.","Feed along Z through the open passage.","Withdraw from either face.",
        "Inspect the cylindrical wall and the exit surface. Gauge the actual printed bore.")
    return e.insert("Gauge pin",(0,0,17))

def counterbore():
    cut=tube(2,-2,10)+tube(4.4,5,11)
    e=feature(3,"Counterbore",cut,{"Flat-head shoulder proxy":tube(2,-3,6)+tube(4.4,5,8.7)},
        "Seat a cylindrical screw head below a flat surface.","Insert along −Z until the flat shoulder seats.",
        "Allow axial tool and fastener withdrawal.","Check the remaining shelf and tool access. Bind the head and shank to the selected fastener.",
        axis=1)
    e.insert("Flat-head shoulder proxy",(0,0,17))
    return e.probe("Head stops on flat seat",e.parts["Flat-head shoulder proxy"].translate((0,0,-.4)),e.parts["Sample"])

