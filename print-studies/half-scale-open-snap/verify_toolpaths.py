"""Intersect extruded G-code paths with local sections through the lock members."""
from collections import defaultdict
import json
import re
from zipfile import ZipFile
from build_study import OUT, SITES, CODES, PARTS
from slice_trials import NAMES, PLACEMENTS, CENTER

PARAM = re.compile(rb"([XYE])([-+]?(?:\d*\.\d+|\d+))")
STATIONS = {
    "control": {s: (2.7,) for s in SITES},
    "round": {s: (-3.1, 2.7) for s in SITES},
    "hybrid": {"Front": (2.7,), "Back": (-16.3, 16.3)},
}


def paths(code):
    with ZipFile(OUT/(NAMES[code]+".3mf")) as archive:
        gcode = archive.read("Metadata/plate_1.gcode")
        settings = json.loads(archive.read("Metadata/project_settings.config"))
    offset = [float(n) for n in settings["extruder_offset"][0].split("x")]
    crossings = defaultdict(list)
    x = y = layer = 0.
    width = .42
    part = role = ""
    for line in gcode.splitlines():
        if line.startswith(b"; Z_HEIGHT:"):
            layer = float(line.split(b":")[1])
        elif line.startswith(b"; printing object "):
            part = line[18:].split(b" id:")[0].decode()
        elif line.startswith(b"; stop printing object"):
            part = ""
        elif line.startswith(b"; start printing object, unique label id:"):
            part = PARTS[int(line.rsplit(b":", 1)[1])-1]
        elif line.startswith(b"; FEATURE:"):
            role = line.split(b":")[1].strip()
        elif line.startswith(b"; LINE_WIDTH:"):
            width = float(line.split(b":")[1])
        elif line.startswith((b"G0 ", b"G1 ")):
            p = dict(PARAM.findall(line))
            xx, yy = float(p.get(b"X", x)), float(p.get(b"Y", y))
            if part in PARTS and (xx != x or yy != y) and float(p.get(b"E", 0)) > 0 and role not in (b"Custom", b"Skirt", b"Brim", b"Prime tower"):
                px, py, bottom = PLACEMENTS[PARTS.index(part)]
                h = round(layer+bottom, 2)
                if .2 <= h <= 8.6:
                    for site, stations in STATIONS[code].items():
                        (ox, oy), (rx, ry), (tx, ty) = SITES[site]
                        ox += px-CENTER[0]-offset[0]
                        oy += py-CENTER[1]-offset[1]
                        a, b = (x-ox)*tx+(y-oy)*ty, (xx-ox)*tx+(yy-oy)*ty
                        for station in stations:
                            if min(a,b) <= station < max(a,b):
                                u = (station-a)/(b-a)
                                r = (x+(xx-x)*u-ox)*rx+(y+(yy-y)*u-oy)*ry
                                if -2.4 < r < 8.0:
                                    crossings[part, site, station, h].append((r, width))
            x, y = xx, yy
    return crossings


def main():
    report = {}
    for code in CODES:
        edges = paths(code)
        samples = {}
        for site, stations in STATIONS[code].items():
            for station in stations:
                journal = code == "hybrid" and site == "Back"
                rounded = code == "round" or journal
                lo, hi = (3.4, 5.8) if journal else (-1.21, .29)
                shank = edges["Wall ring", site, station, 1. if rounded else 3.]
                tracks = sorted({round(r, 3) for r, width in shank if lo < r < hi})
                assert len(tracks) >= 3, (code, site, tracks)
                # Make the occupied side of the keeper positive in both mirrored sections.
                sign = -1 if journal else 1
                def extent(part, bottom, top, outer):
                    points = [sign*r + (width/2 if outer else -width/2)
                              for (name, s, t, z), crossings in edges.items()
                              if (name, s, t) == (part, site, station) and bottom <= z <= top
                              for r, width in crossings if not journal or r > 2.15]
                    return (max if outer else min)(points)
                bead = extent("Wall ring", 3.2 if rounded else 7.4, 3.8 if rounded else 8.2, True)
                tip = extent("Lid ring", 1.2 if rounded else 4., 1.8 if rounded else 6.8, False)
                undercut = round(bead-tip, 3)
                assert .45 < undercut < 2., (code,site,station,undercut,tracks)
                samples[f"{site} at {station:+g} mm"] = dict(stem_paths=len(tracks),sliced_retaining_overlap_mm=undercut)
        report[code] = samples
    (OUT/"toolpath-results.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()

