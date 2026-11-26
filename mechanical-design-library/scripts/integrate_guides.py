"""Insert Phase 1 discovery links without rewriting any existing guidance."""
from pathlib import Path
from hashlib import sha256
import argparse,json
from validation_paths import GUIDE_ROOT, REPO_LINK_ROOT, portable_path, resolve_path, verify_hashes
ROOT=Path(__file__).resolve().parents[1]
J=ROOT.parent/"joint-reference"
H=lambda b:sha256(b).hexdigest()
url=(ROOT/"catalog.md").as_posix()
link=f"[mechanical design catalog]({url})"
lines=[
    f"For hinges, closures, controls and cut features, start with the {link}. For advice, suggest the stable ID and the tradeoff that matters for the requested motion, retention and service access. For a model edit, resolve the gallery and MASTER collection, inspect the sequence, bind the target fit inputs and verify assembly, operation and removal. The catalog links the relevant evidence.",
    f"| Choose a hinge and closure for a curved lid, an actuator, or a service recess | Use the {link}. Start with A02 for independent wall retention and a button-release lid. Check the card envelope, collar service access and complete opening sweep. |",
    f"| Choose a hinge, latch, button or pocket from a Blender example | {link} | pinless pivot, clicks shut, push to release, hidden hinge, cover a screw head, guarded button, removable module |"]
def write_json(p,o):p.write_text(json.dumps(o,indent=2)+"\n",encoding="utf8")
def insertion(i,b):
    nl=b"\r\n" if b"\r\n" in b else b"\n"
    anchor=[b"## Set the design boundary",b"## Set the design boundary",b"| Choose an interface for",b"| Choose a joint or adapt"][i]
    assert b.count(anchor)==1
    ix=b.index(anchor)
    add=lines[max(0,i-1)].encode()+nl+(nl if i<2 else b"")
    return b[:ix]+add+b[ix:],add,ix
def files():
    guidance=resolve_path(GUIDE_ROOT,required=True)
    src={p for p in J.rglob("*") if p.is_file() and "__pycache__" not in p.parts
         and not p.match("*.blend[0-9]*")}
    src.update([guidance/"guides/ai_blender_printing.md",*list((guidance/"guides/topics").glob("*.md"))])
    for sub in ("five-piece-shell-half-snug-r001","four-side-snap-demo-half-r001"):
        src.update(p for p in (guidance/"boney-chest/qa"/sub).glob("*") if p.is_file() and p.suffix.lower() in (".npz",".3mf",".json"))
    return sorted(src)
base=ROOT/"validation/protected-baseline.json"
def target_references():
    return [r["path"] for r in json.loads((J/"tests/skill-integration.json").read_text(encoding="utf8"))]

def baseline():
    if base.exists():raise FileExistsError(base)
    guides={ref:H(resolve_path(ref,required=True).read_bytes()) for ref in target_references()}
    write_json(base,{"standalone":{portable_path(p):H(p.read_bytes()) for p in files()},"guides":guides})
def apply():
    before=json.loads(base.read_text(encoding="utf8"))
    verify_hashes(before["standalone"],required=True)
    rows=[]
    for i,reference in enumerate(target_references()):
        p=resolve_path(reference,required=True)
        old=p.read_bytes()
        assert H(old)==before["guides"][reference],p
        new,add,ix=insertion(i,old)
        rows.append((reference,p,old,new,add,ix))
    records=[]
    for reference,p,old,new,add,ix in rows:
        assert p.read_bytes()==old
        p.write_bytes(new)
        written=p.read_bytes()
        assert written[:ix]+written[ix+len(add):]==old and written==new
        records.append(dict(path=reference,before=H(old),after=H(written),offset=ix,
                            inserted=add.decode().replace(url,REPO_LINK_ROOT+"/mechanical-design-library/catalog.md"),
                            original_bytes_recovered=True))
    verify_hashes(before["standalone"],required=True)
    write_json(ROOT/"validation/guide-integration.json",dict(standalone_verified=len(before["standalone"]),edits=records))
if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("action",choices=["baseline","integrate"])
    (baseline if parser.parse_args().action=="baseline" else apply)()

