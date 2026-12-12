"""Rebuild the intent index and registry from the gallery manifests."""
from library import FILES, G01, GROUPS, ROOT, TITLES, catalog_link, filename, master_record, read, save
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

SECTIONS = {
    "Join and release": [
        ("Slide panels together", "J01 J07", "A dovetail blocks lift. Add the snap if the seam must also resist sliding back out."),
        ("Keep walls locked with the lid open", "A01 J21", "Retain the walls independently of the lid. Check how the last wall enters."),
        ("Fit a removable lid", "G02-002 G02-003", "Use a flexible socket for push-on assembly or leave room to lift a hinge off its pin."),
        ("Clear a thick rim", "G02-005 G02-011", "Try one offset axis first. Two axes need room for the link to swing."),
        ("Hold a lid open", "G02-007 G02-008", "Friction allows continuous adjustment. Detents give distinct positions."),
        ("Push to open a cover", "G03-008 A02", "The pad must retract the hook far enough for the lid to swing clear."),
        ("Draw two faces tight", "G03-004 G03-002", "A toggle draws the seam together. Check the sweep behind a rotating cam."),
        ("Close on contact", "G03-009 G03-005", "A shoulder blocks opening until released. A magnetic catch opens under a pull."),
    ],
    "Guide and index": [
        ("Keep a carriage on a track", "G05-002 G05-006", "The undercut blocks lift. An end stop limits travel along the rail."),
        ("Extend a sleeve", "G05-004 G05-005", "A round rod permits rotation. Square faces keep the ends aligned."),
        ("Permit only forward motion", "G07-001 G07-002", "Choose a straight or circular path. Leave room to lift the pawl for reset."),
        ("Select a repeatable position", "G07-004 G07-005", "A detent can ride out under torque. A pin must withdraw before movement."),
        ("Return after a press", "G04-003 G06-001", "Leave room for deflection and test the printed root over repeated cycles."),
        ("Press once to hold, again to release", "G03-010 G04-008", "The stepped path needs a follower that takes the right branch under spring load."),
        ("Redirect a finger press", "G04-009 A03", "Check sideways travel and space for the actuator behind the panel."),
    ],
    "Reinforce and mount": [
        ("Stiffen a wall or corner", "G14-001 G14-002", "Run a rib along the span or brace the angle with a gusset."),
        ("Add a reusable thread", "G15-001 G15-002", "Allow axial access for heat setting or side access for loading the nut."),
        ("Hide a screw head", "G13-003 G13-004", "Match a flat shoulder to a counterbore and a conical head to a countersink."),
        ("Locate a pin or bearing", "G15-005 G15-006", "Check support around the seat and access for withdrawal."),
        ("Hang a removable plate", "G16-001 G16-002", "Leave enough lift to clear the cleat or move the screw head back to the opening."),
        ("Mount without vertical clearance", "G16-004 G16-006", "A rail needs end access. A magnet needs a suitable target and a pull test."),
    ],
    "Print and handle": [
        ("Print a sideways opening", "G18-001 G13-011", "Change the roof while preserving the shaft or connector envelope."),
        ("Avoid support under a ledge", "G18-002 G18-005", "Check room for a chamfer or split the part to give each half a bed face."),
        ("Span a gap", "G18-003 G18-004", "Test the bridge length or leave access to remove a sacrificial layer."),
        ("Protect a button", "G04-010 G13-013", "Check fingertip access and the full stroke inside the guard."),
        ("Provide a finger hold", "G17-004 G17-005", "A loop needs projection space. A recessed grip needs backing material."),
        ("Turn by hand", "G17-001 G17-003", "Compare fingertip contact on ribs with the sweep of a wider grip."),
    ],
}


def write_page(path, lines):
    path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf8")


def selector(patterns, galleries):
    page = ["# Choose a mechanical design", "",
            "Start with the motion you need. Check how each option goes together and what keeps it in place.", "",
            " · ".join(f"[{s}](#{s.lower().replace(' ', '-')})" for s in [*SECTIONS, "Browse the files"]), ""]
    for heading, routes in SECTIONS.items():
        page += [f"## {heading}", "", "| Goal | Compare | What decides it |", "|---|---|---|"]
        for goal, choices, detail in routes:
            links = [catalog_link(pid, label=patterns[pid]["name"]) for pid in choices.split()]
            page.append(f"| {goal} | {' · '.join(links)} | {detail} |")
        page.append("")
    page += ["## Browse the files", "",
             "Select a gallery for its design notes or open the illustrated scenes to see the parts together.", "",
             "| Gallery | Studies | Scenes | Blender project |", "|---|---:|---|---|",
             "| [G01 · Joints and connections](../joint-reference/joint-catalog.md) | 21 + A01 | [View](../GALLERY.md#g01) | [Open project](../joint-reference/blender/joint-reference.blend) |"]
    for g in sorted(galleries, key=lambda name: (name == "A", name)):
        title, asset, rows = galleries[g]
        anchor = "assemblies" if g == "A" else g.lower()
        label = "A02–A04" if g == "A" else g
        page.append(f"| [{label} · {title}](galleries/{g}/catalog.md) | {len(rows)} | [View](../GALLERY.md#{anchor}) | [Open project]({asset}.blend) |")
    page += ["", "[Find by ID](README.md#find-a-pattern) · [Registry](pattern-registry.json) · [Physical trials](validation/physical-trials.md) · [Roadmap](roadmap.md)"]
    write_page(ROOT / "catalog.md", page)


def dimension(key, value):
    label, _, unit = key.rpartition("_")
    suffix = {"mm": " mm", "deg": "°", "degrees": "°"}.get(unit)
    if suffix is None:
        label, suffix = key, ""
    if isinstance(value, list) and key in {"ID_OD_width_mm", "opening_width_height_mm", "flange_mm", "magnet_OD_thickness_mm", "demo_target_OD_thickness_mm"}:
        value = " × ".join(map(str, value))
    return f"{label.replace('_', ' ')} {value}{suffix}"


def inputs(row, evidence):
    dims = row["dimensions"]
    items = [dimension(k, v) for k, v in dims.items() if k != "source"]
    if "source" in dims:
        items.append(f"[Manufacturer drawing]({dims['source']})")
    if not items and row["export_parts"]:
        part = row["export_parts"][0]
        bounds = evidence["master_meshes"][part]["bounds_mm"]
        size = " × ".join(f"{bounds[i+3]-bounds[i]:.2f}".rstrip("0").rstrip(".") for i in range(3))
        return f"{part} measures {size} mm along X, Y and Z."
    return " · ".join(items)


def detail_catalog(group, title, asset, rows, patterns):
    directory = ROOT / "galleries" / group
    folder = "assemblies" if group == "A" else group
    evidence = read(ROOT / "validation" / f"{group}-digital.json")
    page = ['<a id="studies"></a>', "", f"# {title}", "",
            f"[Open the Blender project](../../{asset}.blend) · [Choose by function](../../catalog.md) · "
            f"[Illustrated scenes](../../../GALLERY.md#{folder.lower()}) · [Verification](#verification)", "",
            " · ".join(f"[{r['name']}](#{pid.lower()})" for pid, r in rows.items()), "",
            "Dimensions are nominal. [Check fit and print orientation](../../README.md#read-the-evidence) before use. Physical trials are pending.", ""]
    if group == "G06":
        page += ["Displaced shapes illustrate motion. Test return force, fatigue and allowable deflection on a printed part.", ""]
    for pid, row in rows.items():
        master = master_record(patterns, pid)
        name = row["name"]
        preview = f"../../../scene-previews/{folder}/{pid}.webp"
        append = f"**Append** [{master['collection']}](../../{master['asset']})"
        if master["id"] != pid:
            source = master["gallery"]
            origin = "Joint reference" if source == "G01" else TITLES.get(source) or GROUPS[source][0]
            append += " from " + catalog_link(master["id"], directory, f"{source} · {origin}")
        page += [f'<a id="{pid.lower()}"></a>', "", f"## {pid} · {name}", "",
                 row["intent"], "", append, "",
                 f"[![{pid} · {name} in Blender]({preview})]({preview})", ""]
        notes = {"Use": row["installation"], "Release": row["release"], "Retention": row["retention"],
                 "Print": row["print_considerations"], "Nominal": inputs(row, evidence[pid]),
                 "Hardware or gauges": " · ".join(row["nonprintable_proxies"]),
                 "Variants": " · ".join(row["variants"])}
        if row["fit_status"] not in {"unresolved", "not_applicable"}:
            notes["Fit"] = row["fit_status"].replace("_", " ")
        if group != "G06" and not row["limitations"].startswith("Nominal contact datums only."):
            notes["Check"] = row["limitations"]
        seen = {"", "Functional seating and access are shown against the cut sample."}
        for label, value in notes.items():
            if value not in seen:
                page.append(f"- **{label}** {value}")
                seen.add(value)
        links = [catalog_link(k, directory) for k in row["dependencies"] if k != master["id"]]
        links += [f"[Construction](../../{row['source']})", f"[Scene](../../../GALLERY.md#{pid.lower()})", "[Back to studies](#studies)"]
        page += ["", " · ".join(links), ""]
    page += ["## Verification", "",
             f"[Manifest](manifest.json) · [Geometry and motion](../../validation/{group}-digital.json) · "
             f"[Blender readback](../../validation/{group}-full-readback.json) · [Trial procedures](../../validation/physical-trials.md)"]
    write_page(directory / "catalog.md", page)


def build():
    joints = read(G01 / "joint-manifest.json")
    patterns = {
        key: dict(id=key, name=row["name"], gallery="G01", asset="../joint-reference/blender/joint-reference.blend",
                  collection=row["master_collection"], source_manifest="../joint-reference/joint-manifest.json", source_key=key,
                  canonical_ref=None, fit_status=row["fit_status"], evidence="../joint-reference/" + row["digital_evidence"])
        for key, row in joints.items()
    }
    galleries = {}
    for group in [*TITLES, *GROUPS]:
        rows = read(ROOT / "galleries" / group / "manifest.json")
        if group in TERMS:
            title, asset = TITLES[group], FILES[group]
            for row, terms in zip(rows.values(), TERMS[group], strict=True):
                row["aliases"] = terms.split(", ")
        else:
            title, asset = GROUPS[group][0], filename(group)
            assert len(rows) == 6
        assert patterns.keys().isdisjoint(rows)
        patterns.update(rows)
        galleries[group] = title, asset, rows
    for row in patterns.values():
        assert (ROOT / row["asset"]).is_file()
        assert all(k in patterns for k in row.get("dependencies", []))
    for group, (title, asset, rows) in galleries.items():
        detail_catalog(group, title, asset, rows, patterns)
    selector(patterns, galleries)
    save(ROOT / "pattern-registry.json", dict(path_base="Library root", units="millimetres",
                                             external_roots={"Etsy Modeling": GUIDE_ROOT}, patterns=patterns))


if __name__ == "__main__":
    build()
