from phase2_common import *

def spring(number,title,part,make_pose,intent,act,printing,terms,dims,section):
    e=study(f"G06-{number:03}",title,{part:make_pose(0)},intent,act,
        "The displaced view is schematic. Material, recovery, force and cycle life require a printed trial.",printing,
        terms=terms,dims=dims,section=section)
    return e.travel("Schematic deflection",lambda t:{part:make_pose(t)},samples=5,views=(0,1))

def cantilever(t):
    # Smooth lower root blending into a constant-section leaf.
    root=[(3+3*cos(a),3+3*sin(a)) for a in np.linspace(pi,pi/2,16)]
    points=[(-6,0),(0,0),*root,(22,6),(22,7.6),(-6,7.6)]
    s=xz(points,-3,3)
    return s.refine(4).warp_batch(lambda v:np.column_stack((v[:,0],v[:,1],v[:,2]-3*t*np.clip((v[:,0]-3)/19,0,1)**2))) if t else s

def supported(t):
    # Both ends fused to feet; a smooth clamped curve has zero slope at each end.
    x=np.linspace(-12,12,41);z=5+(2-1.5*t)*np.cos(pi*x/24)**2
    band=xz(list(zip(x,z))+list(zip(x[::-1],z[::-1]+1.5)),-3,3)
    return band+box(-16,-11,-3,3,0,6.6)+box(11,16,-3,3,0,6.6)

def serpentine(t):
    dy=4+t*.65; path=[(-12,0),(7,0)]
    for n in range(3):
        sign=1 if n%2==0 else -1; cx=7*sign;cy=(n+.5)*dy
        path.extend((cx+sign*dy/2*cos(a),cy+dy/2*sin(a)) for a in np.linspace(-pi/2,pi/2,15)[1:])
        path.append((-sign*(12 if n==2 else 7),(n+1)*dy))
    return planar_band(path,1.5,0,2)+box(-15,-11,-2,2,0,2)+box(-15,-11,3*dy-2,3*dy+2,0,2)

def clip(t):
    path=[(-5+1.3*t,13),(-5,2)]+[(5*cos(a),2+5*sin(a)) for a in np.linspace(pi,2*pi,28)]+[(5-1.3*t,13)]
    return planar_band(path,2,0,4)

def spiral(t):
    path=[]
    for u in np.linspace(0,1,135):
        a=2*pi*1.65*u+.24*t*(1-u);r=3.6+8*u;path.append((r*cos(a),r*sin(a)))
    a0=.24*t
    core=bar((0,0),path[0],1.05,0,2)+tube(2.1,0,2)
    end=path[-1];d=np.array(end)/np.linalg.norm(end);tip=np.array(end)+2.4*d
    return planar_band(path,1.3,0,2)+core+bar(end,tuple(tip),1.7,0,2)

def examples():
    return [
        spring(1,"Cantilever leaf spring","Clamped leaf",cantilever,"Apply a transverse displacement at one free tip.","Hold the thick heel. Press the far end toward the foot; inspect the curved transition.",
               "Lay the wide side down so toolpaths follow the beam. Inspect the 1.6 mm leaf and root.","flex and spring back | cantilever beam",{"leaf_mm":1.6,"free_length_mm":19,"root_radius_mm":3},(1,0)),
        spring(2,"Supported leaf spring","Double-ended leaf",supported,"Flex the center of a strip between two fixed feet.","Fix both feet and press the crown. Both ends share the load and remain fixed.",
               "Print on its long side. Look for separation at both roots.","center load | fixed-end leaf",{"leaf_mm":1.5,"support_span_mm":22},(1,0)),
        spring(3,"Serpentine flexure","Folded spring",serpentine,"Extend the distance between two pads with three open turns.","Hold the lower pad and move the upper pad along Y. Keep adjacent turns clear.",
               "Print flat. Inspect inner turns and confirm that neighboring runs remain separate.","folded beam | serpentine spring",{"ribbon_width_mm":1.5,"thickness_mm":2,"pitch_mm":4},(0,0)),
        spring(4,"U-shaped spring clip","U spring",clip,"Squeeze two opposing contact tips toward each other.","Press the free tips inward. The rounded U joins both arms without a hook.",
               "Print flat and inspect the inner bend before cycling.","spring jaws | flexible clip",{"arm_width_mm":2,"thickness_mm":4,"bend_center_radius_mm":5},(1,6)),
        spring(5,"Spiral planar spring","Spiral and anchors",spiral,"Allow a small in-plane angular displacement at the center pad.","Hold the outer pad and turn the center pad through the illustrated short angle.",
               "Print flat; inspect the inside termination and gaps between turns.","clock spring shape | planar torsion spring",{"turns":1.65,"ribbon_width_mm":1.3,"thickness_mm":2},(0,0)),
        reuse("G06-006","Living hinge / thin-web flexure","G02-006","flexible web | one-piece fold")]

