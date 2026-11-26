from phase2_common import *

def ledge():
    control=xz([(-9,0),(-3,0),(-3,8),(9,8),(9,12),(-9,12)],-5,5)
    slope=xz([(-9,0),(-3,0),(9,8),(9,12),(-9,12)],-5,5)
    e=study("G18-002","Chamfer under a ledge",{"Sloped underside":slope},
        "Replace the underside of a projecting ledge with a continuous slope.","Print upright on the narrow foot. Compare the first layer beyond the stem in each sample.",
        "The added wedge consumes space below the ledge; check that the underside can change.",
        "Keep the top service face level. Compare underside paths and access for cleanup.",terms="avoid support under a lip | sloped underside",
        dims={"projection_mm":12,"rise_mm":8})
    return baseline(e,"Horizontal underside",control)

def bridge():
    s=box(-10,-5,-4,4,0,7)+box(5,10,-4,4,0,7)+box(-10,10,-4,4,7,9)
    return study("G18-003","Short bridge over an open slot",{"Bridge sample":s},
        "Span an open slot between two established supports.","Stand both feet on the bed. The roof must bridge from the left pier to the right.",
        "Sag depends on span, direction, cooling and material. The slot ends provide inspection access.",
        "Inspect the first spanning layer and underside from the open ends.",terms="bridge between posts | roof over a slot",
        dims={"open_span_mm":10,"roof_thickness_mm":2,"roof_width_mm":8})

def membrane():
    blank=tube(9,0,9)-bore(6,-1,5)-bore(2.5,4,10)
    consumable=tube(3,5,5.2)
    e=study("G18-004","Sacrificial membrane",{"Print with membrane":blank+consumable},
        "Temporarily close a stepped hole so the next layers can form a smaller bore.","Print counterbore down. Pierce the thin center from above and clear it through the open recess.",
        "Remove the web before a fastener passes through. Tool access and clean breakaway require a print.",
        "The 0.20 mm web illustrates one layer on the inherited 0.20 mm diagnostic plate; rebind to the actual process.",
        terms="breakaway roof | sacrificial hole membrane",dims={"demo_membrane_mm":.2,"through_bore_mm":5,"counterbore_mm":12})
    return baseline(e,"After removal",blank)

def split_part():
    stem=box(-4,0,-5,5,0,16)+box(-1,4,-5,5,14,15.5)
    shelf=box(0,16,-5,5,15.5,17)+box(4,16,-5,5,14,16)
    p={"Upright with lap":stem,"Shelf with lap":shelf}
    e=study("G18-005","Split for print orientation",p,"Split an overhanging L into two parts with accessible print faces.",
        "Print the upright on its side and the shelf broad top down. Align the lap surfaces and bond if permanent retention is needed.",
        "The lap locates the height and increases bonding area. It lifts apart until secured.",
        "Compare the unsplit upright with each flat print pose. Inspect both mating faces before joining.",
        terms="split so both pieces print flat | reorient a shelf",dims={"shelf_projection_mm":16,"lap_length_mm":4},deps=("J18",),fit="bond_line_unresolved")
    baseline(e,"Unsplit upright",stem+shelf)
    e.variants["Independent print poses"]={"Upright with lap":stem.rotate((90,0,0)).translate((-12,9,5)),
                                         "Shelf with lap":shelf.rotate((180,0,0)).translate((0,0,17))}
    return e.insert("Shelf with lap",(0,0,8))

def relief():
    control=box(-9,9,-5,5,0,6)
    outline_=[(-8.5,0),(8.5,0),(9,.5),(9,6),(-9,6),(-9,.5)]
    s=xz(outline_,-5,5)
    e=study("G18-006","First-layer edge relief",{"Relieved edges":s},"Make room for a flared first layer at two mating edges.",
        "Place the relieved edges on the bed. Compare the two faces above the bevel with the square control.",
        "The illustrated relief is schematic. Measure the printed edge before choosing a functional relief size.",
        "Use the existing profile and compare the bottom edge. Slicer compensation is a separate setting.",
        terms="elephant foot at a joint | first-layer chamfer",dims={"unrelieved_width_mm":18,"schematic_relief_leg_mm":.5},fit="calibrated_edge_relief_unresolved")
    return baseline(e,"Square edge",control)

def examples():
    return [reuse("G18-001","Self-supporting horizontal opening","G13-010","make a sideways hole easier to print | teardrop bore"),
            ledge(),bridge(),membrane(),split_part(),relief()]

