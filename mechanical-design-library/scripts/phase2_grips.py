from phase2_common import *

def rim(rows,count):
    vertices=[];faces=[]
    for z,radii in rows:
        for j in range(count):
            a=2*pi*j/count;r=radii(a)
            vertices.append((r*cos(a),r*sin(a),z))
    for i in range(len(rows)-1):
        for j in range(count):
            a=i*count+j;b=i*count+(j+1)%count
            faces.extend([(a,b,b+count),(a,b+count,a+count)])
    for i in (0,len(rows)-1):
        center=len(vertices);vertices.append((0,0,rows[i][0]));base=i*count
        for j in range(count):
            a=base+j;b=base+(j+1)%count
            faces.append((center,b,a) if i==0 else (center,a,b))
    return M(mf.Mesh(np.array(vertices,dtype='f'),np.array(faces,dtype='I')))

def knob():
    rows=[]
    for z,d in [(0,-.7),(.8,0),(9.2,0),(10,-.7)]:
        rows.append((z,lambda a,d=d:10+d+.85*(.5+.5*cos(14*a))**2))
    return rim(rows,112)

def wheel():
    rows=[]
    for z in np.linspace(0,6,19):
        bevel=max(0,.65-min(z,6-z))
        def surface(a,z=z,bevel=bevel):
            u=.5+.5*cos(14*a+1.35*z);v=.5+.5*cos(14*a-1.35*z)
            return 12-bevel+.9*(u*v)**.65
        rows.append((float(z),surface))
    return rim(rows,140)

def examples():
    wings=bar((-10,0),(10,0),2.8,0,5)+tube(5.2,0,6)
    loop=stadium((-4,0),(4,0),11,0,3)-stadium((-4,0),(4,0),8.5,-1,4)
    loop+=box(-20,-13,-4,4,0,3)
    ramp=xz([(-5,1),(5,1),(5,4),(3.5,4),(-5,2)],-3.5,3.5)
    marker=M.sphere(1.6,24).translate((-7,0,2))
    pad=box(-11,11,-6,6,0,2)+ramp+marker
    rows=[
        ("Ribbed rotary knob",knob(),"Grip a small knob around its axial ribs.","Pinch opposite ribs and turn about the center; leave the hub available for the target attachment.",
         "Check rib spacing for fingertips and keep the mounting region backed.","axial grip ribs | turn a knob",{"ribs":14,"height_mm":10}),
        ("Textured thumbwheel",wheel(),"Roll a low disk with a coarse crossed grip texture.","Run a thumb tangentially over the crossed rows of raised pads.",
         "The grip relief is modeled geometry. Resolution and comfort depend on print and user.","grippy wheel edge | coarse diamond texture",{"repeats":14,"disk_height_mm":6}),
        ("Winged thumb grip",wings,"Turn a hub using two broad finger wings.","Pinch the rounded wings and turn around the hub.",
         "Check wing root thickness and knuckle clearance at the intended installation.","wing knob | thumb wings",{"wing_span_mm":25.6,"wing_thickness_mm":5}),
        ("Pull tab and finger loop",loop,"Pull a plate along its length through an open finger loop.","Approach through the opening, then pull along the plane toward the free end.",
         "The open loop can snag. Check finger access and both sides of the root.","give me a pull loop | grab tab",{"opening_length_mm":25,"opening_width_mm":17,"root_thickness_mm":3}),
        None,
        ("Tactile locator and thumb ramp",pad,"Find a raised marker and follow a shallow ramp by touch.","Approach along the long axis from the dot toward the high end.",
         "Check marker resolution and edge feel. The pad stays fixed.","tactile dot | thumb approach ramp",{"marker_diameter_mm":3.2,"ramp_height_above_pad_mm":2})]
    out=[]
    for i,row in enumerate(rows,1):
        if row is None:
            out.append(reuse("G17-005","Recessed finger grip","G13-012","finger notch | thumb scoop"));continue
        title,part,why,act,lim,terms,dims=row
        e=study(f"G17-{i:03}",title,{"Grip":part},why,act,lim,"Print on the broad base. Inspect the user-contact edges in the intended orientation.",
                terms=terms,dims=dims)
        if i in (1,2):baseline(e,"Smooth reference",tube(10 if i==1 else 12,0,10 if i==1 else 6))
        out.append(e)
    return out

