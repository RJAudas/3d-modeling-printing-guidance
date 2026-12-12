"""Find a study, its canonical Blender collection and the evidence for adapting it."""
import argparse
import json
import re
import sys

from catalogs import SECTIONS
from library import G01, ROOT, catalog_path, master_record, read

REPO = ROOT.parent


def repo_path(path):
    return path.resolve().relative_to(REPO).as_posix()


def load_patterns():
    """Read the joint metadata through the registry's source pointers, without copying it into a second index."""
    rows = read(ROOT / "pattern-registry.json")["patterns"]
    joints = read(G01 / "joint-manifest.json")
    for key, row in rows.items():
        if row["gallery"] == "G01":
            joint = joints[row["source_key"]]
            row.update(
                intent=joint["use"], aliases=joint["aliases"].split(", "),
                installation=joint["access"], retention=joint["retention"],
                limitations=joint["limitation"], print_considerations=joint["print_note"],
                export_parts=[name.removeprefix(row["collection"] + " ") for name in joint["objects"]],
                variants=joint["variants"], source="../joint-reference/scripts/examples.py",
                validation={"geometry": joint["digital_status"], "physical": joint["physical_status"]},
            )
    return rows


def resolve(rows, key):
    """The study file and the file to append can differ in both generations of aliases."""
    row = rows[key]
    master = master_record(rows, key)
    group = row["gallery"]
    folder = "assemblies" if group == "A" else group
    return {
        "id": key, "name": row["name"], "intent": row["intent"],
        "study_file": repo_path(ROOT / row.get("study_asset", row["asset"])),
        "scene": row.get("study_scene", f"{key} · {row['name']}"),
        "gallery": f"GALLERY.md#{key.lower()}",
        "preview": f"scene-previews/{folder}/{key}.webp",
        "notes": repo_path(catalog_path(key)) + "#" + key.lower(),
        "master_id": master["id"], "master_file": repo_path(ROOT / master["asset"]),
        "collection": master["collection"], "parts": master["export_parts"],
        "hardware_or_gauges": master.get("nonprintable_proxies", []),
        "variants": master["variants"], "dimensions": row.get("dimensions", {}),
        "installation": row["installation"], "retention": row["retention"],
        "release": row.get("release", ""), "print": row["print_considerations"],
        "fit": row["fit_status"], "limitations": row.get("limitations") or master.get("limitations", ""),
        "validation": row["validation"],
        "evidence": repo_path(ROOT / row["evidence"]),
        "master_evidence": repo_path(ROOT / master["evidence"]),
        "source": repo_path(ROOT / master["source"]),
        "dependencies": row.get("dependencies", []),
    }


def words(phrase):
    tokens = set(re.findall(r"[a-z0-9]+", phrase.lower())) - {
        "a", "an", "the", "to", "this", "that", "for", "of", "with", "my", "i", "want", "and", "it", "how", "do", "make", "into"
    }
    # Compare common plural and singular forms without changing IDs or source labels.
    return {re.sub(r"(ch|sh|ss|x)es$", r"\1", token) if token.endswith(("ches", "shes", "sses", "xes"))
            else token[:-1] if len(token) > 3 and token.endswith("s") and not token.endswith(("ss", "us"))
            else token for token in tokens}


def search(rows, query, limit):
    exact = query.upper().strip()
    if exact in rows:
        return [exact]
    if exact in {row["gallery"] for row in rows.values()}:
        return [key for key, row in rows.items() if row["gallery"] == exact]
    terms = words(query)
    if not terms:
        return []
    # Use the same curated comparisons as the selector when the goal matches.
    for section in SECTIONS.values():
        for goal, choices, _ in section:
            if terms == words(goal):
                return choices.split()[:limit]
    ranked = []
    for key, row in rows.items():
        title = words(row["name"])
        labels = title | words(" ".join(row["aliases"]))
        context = words(row["intent"] + " " + row["retention"])
        matched = terms & (labels | context)
        if not matched or (not terms & labels and matched != terms):
            continue
        score = (len(matched), len(terms & labels), len(terms & title), -len(title))
        ranked.append((key, score))
    ranked.sort(key=lambda item: item[1], reverse=True)
    if not ranked:
        return []
    coverage, label_hits = ranked[0][1][:2]
    return [key for key, score in ranked[:limit] if score[0] == coverage and (not label_hits or score[1])]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="+", help="Pattern ID, gallery ID or search words")
    parser.add_argument("--json", action="store_true", help="Print a JSON array with repository-relative paths")
    parser.add_argument("--limit", type=int, default=5, help="Maximum keyword matches (default 5)")
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit must be positive")
    query = " ".join(args.query)
    rows = load_patterns()
    matches = [resolve(rows, key) for key in search(rows, query, args.limit)]
    if args.json:
        print(json.dumps(matches, indent=2))
    elif not matches:
        print("No match. Try an ID such as J13, a gallery such as G15 or a shorter search.", file=sys.stderr)
    else:
        for item in matches:
            print(f"{item['id']} · {item['name']} — {item['intent']}")
            if len(matches) == 1:
                print(f"  Study   {item['study_file']}  /  {item['scene']}")
                print(f"  Append  {item['master_file']}  /  {item['collection']}")
                physical = item["validation"]["physical"].removeprefix("physical_test_")
                print(f"  Fit     {item['fit'].replace('_', ' ')}. Physical check {physical.replace('_', ' ')}.")
                if item["limitations"]:
                    print(f"  {item['limitations']}")
                print(f"  Notes   {item['notes']}")
                print(f"  Checks  {item['evidence']}")
            print(f"  View    {item['gallery']}")
    return 0 if matches else 1


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
