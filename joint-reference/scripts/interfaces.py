"""Construction datums and selected material-section measurements in master coordinates.
These numbers describe nominal solids and never set a printing allowance.
"""
from math import dist

# (source function, datum, driving nominal stock dimensions, part, ray start/end, feature)
INTERFACES={
 "J01":("geometry.rail","Y=0 seam, profile in XY",{"slide_length":24,"head_depth":4.4},"Rail",(-12,.1,12),(12,.1,12),"rail neck"),
 "J02":("geometry.rail","Y=0 seam, narrow end at Z=0",{"slide_length":24,"wide_to_narrow_ratio_x":1.34},"Rail",(-12,.1,1),(12,.1,1),"narrow-end neck"),
 "J03":("geometry.vertical_profile","Y=0 seam, roof shoulders at Y=2",{"stem_width":4,"head_width":9},"Rail",(-12,1,12),(12,1,12),"T stem"),
 "J04":("geometry.vertical_profile","Y=0 panel seam",{"tongue_width":6,"tongue_depth":4},"Receiver",(0,3,12),(0,11,12),"groove backing"),
 "J05":("geometry.vertical_profile","Y=0 seam, bulb axis along Z",{"head_radius":3.2,"head_center_y":3.8},"Rail",(-10,.1,10),(10,.1,10),"bulb neck"),
 "J06":("geometry.keyed_stud","XY plate faces at Z=1 and 5",{"head_radius":4,"stem_radius":2,"slide_travel":10},"Stud",(-6,0,3),(6,0,3),"stud stem"),
 "J07":("examples.snaprail","Y=0 rail seam and Z=0 floor stop",{"slide_length":24,"hook_anchor_z":19},"Rail",(13.5,-6,14),(13.5,6,14),"latch shank"),
 "J08":("geometry.latch","Z=0 carrier face; hook shoulder at Z=9",{"beam_width":6,"nose_top_z":13},"Clip",(-6,0,5),(6,0,5),"beam shank"),
 "J09":("geometry.detent","Y=0 sliding faces",{"bump_radius":2.2,"beam_height":4},"Spring slider",(3,-5,2),(3,3,2),"compliant strip"),
 "J10":("geometry.bayonet","Z axis; lug between Z=3 and 5",{"lug_sector_deg":12,"locking_turn_deg":60},"Plug",(9.4,.9,1),(9.4,.9,7),"lug height"),
 "J11":("geometry.annular","Z axis; bead between Z=6 and 8.7",{"body_radius":9,"skirt_outer_radius":11.2},"Cap",(0,-12,7),(0,-8,7),"skirt at bead"),
 "J12":("geometry.perimeter","Z=0 wall top; XY rim",{"wall_outer_size":[30,24],"beam_width":6},"Wall rim",(9,0,5),(18,0,5),"right hook shank"),
 "J13":("geometry.hinge_parts","Y pivot axis through (0,0,0)",{"pivot_diameter":6,"throat_width":4.8},"Socket leaf",(0,0,-6),(0,0,-1),"barrel backing"),
 "J14":("examples.build / geometry.latch","Z=0 closed stop; shoulder at Z=9",{"beam_width":6,"nose_top_z":13},"Clip",(-5,0,5),(5,0,5),"release beam"),
 "J15":("geometry.conventional","X=0 tenon shoulder; blind end at X=5",{"tenon_reach":5,"pocket_wall_depth":8},"Tenon",(3,-6,7),(3,6,7),"tab width"),
 "J16":("geometry.conventional","X=-4..0 corner overlap, fingers repeat along Z",{"finger_pitch":4,"finger_count":5},"End",(-2,-5,2),(-2,1,2),"finger thickness along Y"),
 "J17":("geometry.conventional","XY panel plane; seam centred at X=0",{"thickness":5,"lobe_radius":3.8},"Lobed panel",(0.1,-7,2),(0.1,7,2),"puzzle neck"),
 "J18":("geometry.conventional","Z=4 lap bearing plane",{"total_thickness":8,"overlap_length":7},"Lower lap",(3,0,-1),(3,0,10),"lower lap stock"),
 "J19":("geometry.conventional","X=0 block seam; key pocket floor Z=2",{"key_half_length":7,"key_thickness":4},"Key",(0,-6,4),(0,6,4),"bowtie waist"),
 "J20":("examples.chest","Floor from Z=5 to 7; feed from +X",{"floor_size":[84,58,2],"wall_height":32},"Floor",(0,0,0),(0,0,12),"floor stock"),
 "J21":("examples.chest_hardware","Z=32 top seat; end-wall clips at X=0",{"rim_outer_size":[96,68],"rim_height":3},"Collar",(0,24,34),(0,43,34),"back rim with clip bridge"),
 "A01":("examples.chest","Base centre at Z=0; lid axis X through (0,38,39)",{"wall_height":32,"rail_center_x":43,"seam_y":27,"keepout":[72,48,23]},"Lid",(0,0,45),(0,0,55),"arched roof crown")
}
def describe(jid,example):
    source,datum,parameters,part,start,end,label=INTERFACES[jid]
    hits=example.parts[part].ray_cast(start,end)
    # Each ray spans the complete named section with both endpoints in air.
    pts=[tuple(h.position) for h in hits]
    if len(pts)==1:
        raise ValueError((jid,"Section probe must start and finish in air",pts))
    assert len(pts)>=2,(jid,label,hits)
    spans=[round(dist(a,b),5) for a,b in zip(pts[::2],pts[1::2])]
    return dict(source_function=source,mating_datum=datum,nominal_parameters=parameters,
                parameter_units="mm except named degrees, count and ratio",section_sample=dict(component=part,
                feature=label,ray_start_mm=start,ray_end_mm=end,material_intervals_mm=spans))

