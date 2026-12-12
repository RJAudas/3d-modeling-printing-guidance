"""Cross-check published IDs, sources, documentation links, readbacks and protected inputs."""
from collections import Counter
from functools import lru_cache
from urllib.parse import unquote, urlsplit
import argparse
import hashlib,json,re
from lookup import REPO, load_patterns, resolve, search
from library import FILES, G01, ROOT, save
from phase2_audit import check as check_phase2
from phase2_protection import original_bytes
from validation_paths import (
    expand_recorded_links, portable_path, publication_checksums, resolve_path, verify_hashes,
)
def read(p):return json.loads((ROOT/p).read_text(encoding="utf8"))
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()


@lru_cache(maxsize=None)
def anchors(page):
    text = page.read_text(encoding="utf8")
    explicit = re.findall(r'<a (?:id|name)="([^"]+)"', text)
    headings = re.findall(r"^#+ +(.+)$", text, re.M)
    return set(explicit) | {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}


def check_link(page, link):
    url = urlsplit(link)
    if url.scheme or url.netloc:
        return 0
    target = (page.parent / unquote(url.path)).resolve() if url.path else page
    assert target.exists(), (page, link, "missing file")
    if url.fragment and target.suffix == ".md":
        assert unquote(url.fragment) in anchors(target), (page, link, "missing section")
    return 1


def check_guides():
    anchors.cache_clear()
    pages = [REPO / name for name in ("README.md", "GALLERY.md", "AGENTS.md")]
    for folder in (ROOT, G01, REPO / "print-studies", REPO / "templates"):
        pages.extend(p for p in folder.rglob("*.md") if ".work" not in p.parts)
    links = 0
    for page in pages:
        prose = re.sub(r"^```.*?^```[^\n]*", "", page.read_text(encoding="utf8"), flags=re.M | re.S)
        for match in re.finditer(r'\]\((<[^>]+>|[^)\n]+)\)', prose):
            links += check_link(page, match.group(1).strip("<>"))

    rows = load_patterns()
    gallery = (REPO / "GALLERY.md").read_text(encoding="utf8")
    for key, row in rows.items():
        item = resolve(rows, key)
        for field in ("gallery", "notes", "preview", "source", "evidence", "master_evidence", "study_file", "master_file"):
            check_link(REPO / "README.md", item[field])
        route = f"[Study notes]({item['notes']}) · Append [{item['collection']}]({item['master_file']})"
        assert route + "\n\n[![" + key + " " in gallery, (key, "missing gallery route")
        assert item["master_id"] == (row["canonical_ref"] or key), key
        assert item["collection"] == item["master_id"] + " MASTER", key
        assert item["parts"] and search(rows, key.lower(), 1) == [key], key
    assert "G02-002" in search(rows, "pinless hinge", 5)
    assert search(rows, "hold lid open", 5) == ["G02-007", "G02-008"]
    assert search(rows, "hinges", 5) == search(rows, "hinge", 5) != []
    assert len(search(rows, "G15", 5)) == 6
    assert not search(rows, "unknown-pattern-999", 5)
    return links


def audit(*, geometry=True, write_reports=False):
    registry=read("pattern-registry.json")
    reg=registry["patterns"]
    phase2_report = check_phase2(geometry=geometry)
    assert len(reg) == 122
    ids=set();groups={}
    for group,file in FILES.items():
        rows=read(f"galleries/{group}/manifest.json")
        digital=read(f"validation/{group}-digital.json")
        saved=read(f"validation/{group}-full-readback.json")
        asset=ROOT/(file+".blend")
        assert digest(asset)==saved["sha256"] and saved["self_contained"]
        assert set(saved["patterns"])==set(digital)==set(rows)
        counts=Counter(); poses=probes=0
        for pid,r in rows.items():
            ids.add(pid)
            assert reg[pid] == dict(r, aliases=reg[pid]["aliases"]) and (ROOT/r["source"]).is_file(), pid
            assert reg[pid]["aliases"] and (ROOT/r["evidence"]).is_file()
            policy,section=r["fit_policy_ref"].split("#")
            prefix,relative=policy.split("/",1)
            fit_path=resolve_path(f"{registry['external_roots'][prefix]}/{relative}")
            if fit_path is not None:
                fit_doc=fit_path.read_text(encoding="utf8")
                assert any(re.sub(r"[^a-z0-9 -]","",h.lower()).replace(" ","-")==section for h in re.findall(r"^## (.+)$",fit_doc,re.M))
            assert all(k in reg for k in r["dependencies"])
            if r["canonical_ref"]:assert r["canonical_ref"] in reg
            assert set(saved["patterns"][pid])==set(r["export_parts"])
            assert saved["clean_append"][r["collection"]]==len(r["export_parts"])
            for part in saved["patterns"][pid].values():assert part["volume_mm3"]>0 and not any(part[k] for k in ("degenerate","winding_or_boundary_errors","nonadjacent_intersections"))
            d=digital[pid]
            assert not any(d["variants"].values()) and all(p["blocked"] for p in d["retention"])
            for phase in d["travel"]:assert all(c["intentional_elastic"] for c in phase["contacts"])
            poses+=sum(s["samples"] for s in d["travel"]);probes+=len(d["retention"]);counts[r["implementation"]]+=1
        groups[group]=dict(assets=len(rows),part_meshes=sum(len(v) for v in saved["patterns"].values()),implementations=counts,pose_samples=poses,blocked_probes=probes,sha256=saved["sha256"])
    assert len(ids)==52
    expected=read("validation/protected-baseline.json")["standalone"]
    revision=read("validation/reference-revision.json")
    for original,change in revision["joint_reference_files"].items():
        previous=(G01/original).resolve()
        current=(G01/change.get("published_as",original)).resolve()
        assert previous.is_relative_to(G01) and current.is_relative_to(G01)
        assert expected.pop(portable_path(previous))==change["before"]
        assert portable_path(current) not in expected
        expected[portable_path(current)]=change["after"]
    protected_count=verify_hashes(expected,publication=publication_checksums())
    integration=read("validation/guide-integration.json")
    guide_count=0
    for e in integration["edits"]:
        reference=e["path"]
        path=resolve_path(reference)
        if path is None:
            continue
        b = original_bytes(reference)
        i=e["offset"];block=expand_recorded_links(e["inserted"]).encode()
        assert b[i:i+len(block)]==block and hashlib.sha256(b[:i]+b[i+len(block):]).hexdigest()==e["before"]
        guide_count+=1
    links = check_guides()
    if write_reports:
        save(ROOT / "validation/phase2-audit.json", phase2_report)
        save(ROOT / "validation/library-audit.json", dict(
            legacy_entries=22, phase1_entries=len(ids), phase2_entries=phase2_report["phase2_entries"],
            groups=groups, local_links_checked=links, protected_files_rehashed=protected_count,
            guides_original_bytes_verified=guide_count))
    print(f"Checked {len(reg)} pattern routes and {links} local links.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--quick", action="store_true", help="Use saved measurements without rebuilding Phase 2 geometry")
    mode.add_argument("--write-reports", action="store_true", help="Refresh aggregate audit reports after all checks pass")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Audit checks require Python assertions. Run without -O.")
    audit(geometry=not args.quick, write_reports=args.write_reports)
