"""Update the Phase 2 image sections in the scene gallery."""
import re

from library import GROUPS, ROOT, catalog_link, filename, master_record, read as read_json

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
    return read_json(ROOT / "galleries" / group / "manifest.json")


def table(g):
    return f"| [{g} · {GROUPS[g][0]}](#{g.lower()}) | [{filename(g)}.blend](mechanical-design-library/{filename(g)}.blend) | 7 |"

def illustrated(g):
    rows=read(g);asset=f"mechanical-design-library/{filename(g)}.blend";preview=f"scene-previews/{g}/"
    lines=[f'<a id="{g.lower()}"></a>',"",f"## {g} · {GROUPS[g][0]}","",f"[Open the Blender file]({asset}) · [Design notes](mechanical-design-library/galleries/{g}/catalog.md)",""," · ".join(f"[{i[-3:]} · {r['name']}](#{i.lower()})" for i,r in rows.items()),"",
           f'<a id="{g.lower()}-overview"></a>',"",f"### 00 · {GROUPS[g][0]}","",DESCRIPTIONS[g],"",f"[![{g} overview in Blender]({preview}overview.webp)]({preview}overview.webp)",""]
    for i,r in rows.items():
        lines.extend([f'<a id="{i.lower()}"></a>',"",f"### {i} · {r['name']}","",r["intent"]+" "+r["installation"],"",
                      "**Parts** "+" · ".join(r["export_parts"]),""])
        if r["nonprintable_proxies"]:lines+=["**Hardware or gauges** "+" · ".join(r["nonprintable_proxies"]),""]
        lines += [f"[![{i} {r['name']} in Blender]({preview}{i}.webp)]({preview}{i}.webp)",""]
    return "\n".join(lines+["[Back to gallery index](#blender-scene-manifest)","",""])

def scene_links(match, patterns):
    """Keep the hand-written captions, and put the append target just above each image."""
    pid = match["id"]
    master = master_record(patterns, pid)
    asset = (ROOT / master["asset"]).resolve().relative_to(ROOT.parent).as_posix()
    notes = catalog_link(pid, ROOT.parent, "Study notes")
    return f"{notes} · Append [{master['collection']}]({asset})\n\n" + match["image"]


def update_gallery():
    path = ROOT.parent / "GALLERY.md"
    body = path.read_text(encoding="utf8")
    patterns = read_json(ROOT / "pattern-registry.json")["patterns"]
    # The groups share the same order in the navigation table and the gallery.
    for anchor, groups in (("g13", ["G05", "G06", "G07"]),
                           ("assemblies", ["G14", "G15", "G16", "G17", "G18"])):
        start = f"<!-- phase2-before-{anchor} -->"
        end = f"<!-- end-phase2-before-{anchor} -->"
        before, block = body.split(start)
        _, after = block.split(end)
        body = before + start + "\n\n" + "".join(illustrated(g) for g in groups) + end + after
        for group in groups:
            body, count = re.subn(rf"^\| \[{group} · .*?$", table(group), body, flags=re.M)
            assert count == 1, group

    image = r"(?P<image>^\[!\[.*?\]\(scene-previews/[^/]+/(?P<id>[AGJ0-9-]+)\.webp\).*$)"
    links = r"(?:^\[Study notes\].*\n\n)?"
    body, count = re.subn(links + image, lambda m: scene_links(m, patterns), body, flags=re.M)
    assert count == len(patterns)
    path.write_text(body, encoding="utf8")


if __name__ == "__main__":
    update_gallery()
