"""Gallery metadata shared by the builders and the standard-library documentation tools."""
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
G01 = ROOT.parent / "joint-reference"

FILES = {"G02":"G02-hinges-and-pivots","G03":"G03-locks-latches-and-catches",
       "G04":"G04-buttons-and-actuators","G13":"G13-holes-cutouts-and-pockets","A":"phase1-assemblies"}
TITLES = {"G02":"Hinges and pivots","G03":"Locks, latches and catches","G04":"Buttons and actuators",
        "G13":"Holes, cutouts and pockets","A":"Mechanical assemblies"}

GROUPS = {
    "G05": ("Slides and linear guides", "slides"), "G06": ("Springs and compliant mechanisms", "springs"),
    "G07": ("Ratchets, detents and indexing", "indexing"), "G14": ("Structural reinforcement", "reinforcement"),
    "G15": ("Fasteners and hardware integration", "hardware"), "G16": ("Mounting and attachment systems", "mounts"),
    "G17": ("Ergonomics and user interaction", "grips"), "G18": ("Printability and manufacturing patterns", "manufacturing"),
}


def filename(group):
    return group + "-" + GROUPS[group][0].lower().replace(",", "").replace(" ", "-")


def read(path):
    return json.loads(path.read_text(encoding="utf8"))


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf8")


def catalog_path(pid):
    if pid.startswith("J") or pid == "A01":
        return G01 / "joint-catalog.md"
    group = "A" if pid.startswith("A") else pid[:3]
    return ROOT / "galleries" / group / "catalog.md"


def catalog_link(pid, relative_to=ROOT, label=None):
    target = Path(os.path.relpath(catalog_path(pid), relative_to)).as_posix()
    return f"[{label or pid}]({target}#{pid.lower()})"


def master_record(rows, key):
    master = rows[key]
    visited = set()
    while master.get("canonical_ref"):
        if master["id"] in visited:
            raise ValueError(f"Canonical reference cycle at {master['id']}")
        visited.add(master["id"])
        master = rows[master["canonical_ref"]]
    return master
