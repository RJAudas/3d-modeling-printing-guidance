"""Publish and verify each gallery independently. Run with the Python geometry dependencies."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
from phase2_common import ROOT, GROUPS, filename
from build import run

def blender_run(exe,args,work):
    process=subprocess.run([exe,"-b","--factory-startup","-t","2","-Y",*args],
                           cwd=work,capture_output=True,creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
    if process.returncode:
        raise RuntimeError((process.stdout+process.stderr).decode(errors="replace")[-3500:])

def publish(group,exe,pilot=False):
    stage="pilot" if pilot else "full"
    run(pilot,group)
    payload=ROOT/".work"/stage/(group+".json"); destination=ROOT/(filename(group)+".blend")
    inputs=payload.parent
    data=json.loads(payload.read_text(encoding="utf8"));manifest_file=inputs/(group+"-manifest.json")
    manifest=json.loads(manifest_file.read_text(encoding="utf8"))
    assert set(data["records"])==set(manifest)
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp);blend=tmp/destination.name
        script=ROOT/"scripts/blender_file.py"
        expr="import bpy,runpy; bpy.ops.wm.read_factory_settings(use_empty=True); runpy.run_path("+repr(str(script))+")['build']("+repr(str(payload))+","+repr(str(blend))+")"
        blender_run(exe,["--python-exit-code","1","--python-expr",expr],tmp)
        blender_run(exe,[str(blend),"--python-exit-code","1","--python",str(ROOT/"scripts/verify_file.py"),"--",str(inputs)],tmp)
        report=inputs/(group+"-"+stage+"-readback.json")
        updates=[(report,ROOT/"validation"/report.name)]
        if not pilot:
            digital=inputs/(group+"-digital.json")
            updates=[(blend,destination),(manifest_file,ROOT/"galleries"/group/"manifest.json"),(digital,ROOT/"validation"/digital.name),*updates]
        # Publish only after isolated readback, preserving the last complete checkpoint on failure.
        backups={};published=[]
        try:
            for number,(source,target) in enumerate(updates):
                target.parent.mkdir(parents=True,exist_ok=True)
                if target.exists():
                    backups[target]=tmp/f"previous-{number}"
                    shutil.copyfile(target,backups[target])
                local=inputs/(group+"-publishing.tmp")
                shutil.copyfile(source,local);os.replace(local,target);published.append(target)
        except Exception:
            for target in reversed(published):
                if target in backups:shutil.copyfile(backups[target],target)
                else:target.unlink()
            raise
    print("Verified",stage,group,len(manifest),"lookup(s)",flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("blender");p.add_argument("--pilot",action="store_true");p.add_argument("--group",choices=GROUPS)
    a=p.parse_args()
    for g in ([a.group] if a.group else GROUPS):publish(g,a.blender,a.pilot)

