"""Measure the application-specific interfaces and bounds on the canonical generated solids."""
from common import *
from demos import chest,actuator_panel
from build import save
def check():
    e=chest()
    walls={n:s for n,s in e.parts.items() if n not in ("Lid","Collar")}
    envelope=e.tools["Storage envelope"]
    protected=box(-48,9,-45,45,0,55)
    cs={}
    for phase in (p for p in e.travels if p.kind=="operation"):
        worst=0;change=0;clearance=0
        initial=phase.pose(0)["Collar"]^protected
        for t in np.linspace(0,1,51):
            p=phase.pose(float(t))
            worst=max(worst,*[(s^envelope).volume() for s in p.values()])
            c=p["Collar"]^protected
            change=max(change,(c-initial).volume()+(initial-c).volume())
            clearance=max(clearance,*[(p["Lid"]^s).volume() for s in walls.values()])
        # Structural clip zone includes the independent front/back J21 hooks.
        cs[phase.name]=dict(samples=51,storage_intrusion_mm3=round(worst,6),structural_zone_difference_mm3=round(change,6),lid_wall_overlap_mm3=round(clearance,6))
        assert max(worst,change,clearance)<EPS,(phase.name,cs[phase.name])
    p=actuator_panel();panel={}
    for phase,driver in zip((s for s in p.travels if s.kind=="operation"),("Plunger","Plunger","Moving leaf","Output follower")):
        measured=[];touch=[]
        for t in np.linspace(0,1,25):
            d=phase.pose(float(t));head=d["Output witness"]
            measured.append(head.bounding_box()[5])
            touch.append((head.translate((0,0,.1))^d[driver]).volume())
        assert min(touch)>EPS and max(measured)-min(measured)>1,(phase.name,min(touch),measured)
        panel[phase.name]=dict(samples=25,driver=driver,witness_stroke_mm=round(max(measured)-min(measured),4),
            minimum_engagement_in_0_1mm_test_displacement_mm3=round(min(touch),6),returns_to_start=abs(measured[0]-measured[-1])<EPS)
    save(ROOT/"validation/application-interfaces.json",dict(A02=cs,A03=panel))
if __name__=="__main__":check()

