from phase2_common import *

def examples():
    plate=box(-15,15,-7,7,0,2)
    bracket=plate+box(-15,-12,-7,7,1,16)
    boss=(box(-15,15,-12,12,0,2)+tube(4.5,1,12))-bore(2,-1,13)
    ribs=[turn(xz([(4,1),(10,1),(10,2),(4,9)],-1.1,1.1),a) for a in (0,90,180,270)]
    # Concave quarter-round tangent to the upright and the base.
    curve=[(-8+4*cos(a),6+4*sin(a)) for a in np.linspace(pi,1.5*pi,22)]
    root=xz([(-12.25,1.8),(-12.25,6),*curve,(-8,1.8)],-7,7)
    xs=np.linspace(-15,15,97); ys=1.8*(1+np.cos(2*pi*xs/10))
    corr=xz(list(zip(xs,ys))+list(zip(xs[::-1],ys[::-1]+2)),-7,7)
    rows=[
        ("Straight reinforcing rib",plate,plate+box(-14,14,-1,1,1,7),"Add section depth along the span of a plate.","Support the two short ends and consider a load across the broad face.","The rib ends concentrate load; inspect their fusion into the plate.","rib this wall | stiffen a plate",{"span_mm":30,"rib_width_mm":2,"rib_height_above_plate_mm":5}),
        ("Triangular gusset",bracket,bracket+xz([(-13,1),(4,1),(-13,15)],-1.5,1.5),"Brace a right-angle bracket against opening at the inside corner.","Follow the web from the upright into the foot. Keep the mounting faces clear.","The gusset takes up inner-corner space and its roots carry the load.","brace a corner | gusset web",{"web_width_mm":3,"upright_mm":16}),
        ("Reinforced boss",boss,boss+fuse(*ribs),"Carry lateral load from a hollow post into its base.","Compare radial webs with the plain boss. The axial bore stays open.","Inspect the rib-to-boss junction and screw access; hardware sizing is separate.","strengthen a screw post | ribbed boss",{"bore_diameter_mm":4,"rib_width_mm":2.2}),
        ("Root fillet",bracket,bracket+root,"Blend the inside of an upright into its base.","Trace the tangent arc from the vertical face to the floor. Check clearance at the corner.","A mating part with a sharp corner can foul the added radius.","blend a wall root | inside fillet",{"inside_radius_mm":4}),
        ("Edge flange / return lip",plate,plate+box(-15,15,5,7,1,9),"Fold one long edge upward to deepen a flat section.","Compare the cross-sections along the span under out-of-plane bending.","The flange adds height along one edge; bending and twisting depend on load direction.","stiffen a sheet edge | return flange",{"plate_thickness_mm":2,"flange_total_height_mm":9}),
        ("Corrugated stiffening profile",plate,corr,"Use a repeating corrugation to create a directional panel section.","Compare three waves with a flat sheet of the same footprint and vertical thickness.","Inspect troughs and ridge direction. The developed material length changes.","corrugated sheet | directional stiffening",{"pitch_mm":10,"vertical_thickness_mm":2,"peak_to_trough_mm":3.6})]
    result=[]
    for i,(title,before,after,why,how,lim,terms,dims) in enumerate(rows,1):
        orientation="Print on a profile end. Inspect trough continuity." if i==6 else "Print on the flat foot. Inspect fusion at the junction and layer direction under bending."
        e=study(f"G14-{i:03}",title,{"Featured sample":after},why,how,lim,orientation,terms=terms,dims=dims,
                deps=("G13-008",) if i==3 else (),section=(0,0) if i in (1,5) else (1,0))
        result.append(baseline(e,"Plain reference",before))
    return result

