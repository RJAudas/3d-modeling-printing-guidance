"""Cross-check published IDs, sources, documentation links, readbacks and protected inputs."""
from collections import Counter
import hashlib,json,re
from common import ROOT,FILES,G01
from build import save
from validation_paths import (
    expand_recorded_links, portable_path, publication_checksums, resolve_path, verify_hashes,
)
def read(p):return json.loads((ROOT/p).read_text(encoding="utf8"))
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def audit():
    registry=read("pattern-registry.json")
    reg=registry["patterns"]
    phase2="G05-001" in reg
    if phase2:
        from phase2_audit import check as check_phase2
        check_phase2()
    assert len(reg)==(122 if phase2 else 74)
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
            assert reg[pid]["collection"]==r["collection"] and (ROOT/r["source"]).is_file()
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
        if phase2:
            from phase2_protection import original_bytes
            b=original_bytes(reference)
        else:b=path.read_bytes()
        i=e["offset"];block=expand_recorded_links(e["inserted"]).encode()
        assert b[i:i+len(block)]==block and hashlib.sha256(b[:i]+b[i+len(block):]).hexdigest()==e["before"]
        guide_count+=1
    links=0;targets=set()
    for f in ROOT.rglob("*.md"):
        prose=re.sub(r"^```.*?^```[^\n]*","",f.read_text(encoding="utf8"),flags=re.M|re.S)
        for match in re.finditer(r"\[[^\]]*\]\((<[^>]+>|[^)]+)\)",prose):
            raw=match.group(1).strip("<>")
            if raw.startswith(("https:","http:")):continue
            dst,_,anchor=raw.partition("#");target=(f.parent/dst).resolve()
            targets.add(target)
            if re.fullmatch(r"(?:g\d\d-\d{3}|a\d\d)",anchor):assert f'id="{anchor}"' in target.read_text(encoding="utf8"),(f,raw)
            links+=1
    report=ROOT/"validation/library-audit.json"
    assert all(p.exists() for p in targets-{report}),[str(p) for p in targets-{report} if not p.exists()]
    save(report,dict(legacy_entries=22,phase1_entries=len(ids),phase2_entries=48 if phase2 else 0,groups=groups,
        local_links_checked=links,protected_files_rehashed=protected_count,guides_original_bytes_verified=guide_count))
    assert all(p.exists() for p in targets),[str(p) for p in targets if not p.exists()]
if __name__=="__main__":audit()

