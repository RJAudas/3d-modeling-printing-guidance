"""One stepped heart-cam master and two application fixtures."""
from common import *
from actuators import coil
NODES=[(0,0),(-6,12),(0,7),(6,12),(0,0)]

def cam_pattern(pid):
    track=box(-11,11,-3,16,-2,5)
    for a,b in zip(NODES,NODES[1:]):
        # The approaching floor rises. The next channel starts at a lower floor.
        start=tube(1.35,1.0,6,at=(*a,0))
        end=tube(1.35,3.4,6,at=(*b,0))
        track-=(start+end).hull()
    frame=track
    for side in (-1,1):
        edge=box(10,11,-3,18,4.7,9.5)+box(8.7,11,-3,18,8,9.5)
        frame+=edge if side>0 else edge.mirror((1,0,0))
    frame+=box(-11,11,16,19,0,8)
    frame+=box(-11,11,-3,-1.6,5,8)
    frame+=box(-11,11,13.6,16,5,8)
    frame-=bore(1.55,1.6,16,"y",(-8,0,6.7))
    cap=box(-10,10,-3,-1.6,5,8)
    for x0 in (-5,5):
        cap+=tube(.65,2.8,5.5,at=(x0,-2.3,0))
    frame-=cap
    frame-=box(-10,10,-3,-1.6,8,10)
    sled=box(-10,10,-1.6,1.6,5.4,8)-box(-7.5,7.5,-1.15,1.15,5,9)
    sled+=box(7.8,8.6,-1.6,1.6,7.8,11)
    if pid=="G04-008":sled+=box(7.8,8.6,-7,-1,9.2,10.8)
    else:sled+=box(7.8,8.6,-5,-1,9.2,11)+box(5,8.6,-5,-3.5,9.2,11)
    shoe=box(-1.5,1.5,-1.15,1.15,5.4,8.5)-bore(.65,4,12)
    shoe+=box(-1.5,1.5,-2.3,2.3,8,9)-bore(.65,7,11)
    shoe+=box(-1.5,1.5,1.6,2.3,8,15)+box(-1.5,1.5,-1.4,2.3,14,15)
    pin=tube(.65,0,9)+tube(1.15,8.8,9.5)
    keeper=box(5.4,13,2.1,3.1,11,12.4)+box(11.2,13,1.3,3.9,11.4,15)
    def point(s):
        i=min(3,int(s));t=s-i
        a,b=NODES[i:i+2]
        return a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1])
    from functools import lru_cache
    @lru_cache(maxsize=512)
    def state(s):
        x,y=point(s)
        # Evaluate the floor under the circular follower footprint. The corner
        # floor drop is discrete. Use a flat-ended witness probe, sampled at the rim.
        heights=[]
        for j in range(32):
            a=2*pi*j/32; xx=x+.65*cos(a);yy=y+.65*sin(a)
            hit=track.ray_cast((xx,yy,6),(xx,yy,-3))
            heights.append(hit[0].position[2])
        z=max(heights)+.001  # mesh measurement resolution, not a manufacturing allowance
        return {**({"Lid keeper":keeper} if pid=="G03-010" else {}),"Cam housing":frame,"Entry cap":cap,"Axial carriage":sled.translate((0,y,0)),
                "Cross shoe":shoe.translate((x,y,0)),"Sprung follower":pin.translate((x,y,z)),
                "Follower spring":coil(.91,14-(z+9.5),.18,2).translate((x,y,z+9.5)),
                "Carriage spring":coil(1.25,16-(y+1.6),.22,2).rotate((-90,0,0)).translate((-8,1.6+y,6.7))}
    p=state(0)
    e=Pattern(pid,"Push-push cam latch" if pid=="G03-010" else "Push-push output actuator",p,
        "Alternate a retained and extended output on successive presses.",
        "Feed the carriage through the open end with its shoe and springs, then seat the two locating pegs of the entry cap. Capture the cap under the host cover.",
        "First press and release seats the follower at the central notch. A second press and release follows the other branch to the extended rest.",
        "The depressed output rests in the re-entrant notch under axial bias. A spring pushes the follower down each floor step.",
        "Check floor steps, follower tip, spring preload and branch choice through repeated operation.",
        hardware=("Follower spring","Carriage spring"),dependencies=() if pid=="G03-010" else ("G03-010",),section=(2,4),
        dimensions={"input_extrema_y_mm":[0,12,7,12,0],"track_nodes_xy_mm":NODES},
        unresolved="The prescribed path and reverse-step obstructions can be measured. Automatic branch selection under actual spring loads is unverified.")
    e.insert("Axial carriage",(0,-23,0),("Cam housing",))
    if pid=="G03-010":
        e.probe("Retained output blocks keeper withdrawal",keeper.translate((0,0,-.5)),state(2)["Axial carriage"])
        e.retention+=" The carriage tongue captures the lid keeper at the retained station and clears its footprint at the extended rest."
    seated_sled=sled.translate((0,7,0))
    e.travel("Seat cap with carriage depressed",lambda t:{"Cam housing":frame,"Axial carriage":seated_sled,
             "Entry cap":cap.translate((0,0,8*(1-t)))},kind="assembly",views=(0,1))
    for cycle in (1,2):
        for i,name in enumerate(("Press inward","Release to retained notch","Press again","Return to extended rest")):
            e.travel(f"{cycle}. {name}",lambda t,i=i:state(i+t),samples=17)
    for i,node in enumerate(NODES[:4]):
        prev=NODES[(i-1)%4];a=np.array(node);delta=np.array(prev)-a
        back=a+delta/np.linalg.norm(delta)*2.9
        probe=tube(.65,1.05,4.7,at=(*back,0))
        e.probe(f"Reverse ledge behind station {i+1}",probe,track)
    return e

