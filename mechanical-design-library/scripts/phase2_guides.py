"""Publish Phase 2 entries into the existing catalog and illustrated scene manifest."""
import json
import re
from phase2_common import ROOT, GROUPS, filename
from build import save

INTENTS={
"G05":("Guide a block back and forth or stop it at the end","G05-001 G05-002 G05-003 G05-006","Choose open-top or cross-axis capture, then determine whether an end stop is needed."),
"G06":("Make this piece flex and spring back","G06-001 G06-002 G06-003 G06-004 G06-005 G06-006","Select the fixed ends and deflection direction. Material and cycle life require a trial."),
"G07":("Let a slider go one way, make a wheel click, or hold until I pull a pin","G07-001 G07-002 G07-003 G07-004 G07-005 G07-006","Ratchets block an engaged flank. Rounded detents need bias. A pin must withdraw before repositioning."),
"G14":("Stiffen a plate, brace a corner or reinforce a screw post","G14-001 G14-002 G14-003 G14-004 G14-005 G14-006","Follow the expected load direction and preserve access around the added section."),
"G15":("Seat a brass insert, keep a nut from turning or locate a bearing","G15-001 G15-002 G15-003 G15-006","Match the actual hardware, installation direction, surrounding material and tool access."),
"G16":("Hang a plate on a screw, edge, cleat, rail or magnetic face","G16-001 G16-002 G16-003 G16-004 G16-005 G16-006","Check which direction supports the load and which motion deliberately releases the plate."),
"G17":("Give the user a grippy edge or somewhere to pull","G17-001 G17-002 G17-003 G17-004 G17-005 G17-006","Choose for turning, pulling or locating by touch. Check the contact surfaces in the print."),
"G18":("Print a sideways hole, bridge a slot, or avoid support under a ledge","G18-001 G18-002 G18-003 G18-004 G18-005 G18-006","Inspect the print pose, supported perimeter and cleanup access before changing a functional surface.")}
DESCRIPTIONS={
"G05":"Compare freely lifting and captive carriages, round and square guides, and an integral end stop.",
"G06":"Inspect fixed ends, clear spans and bend directions on six exposed flexures. Displaced shapes illustrate the intended motion.",
"G07":"Compare an engaged tooth flank, a rounded detent and a removable pin as ways to restrict motion or select a position.",
"G14":"Compare six reinforced samples with their plain controls and trace how each changes the section under load.",
"G15":"Inspect the installation path, bearing face and service access around inserts, nuts, bolts, magnets, pins and bearings.",
"G16":"Follow the installation and removal paths for gravity-supported, captured and magnetically held plates.",
"G17":"Compare surfaces for turning, pulling and finding a control by touch.",
"G18":"Inspect print direction, unsupported regions and access for cleanup on six manufacturing examples."}

def read(group):
    return json.loads((ROOT/"galleries"/group/"manifest.json").read_text(encoding="utf8"))

def table(g):
    return f"| [{g} · {GROUPS[g][0]}](#{g.lower()}) | [{filename(g)}.blend](mechanical-design-library/{filename(g)}.blend) | 7 |"

def detail_catalog(g,rows):
    evidence=json.loads((ROOT/"validation"/(g+"-digital.json")).read_text(encoding="utf8"))
    text=[f"# {GROUPS[g][0]}","",DESCRIPTIONS[g],"",
          f"[Open the gallery](../../{filename(g)}.blend) · [Intent catalog](../../catalog.md) · [Illustrated scenes](../../../README.md#{g.lower()})",""]
    for pid,r in rows.items():
        text += [f'<a id="{pid.lower()}"></a>',"",f"## {pid} · {r['name']}","",r["intent"],"",
                 f"- **Use and access** {r['installation']}",
                 f"- **Constraints and removal** {' '.join(x for x in (r['release'],r['retention']) if x)}",
                 f"- **Print pose and failure points** {r['print_considerations']}"]
        dims=[f"{k.replace('_',' ')} = {val}" for k,val in r["dimensions"].items() if k!="source"]
        if dims:text.append("- **Nominal inputs** "+" · ".join(dims)+".")
        elif r["export_parts"]:
            part=r["export_parts"][0];bounds=evidence[pid]["master_meshes"][part]["bounds_mm"]
            sizes=" × ".join(f"{bounds[i+3]-bounds[i]:.2f}".rstrip('0').rstrip('.') for i in range(3))
            text.append(f"- **Nominal size** {part} measures {sizes} mm along X, Y and Z. The canonical source defines its profile.")
        if r["dimensions"].get("source"):text.append("- **Hardware specification** [Manufacturer drawing]("+r["dimensions"]["source"]+")")
        if r["nonprintable_proxies"]:text.append("- **Hardware or inspection gauges** "+" · ".join(r["nonprintable_proxies"])+".")
        master=f"[{r['collection']}](../../{r['asset']})"
        text += [f"- **Editable geometry** {master}. "+(f"Local study of {r['canonical_ref']}." if r["canonical_ref"] else "Native master."),
                 "- **Lookup terms** "+" · ".join(r["aliases"])+".",
                 f"- **Fit and evidence** {r['fit_status'].replace('_',' ')}. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../{r['evidence']}) · [Saved-file checks](../../validation/{g}-full-readback.json). Physical testing pending."]
        if r["dependencies"]:
            def target(i):
                return f"../../../joint-reference/joint-catalog.md" if i.startswith("J") else f"../{i[:3]}/catalog.md#{i.lower()}"
            text.append("- **Related geometry** "+" · ".join(f"[{i}]({target(i)})" for i in r["dependencies"])+".")
        if r["limitations"]:text.append("- **Open question** "+r["limitations"])
        text+=[""]
    (ROOT/"galleries"/g/"catalog.md").write_text("\n".join(text)+"\n",encoding="utf8")

def add_to_catalog(allrows,top,link):
    if not any((ROOT/"galleries"/g/"manifest.json").exists() for g in GROUPS):return
    extra=[]
    for g,(title,_) in GROUPS.items():
        rows=read(g);assert len(rows)==6 and set(allrows).isdisjoint(rows)
        allrows.update(rows);detail_catalog(g,rows)
        intent,ids,reason=INTENTS[g];extra.append("| "+intent+" | "+" · ".join(link(i) for i in ids.split())+" | "+reason+" |")
        top.append(f"| [{g} · {title}](galleries/{g}/catalog.md) | 6 | [Open project]({filename(g)}.blend) |")
    extra.extend(["| Make two sleeves extend without rotating | "+link("G05-005")+" | Square faces constrain rotation while the axial ends remain accessible. |",
                  "| Let a sleeve rotate as well as slide | "+link("G05-004")+" | The round rod allows both motions. |",
                  "| Reorient a split component for printing | "+link("G18-005")+" · "+link("J18")+" | Inspect the lap and both new bed faces. |"])
    first=top.index("|---|---:|---|")+1
    top[first:]=sorted(top[first:],key=lambda line:(not line.startswith("| [G"),line))
    at=top.index("## Browse the files")-1;top[at:at]=extra

def illustrated(g):
    rows=read(g);asset=f"mechanical-design-library/{filename(g)}.blend";preview=f"scene-previews/{g}/"
    lines=[f'<a id="{g.lower()}"></a>',"",f"## {g} · {GROUPS[g][0]}","",f"[Open the Blender file]({asset}) · [Design notes](mechanical-design-library/galleries/{g}/catalog.md)",""," | ".join(f"[{i[-3:]} · {r['name']}](#{i.lower()})" for i,r in rows.items()),"",
           f'<a id="{g.lower()}-overview"></a>',"",f"### 00 · {GROUPS[g][0]}","",DESCRIPTIONS[g],"",f"[![{g} overview in Blender]({preview}overview.webp)]({preview}overview.webp)",""]
    for i,r in rows.items():
        lines.extend([f'<a id="{i.lower()}"></a>',"",f"### {i} · {r['name']}","",r["intent"]+" "+r["installation"],"",
                      "**Parts** "+" · ".join(r["export_parts"]),""])
        if r["nonprintable_proxies"]:lines+=["**Hardware or gauges** "+" · ".join(r["nonprintable_proxies"]),""]
        if r["canonical_ref"]:lines += [f"**Canonical master** [{r['canonical_ref']}](#{r['canonical_ref'].lower()})",""]
        lines += [f"[![{i} {r['name']} in Blender]({preview}{i}.webp)]({preview}{i}.webp)",""]
    return "\n".join(lines+["[Back to gallery index](#blender-scene-manifest)","",""])

def root_guide():
    path=ROOT.parent/"README.md";body=path.read_text(encoding="utf8")
    start="<!-- phase2-gallery-sections -->";end="<!-- end-phase2-gallery-sections -->"
    if start in body:body=body[:body.index(start)]+body[body.index(end)+len(end):].lstrip("\n")
    body="\n".join(l for l in body.split("\n") if not any(l.startswith(f"| [{g} ·") for g in GROUPS))
    body=re.sub(r"Explore how printed parts join, pivot.*?full-resolution image\.","Explore printed joints, mechanisms, hardware seats, mounts, grips and manufacturing features. The 14 Blender files contain 136 illustrated scenes. Choose a gallery, then a scene to see its parts and full-resolution image.",body,count=1)
    before="| [G13 ·";idx=body.index(before);body=body[:idx]+"\n".join(table(g) for g in GROUPS if g<"G13")+"\n"+body[idx:]
    before="| [Phase 1 ·";idx=body.index(before);body=body[:idx]+"\n".join(table(g) for g in GROUPS if g>"G13")+"\n"+body[idx:]
    body=body.rstrip()+"\n\n"+start+"\n\n"+"".join(illustrated(g) for g in GROUPS)+end+"\n"
    path.write_text(body,encoding="utf8")

if __name__=="__main__":root_guide()

