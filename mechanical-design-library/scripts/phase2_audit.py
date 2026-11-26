"""Cross-check the saved studies, derived screenshots, canonical masters and public lookup paths."""
from collections import Counter
from hashlib import sha256
from importlib import import_module
from pathlib import Path
import json
import re
from phase2_common import ROOT,GROUPS,filename,solid_mesh
from phase2_protection import verify
from build import save

def read(path):
    return json.loads(path.read_text(encoding="utf8"))

def check():
    verify()
    val=ROOT/"validation";reg=read(ROOT/"pattern-registry.json")["patterns"]
    old=read(val/"phase2-protected-before.json")["legacy_registry"]
    assert len(reg)==len(old)+48 and all(sha256(json.dumps(reg[k],sort_keys=True,ensure_ascii=False).encode()).hexdigest()==h for k,h in old.items())
    root=(ROOT.parent/"README.md").read_text(encoding="utf8")
    anchors=re.findall(r'<a id="([^"]+)"></a>',root)
    assert len(set(anchors))==len(anchors)
    thumbs=re.findall(r'!\[[^\]]*\]\((scene-previews/[^)]+)\)',root)
    assert len(thumbs)==len(set(thumbs))==136 and all((ROOT.parent/f).is_file() for f in thumbs)
    assert "14 Blender files contain 136 illustrated scenes" in root
    for text in re.findall(r'\]\((<[^>]+>|[^)]+)\)',root):
        target,_,anchor=text.strip("<>").partition("#")
        if target:assert (ROOT.parent/target).is_file(),text
        else:assert anchor in anchors,text
    assert "sequence" not in " ".join(thumbs).lower() and "original setup" not in root.lower()
    tally={};pending=0
    for g,(title,module) in GROUPS.items():
        registry=read(ROOT/"galleries"/g/"manifest.json")
        samples=read(val/(g+"-digital.json"));filetest=read(val/(g+"-full-readback.json"))
        pilot=read(val/(g+"-pilot-readback.json"));preview=read(val/(g+"-previews.json"))
        assert len(pilot["patterns"])==1 and pilot["self_contained"]
        ids={f"{g}-{i:03}" for i in range(1,7)}
        assert set(registry)==set(samples)==set(filetest["patterns"])==ids and set(preview)==ids|{"overview"}
        assert filetest["self_contained"] and filetest["sha256"]==sha256((ROOT/filetest["file"]).read_bytes()).hexdigest()
        constructors=import_module("phase2_"+module).examples();counts=Counter();poses=probes=0
        for e in constructors:
            k=e.id;r=registry[k];d=samples[k]
            assert reg[k]==r and r["aliases"] and r["study_asset"]==filename(g)+".blend"
            assert (ROOT/r["source"]).is_file() and (ROOT/r["asset"]).is_file() and (ROOT/r["evidence"]).is_file()
            for dep in r["dependencies"]:assert dep in reg
            if r["canonical_ref"]:
                ref=reg[r["canonical_ref"]];assert (ref["asset"],ref["collection"])==(r["asset"],r["collection"])
            assert filetest["clean_append"][r["collection"]]==len(r["export_parts"])
            assert set(filetest["patterns"][k])==set(r["export_parts"])
            for part,geometry in e.parts.items():
                _,measured=solid_mesh(geometry);assert d["master_meshes"][part]["mesh_sha256"]==measured["mesh_sha256"],(k,part,"stale source/build")
            assert not any(d["variants"].values()) and all(p["blocked"] for p in d["retention"])
            for t in d["travel"]:assert all(pair["intentional_elastic"] for pair in t["contacts"])
            poses+=sum(t["samples"] for t in d["travel"]);probes+=len(d["retention"])
            assert preview[k]["scene"]==r["study_scene"] and k.lower() in anchors
            assert r["validation"]["physical"]=="pending";pending+=1;counts[r["implementation"]]+=1
        for item in preview.values():
            assert item["path"] in thumbs and sha256((ROOT.parent/item["path"]).read_bytes()).hexdigest()==item["sha256"]
            assert item["source_blend_sha256"]==filetest["sha256"]
        tally[g]=dict(native=counts["native_asset"],aliases=counts["alias"],blocked=0,pose_samples=poses,retention_probes=probes,illustrations=len(preview))
    slices=read(val/"phase2-slices.json")["samples"]
    assert len(slices)==13 and all(s["zero_reported_repairs"] for s in slices.values())
    result=dict(groups=tally,registry_entries=len(reg),prior_registry_records_unchanged=len(old),phase2_entries=48,
                illustrated_gallery_files=14,illustrated_scenes=len(thumbs),diagnostic_slices=len(slices),physical_pending=pending)
    save(val/"phase2-audit.json",result)
    return result

if __name__=="__main__":print(json.dumps(check(),indent=2))

