"""Verify exact guide edits against the pre-build snapshot and protected standalone files."""
from pathlib import Path
from hashlib import sha256
import json
import sys
from validation_paths import GUIDE_ROOT, SKILLS_ROOT, publication_checksums, resolve_path, verify_hashes

ROOT=Path(__file__).resolve().parents[1]
V=ROOT/"validation"
BASE=V/"phase2-protected-before.json"
TARGETS=(f"{SKILLS_ROOT}/design-durable-fdm-parts/SKILL.md",
         f"{GUIDE_ROOT}/skill_packages/design-durable-fdm-parts/SKILL.md",
         f"{GUIDE_ROOT}/guides/README.md")
SKILL=[
    ("For hinges, closures, controls and cut features, start with the ",
     "For joints, motion guides, flexures, indexing, reinforcement, hardware seats, mounts, grips and printability examples, start with the "),
    ("For a model edit, resolve the gallery and MASTER collection, inspect the sequence, bind the target fit inputs and verify assembly, operation and removal.",
     "For a model edit, resolve the canonical MASTER, inspect its study poses and evidence, apply the target fit policy and verify the adapted geometry in use.")]
INDEX=[
    ("Choose a hinge, latch, button or pocket from a Blender example","Choose a mechanical pattern or printability feature from a Blender example"),
    ("pinless pivot, clicks shut, push to release, hidden hinge, cover a screw head, guarded button, removable module",
     "hinge, latch, actuator, cutout, slide, spring, indexer, rib, hardware seat, mount, grip, bridge")]
def h(data):return sha256(data).hexdigest()
def change(data,p,reverse=False):
    for old,new in (INDEX if p==TARGETS[-1] else SKILL):
        a,b=(new,old) if reverse else (old,new)
        a,b=a.encode(),b.encode()
        if data.count(a)!=1:raise ValueError(f"Expected exactly one discovery phrase in {p}: {a!r}")
        data=data.replace(a,b,1)
    return data

def original_bytes(reference):
    b=resolve_path(reference,required=True).read_bytes()
    if reference in TARGETS:
        expected=json.loads(BASE.read_text(encoding="utf8"))["guides"][reference]
        if h(b)!=expected:
            b=change(b,reference,True)
            assert h(b)==expected,reference
    return b

def verify(apply=False,*,write_report=False):
    base=json.loads(BASE.read_text(encoding="utf8"))
    publication=publication_checksums()
    count=verify_hashes(base["files"],publication=publication,required=apply)
    prepared={}
    for reference in TARGETS:
        path=resolve_path(reference,required=apply)
        if path is None:
            continue
        old=original_bytes(reference);new=change(old,reference)
        assert change(new,reference,True)==old
        prepared[reference]=(path,old,new)
    if apply:
        for p,old,new in prepared.values():
            if p.read_bytes()!=new:
                assert p.read_bytes()==old,p
                p.write_bytes(new)
    guides={}
    for reference,digest in base["guides"].items():
        path=resolve_path(reference,required=apply)
        if path is None:
            continue
        b=path.read_bytes()
        assert h(original_bytes(reference))==digest,reference
        if reference in TARGETS:assert b==prepared[reference][2],reference
        guides[reference]={"before":digest,"after":h(b),"original_bytes_recovered":True,"discovery_edits":(INDEX if reference==TARGETS[-1] else SKILL) if reference in TARGETS else []}
    if prepared:
        verify_hashes(base["files"],publication=publication,required=apply)
    if write_report and count==len(base["files"]) and len(guides)==len(base["guides"]):
        result={"standalone_sha256_verified":count,"mixed_files_verified":len(guides),"guides":guides}
        (V/"phase2-protection.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf8")
    print(count,"standalone checksums and",len(guides),"original guide byte streams verified")

if __name__=="__main__":verify("--apply-discovery" in sys.argv,write_report=True)

