from common import *
from pilots import feature,through,counterbore,plunger

def pulled(i,title,cut,proxy,why,access,risk,stock=None,vector=(0,0,16),axis=1):
    name,part=proxy
    e=feature(i,title,cut,{name:part},why,access,"Reverse the installation path with access to the entry face.",risk,stock,axis)
    return e.insert(name,vector)

def magnet():
    blank=box(-10,10,-8,8,0,7)
    pocket=tube(4,2,5)+box(-4,4,-9,0,2,5)
    # A side-loaded shutter closes the feed channel after the disk has passed through.
    shutter=box(-4,4,-8,-5,2,5)+box(-5,5,-10,-8,1,6)
    parts={"Carrier":blank-pocket,"Shutter":shutter,"Magnet proxy":tube(4,2,5)}
    e=Pattern("G13-009","Captured magnet pocket",parts,"Retain an 8 × 3 mm disc magnet mechanically.",
        "Slide the disc from −Y below the pocket roof. Fit the shutter from the same edge and trap its flange with the mating housing.",
        "Expose the flange, remove the shutter and slide out the disc.","The roof blocks normal withdrawal and the shutter blocks the feed channel. Capture the shutter in the final housing.",
        "Label the outward pole during assembly. Check roof bridging and the actual disc dimensions.",hardware=("Magnet proxy",),tools={"Uncut stock":blank,"Cutter":pocket},section=(1,0))
    e.insert("Magnet proxy",(0,-18,0),("Carrier",)).insert("Shutter",(0,-9,0))
    return e.probe("Roof arrests disc",parts["Magnet proxy"].translate((0,0,1)),parts["Carrier"])

def horizontal(tear=True):
    stock=box(-12,12,-5,5,0,18)
    cyl=tube(4,-6,6,"y",(0,0,8))
    peak=xz([(-2.828,10.828),(0,13.656854),(2.828,10.828),(0,8)],-6,6)
    cut=cyl+peak if tear else cyl
    return stock,cut,tube(4,-7,7,"y",(0,0,8))

def guarded_guide():
    p=plunger()
    rim=housing(13,10,1,17)-box(-14,-7,-5,5,10,18)
    uncut=box(-14,14,-14,14,0,17)
    cutter=tube(10,2,18)+bore(3,-2,3)+box(-15,-7,-5,5,10,18)
    sample=uncut-cutter
    # Central bearing stem and guide roof share the plunger interface.
    sample+=housing(5,3,1,8)
    return sample,cutter,uncut

def all_patterns():
    out=[through(),pulled(2,"Blind hole",tube(3,3,11),("Depth pin",tube(3,3,13)),"Seat a locating pin on an intact floor.","Insert from the top onto the floor at Z=3.","Check floor thickness, trapped debris and bottoming."),counterbore()]
    cone=M.cylinder(3,2,5,64).translate((0,0,6))
    out.append(pulled(4,"Countersink",tube(2,-2,8)+cone+tube(5,9,11),("Conical head proxy",tube(2,-2,6.5)+cone),
        "Seat a 90-degree conical head flush.","Lower the matching taper onto the conical seat.","Inspect the seating cone and remaining edge. Match the actual hardware's included angle."))
    slot=stadium((-6,0),(6,0),2.2,-1,11)
    e=pulled(5,"Obround adjustment slot",slot,("Shouldered pin",tube(2.2,-2,10)+tube(4,9,11)),"Adjust the position of a located pin.",
        "Drop the shank into the closed-ended slot.","Check end-bearing material. An independent clamp is needed to fix an intermediate position.")
    e.travel("Move between slot ends",lambda t,p=e.parts:{**p,"Shouldered pin":p["Shouldered pin"].translate((-6+12*t,0,0))})
    out.append(e)
    e=alias("G13-006","Keyhole mounting slot","J06")
    e.canonical="";e.dependencies=("J06",)
    e.tools={"Uncut stock":box(-16,6,-7,7,1,5),"Cutter":tube(4,0,7,at=(-10,0,0))+box(-10,0,-2,2,0,7)+tube(2,0,7)}
    out.append(e)
    nut=M.cylinder(3,3.5,3.5,6).translate((0,0,3))
    cut=nut+box(-3.5,3.5,-11,0,3,6)+tube(1.6,-1,10)
    e=pulled(7,"Side-loading captive hex nut",cut,("Hex nut proxy",nut-tube(1.5,2,7)),
        "Trap a nut axially and resist rotation.","Feed the nut through the side before installing the screw. The housing must cover the feed edge.",
        "Inspect pocket roof and the flat backing each nut face.",vector=(0,-16,0))
    out.append(e)
    stock=box(-9,9,-8,8,0,3)+tube(5,2,11)
    cut=tube(2,4.3,12)
    blank_insert=housing(2.3,1.4,11.5,17.2)
    e=feature(8,"Heat-set insert seat",cut,{"TC-M3x5.7 proxy":blank_insert},
        "Seat a specified brass insert in a backed boss.","Approach axially with the pilot. The entry view shows the insert before heat displacement.",
        "Service the attached fastener from above. Removing the embedded insert can damage the boss.",
        "Seat geometry follows CNC Kitchen TC-M3x5.7. Verify polymer displacement, pull-out and thread alignment on a boss coupon.",stock,1)
    e.dimensions={"component":"TC-M3x5.7","insert_length_mm":5.7,"outer_diameter_mm":4.6,"specified_bore_mm":4.0,
                  "source":"https://cdn.shopify.com/s/files/1/0654/4821/4767/files/Poster_Dimensions-Guidlines.pdf?v=1751444185"}
    seated=blank_insert.translate((0,0,-6.2))
    e.variants["Installed envelope after displacement"]={"Sample":e.parts["Sample"]-seated,"TC-M3x5.7 proxy":seated}
    e.unresolved="Manufacturer-specific bore defined. Polymer flow and installed retention require the actual insert and material."
    out.extend([e,magnet()])
    stock,cut,pin=horizontal()
    e=pulled(10,"Teardrop horizontal bore",cut,("Shaft gauge",pin),"Pass a shaft through a sideways bore with a peaked roof.",
             "Feed along Y under the peak.","Print standing on the flat foot. Inspect the top of the round control and the peaked roof.",
             stock,(0,-20,0))
    e.variants["Round horizontal control"]={"Sample":stock-horizontal(False)[1],"Shaft gauge":pin}
    out.append(e)
    stock=box(-12,12,-5,5,0,18)
    cut=xz([(-7,3),(7,3),(7,10),(3,14),(-3,14),(-7,10)],-7,7)
    e=pulled(11,"Chamfered rectangular passage",cut,("Passage gauge",box(-7,7,-7,7,3,10)),
             "Retain a rectangular passage with a shorter roof bridge.","Insert the gauge horizontally through the required opening.",
             "Compare bridge starts and the central span with the flat roof.",stock,(0,-20,0))
    e.variants["Flat roof control"]={"Sample":stock-box(-7,7,-7,7,3,14),"Passage gauge":e.parts["Passage gauge"]};out.append(e)
    cut=tube(7,-7,7,"y",(0,0,16))
    e=pulled(12,"Thumb scoop",cut,("Finger envelope",tube(6,-6,6,"y",(0,0,16))),"Reach a panel or lift edge by fingertip.",
             "Reach through the open upper edge before lifting the panel.","Preserve the stock under the scoop and the storage keep-out.",stock,(0,0,12))
    e.fit="not_applicable";out.append(e)
    sample,cut,blank=guarded_guide()
    e=feature(13,"Recessed button pocket and guide",cut,{"Stroke gauge":plunger()["Plunger"]},
            "Shield a moving button behind a raised rim.","Lower the stem through the central guide, leaving its collar accessible underneath.",
            "Recover the stem after releasing its retainer.","Measure finger access through the side notch and full cap stroke.",
            blank,1)
    e.parts["Sample"]=sample
    e.tools["Cutter"]=cut-housing(5,3,2,8)
    e.insert("Stroke gauge",(0,0,20)).travel("Full button stroke",lambda t,p=e.parts:{**p,"Stroke gauge":p["Stroke gauge"].translate((0,0,-4*triangle(t)))})
    out.append(e)
    cut=box(-9,9,-6,6,6,11)
    out.append(pulled(14,"Stepped locating rebate",cut,("Faceplate",box(-9,9,-6,6,6,9)),"Locate a removable faceplate flush to the rim.",
          "Seat the plate onto the planar shoulder.","Inspect the corners and remaining floor. A separate latch can retain the panel."))
    profile=outline([(-6,-2),(6,-2),(7,-1),(7,2),(6,3),(-6,3),(-7,2),(-7,-1)])
    cut=profile.extrude(13).translate((0,0,-2))
    plug=profile.extrude(6).translate((0,0,1))+tube(2,-7,2)
    out.append(pulled(15,"Connector service pass-through",cut,("Plug and cable envelope",plug),"Pass an assembled plug and its trailing cable.",
        "Feed the connector end through the full rounded-corner passage.","Check the largest plug section, cable rub and bend access.",vector=(0,0,22)))
    battery=box(-8,8,-5,5,2,8)
    feed=box(-8,8,-5,5,2,12)+tube(4,5,12,at=(8,0,0))
    e=pulled(16,"Component and service keep-out",feed,("Component envelope",battery),"Reserve space to install and remove a component.",
        "Lower the component from above. Reach the right-hand extraction edge through the service scallop.",
        "Inspect the wall behind the access scallop and verify the entire installation sweep.")
    e.tools["Service probe"]=tube(3,6,11,at=(9,0,0));out.append(e)
    return out

