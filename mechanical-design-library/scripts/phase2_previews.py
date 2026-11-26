"""Render every Phase 2 study from the published file into the root illustrated guide."""
import argparse
import json
from pathlib import Path
import sys
import tempfile

ROOT=Path(__file__).resolve().parents[1]

def render(blend,folder):
    import bpy
    bpy.ops.wm.open_mainfile(filepath=blend,load_ui=False)
    board=bpy.context.scene;g=board["gallery_id"];rows={}
    for scene in bpy.data.scenes:
        key=scene.get("pattern_id","overview" if scene==board else "")
        if not key:continue
        assert not key in rows and scene.camera
        scene.render.filepath=str(Path(folder)/(key+".png"))
        bpy.ops.render.render(write_still=True,scene=scene.name)
        rows[key]=scene.name
    assert len(rows)==7
    (Path(folder)/"scenes.json").write_text(json.dumps(rows,ensure_ascii=False),encoding="utf8")

def run(exe,groups):
    import hashlib
    from PIL import Image,ImageStat
    from phase2_common import filename
    from phase2_publish import blender_run
    for g in groups:
        dest=ROOT.parent/"scene-previews"/g;dest.mkdir(parents=True,exist_ok=True)
        blend=ROOT/(filename(g)+".blend")
        blend_sha=hashlib.sha256(blend.read_bytes()).hexdigest()
        work=ROOT/".work";work.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=work) as tmp:
            stage=Path(tmp)
            blender_run(exe,["--python-exit-code","1","--python",str(Path(__file__).resolve()),"--",str(blend),tmp],tmp)
            names=json.loads((stage/"scenes.json").read_text(encoding="utf8"));out={}
            for key,name in names.items():
                file=dest/(key+".webp")
                with Image.open(stage/(key+".png")) as im:
                    im=im.convert("RGB");assert im.size==(1900,1100)
                    im.save(file,"WEBP",quality=91,method=5)
                with Image.open(file) as im:
                    assert im.size==(1900,1100) and min(ImageStat.Stat(im.convert("RGB")).stddev)>8
                out[key]={"scene":name,"path":file.relative_to(ROOT.parent).as_posix(),"sha256":hashlib.sha256(file.read_bytes()).hexdigest(),"source_blend_sha256":blend_sha}
            assert hashlib.sha256(blend.read_bytes()).hexdigest()==blend_sha
            (ROOT/"validation"/(g+"-previews.json")).write_text(json.dumps(out,indent=2,ensure_ascii=False)+"\n",encoding="utf8")
        print("Rendered",g,len(out),"actual scenes",flush=True)

if __name__=="__main__":
    if "--" in sys.argv:render(*sys.argv[sys.argv.index("--")+1:])
    else:
        from phase2_common import GROUPS
        cli=argparse.ArgumentParser();cli.add_argument("blender");cli.add_argument("--groups",nargs="+",choices=GROUPS)
        args=cli.parse_args();run(args.blender,args.groups or GROUPS)

