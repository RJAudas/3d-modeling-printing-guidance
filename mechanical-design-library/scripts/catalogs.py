"""Rebuild the intent index and registry from the gallery manifests."""
import json
from common import FILES,TITLES,ROOT,G01
from build import save
from validation_paths import GUIDE_ROOT

TERMS={
"G02":["serviceable lid, removable hinge pin","pinless pivot, snap hinge, no separate pin","detachable door, lifts off",
"long lid, distributed support","hidden hinge, concealed curved lid","one-piece fold, flexible web",
"holds any angle, adjustable drag","click stops, indexed angles","no assembly, captive printed pin",
"limit opening angle, hard stop","clear a raised rim, two axes"],
"G03":["slide to lock, bolt across seam","turns and locks, quarter turn","clicks shut, manual hook release",
"pull lid tight, toggle clamp","magnetic hold, gentle lift","pinch to open, two tabs","push and twist, bayonet",
"opens only if I press this, button-release catch","slam shut, spring-loaded catch","press once to retain, press again to release",
"tactile click, detent catch","removable side panel, captive wedge"],
"G04":["push a stem, captive button","spring return, momentary push","printed return, integral flexible button",
"rock either way, rocker switch","thumb slide, linear control","pivot trigger, lever arm","turn a dial, thumbwheel",
"button stays down until pressed again","turn a corner, right angle output","recessed button, prevent accidental presses"],
"G13":["drill through, pass a shaft","blind pocket, preserve the floor","hide the screw head, flat shoulder","flush conical screw head",
"adjust mounting position, long hole","hang on a screw, keyhole","trap a hex nut, side feed","heat-set insert, brass boss",
"capture magnet, cover the disc","make a hole easier to print sideways, teardrop","rectangular passage, shorter bridge",
"make a finger hole, thumb scoop","recessed button, shield the control","locate a faceplate, rebate","pass a plug, cable entry",
"component removal envelope, service keep-out"],
"A":["push-button enclosure latch, curved lid, no screws","interchangeable control, common indicator","sample coupons, compare hole profiles"]}
ROUTES=[
("A hinged cover must click shut and open only when pressed","A02 G03-008 G02-002","The recessed pad releases the lid hook. The structural collar continues to hold the walls."),
("Hide the hinge behind a thick rear rim","G02-005 G02-011","Start with the offset axis. Use two pivots when the rim needs an additional translation-like movement and the user can guide both axes."),
("Remove a long lid for service","G02-003 G02-004 G02-001","Allow room to lift the socket or extract the long pin. Compare bearing support and access."),
("Keep the lid at a chosen angle","G02-007 G02-008 G02-010","Choose adjustable drag, indexed positions or a hard end stop according to what must hold the lid."),
("A removable side panel needs hidden fasteners","J01 J07 G03-012 G13-012","Use a captive sliding seam, block back-out and provide a reachable release edge."),
("Draw a lid tight or rotate a tongue across the seam","G03-004 G03-002 G03-007","A toggle goes past centre into a stop. A cam tongue or bayonet blocks separation through rotation."),
("Close on contact, open by squeezing, or lift against a magnet","G03-009 G03-006 G03-005","Choose the release action first. Only the mechanical catches have a positive blocking shoulder."),
("Press once to stay down and again to release","G04-008 G03-010","Both applications use the same stepped cam. Test branch choice with the intended springs."),
("Recess a button to prevent accidental presses","G04-010 G13-013 G04-002","Match guard height and fingertip access to the target. Check the complete stem stroke and reset."),
("Redirect a finger press inside a shallow enclosure","G04-009 G04-006 A03","Inspect wedge travel or the lever output. Compare their installation space on the common panel."),
("Hide the screw head below a face","G13-003 G13-004 G13-008","Match a flat-shouldered head to the counterbore or a conical head to its included-angle seat."),
("Make a hole easier to print sideways","G13-010 G13-011 A04","Keep the shaft or passage envelope while changing the roof geometry. Compare the horizontal controls."),
("Make a finger hole or a service opening","G13-012 G13-015 G13-016","Check the whole finger, connector or extraction sweep and the material left behind the opening.")]
def dump(rel,lines):(ROOT/rel).write_text("\n".join(lines)+"\n",encoding="utf8")
def link(pid):
    if pid.startswith("J") or pid=="A01":return f"[{pid}](../joint-reference/joint-catalog.md)"
    group="A" if pid.startswith("A") else pid[:3]
    return f"[{pid}](galleries/{group}/catalog.md#{pid.lower()})"
def build(preserve_prior_pages=False):
    legacy=json.loads((G01/"joint-manifest.json").read_text(encoding="utf8"))
    allrows={k:dict(id=k,name=r["name"],gallery="G01",asset="../joint-reference/blender/joint-reference.blend",
        collection=r["master_collection"],source_manifest="../joint-reference/joint-manifest.json",source_key=k,
        canonical_ref=None,fit_status=r["fit_status"],evidence="../joint-reference/"+r["digital_evidence"]) for k,r in legacy.items()}
    top=["# Choose a mechanical design","",
    "Start with the intended motion, the direction that must be blocked, available installation space, release access and permitted hardware. For advice, name the pattern and the deciding tradeoff. For an edit, inspect its MASTER, sequence and evidence before adapting both mating surfaces to the target.","",
    "| What the user wants | Inspect | Deciding detail |","|---|---|---|"]
    top += ["| "+intent+" | "+" · ".join(link(pid) for pid in ids.split())+" | "+reason+" |" for intent,ids,reason in ROUTES]
    top+=["","## Browse the files","","| Gallery | Entries | Blender project |","|---|---:|---|",
         "| [G01 · Joints and connections](../joint-reference/joint-catalog.md) | 21 + A01 | [Joint reference](../joint-reference/blender/joint-reference.blend) |"]
    for g,title in TITLES.items():
        rows=json.loads((ROOT/f"galleries/{g}/manifest.json").read_text(encoding="utf8"))
        assert len(rows)==len(TERMS[g])
        top.append(f"| [{g} · {title}](galleries/{g}/catalog.md) | {len(rows)} | [Open project]({FILES[g]}.blend) |")
        page=[f"# {title}","",f"[Open the Blender project](../../{FILES[g]}.blend) · [Central selector](../../catalog.md) · [Engineering checks](../../validation/{g}-digital.json) · [Saved-file checks](../../validation/{g}-full-readback.json)","",
            "Append the named MASTER collection for unscaled working solids. The opening scene is an index. Numbered scenes show details, and Sequence scenes contain sampled poses. Source and evidence paths in the JSON manifest are relative to the library root.",""]
        for (pid,r),terms in zip(rows.items(),TERMS[g]):
            aliases=terms.split(", ")
            allrows[pid]={**r,"aliases":aliases}
            def refs():
                deps=[x for x in [r["canonical_ref"],*r["dependencies"]] if x]
                return ", ".join(deps) if deps else "Original fixture"
            page += [f'<a id="{pid.lower()}"></a>',"",f"## {pid} · {r['name']}","",r["intent"]+" Search terms include "+terms+".","",
                 f"- **Install.** {r['installation']}",f"- **Release.** {r['release']}",f"- **Retention.** {r['retention']}",f"- **Print.** {r['print_considerations']}",
                 f"- **Use in Blender.** Append `{r['collection']}`. {refs()}. [Construction source](../../{r['source']})",
                 f"- **Evidence.** {r['validation']['operation'].replace('_',' ')}. Fit {r['fit_status'].replace('_',' ')}. Physical test pending."]
            if r['variants']:page+=["- **Variants.** "+", ".join(r['variants'])+"."]
            if r['limitations']:page+=["- **Open question.** "+r['limitations']]
            page+=[""]
        if not preserve_prior_pages:dump(f"galleries/{g}/catalog.md",page)
    from phase2_guides import add_to_catalog
    add_to_catalog(allrows,top,link)
    for r in allrows.values():
        assert (ROOT/r['asset']).is_file()
        assert all(k in allrows for k in [*r.get("dependencies",[]),*([r["canonical_ref"]] if r["canonical_ref"] else [])])
    save(ROOT/"pattern-registry.json",dict(path_base="Library root",units="millimetres",
        external_roots={"Etsy Modeling":GUIDE_ROOT},patterns=allrows))
    top+=["","[Registry](pattern-registry.json) · [Using the scenes](README.md) · [Physical trials](validation/physical-trials.md) · [Roadmap](roadmap.md)"]
    dump("catalog.md",top)
if __name__=="__main__":build()

