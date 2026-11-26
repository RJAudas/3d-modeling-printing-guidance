"""Slice manufacturing witnesses with the existing G01 project settings, using temporary plates."""
import argparse,re,subprocess,tempfile,json,hashlib
from pathlib import Path
from zipfile import ZipFile
from common import ROOT,G01,box
from pilot_coupons import input_plate,inspect
from hinges import basic
from closures import push_latch
from actuators import flex_button
from cutouts import horizontal
from build import save

def check(orca,blender):
    profile=G01/"exports/J12-matched-pilot.3mf"
    leaf=basic(1).parts["Moving leaf"]
    flex=flex_button().parts
    stock,round_cut,_=horizontal(False)
    sets={"G02-001":{"Upright_knuckles":leaf},
          "G03-008":{"Fixed_hook":push_latch().parts["Fixed hook"],"Button_keeper":push_latch().parts["Button keeper"]},
          "G04-003":{"Button_web":next(iter(flex.values()))},
          "G13-010":{"Round_control":stock-round_cut,"Peaked_bore":stock-horizontal()[1]}}
    flags=getattr(subprocess,"CREATE_NO_WINDOW",0)
    result={}
    with tempfile.TemporaryDirectory() as tmp:
        stage=Path(tmp)
        for key,solids in sets.items():
            src=stage/(key+"-input.3mf");out=stage/(key+"-slice.3mf")
            input_plate(src,profile,solids)
            run=subprocess.run([orca,"--debug","2","--arrange","0","--slice","0","--export-3mf",out.name,"--outputdir",tmp,str(src)],
                capture_output=True,cwd=tmp,creationflags=flags)
            if run.returncode or not out.exists():raise RuntimeError(run.stdout[-2000:]+run.stderr[-2000:])
            entry=inspect(out)
            assert len(entry["wall_paths"])==len(solids),entry
            with ZipFile(out) as z:
                g=z.read("Metadata/plate_1.gcode").decode(errors="replace")
            entry["feature_sections"]={k:g.count("; FEATURE: "+k+"\n") for k in ("Bridge","Internal Bridge","Support","Overhang wall")}
            entry["pose"]="Authored XYZ, translated onto bed at lowest Z"
            result[key]=entry
        cube=stage/"unit-witness.stl"
        code=("import bpy; bpy.ops.object.select_all(action='DESELECT'); bpy.ops.mesh.primitive_cube_add(size=20); "
              +"assert abs(bpy.context.scene.unit_settings.scale_length-.001)<1e-8; "
              +"bpy.ops.wm.stl_export(filepath="+repr(str(cube))+",export_selected_objects=True,use_scene_unit=False)")
        subprocess.run([blender,"-b","--factory-startup",str(ROOT/"G02-hinges-and-pivots.blend"),"--python-exit-code","1","--python-expr",code],check=True,capture_output=True,cwd=tmp,creationflags=flags)
        read=subprocess.run([orca,"--info",str(cube)],capture_output=True,cwd=tmp,creationflags=flags)
        output=(read.stdout+read.stderr).decode(errors="replace")
        measured={k:float(v) for k,v in re.findall(r"size_([xyz])\s*=\s*([\d.]+)",output)}
        assert measured==dict.fromkeys("xyz",20.),output[-1500:]
    with ZipFile(profile) as z:settings=hashlib.sha256(z.read("Metadata/project_settings.config")).hexdigest()
    save(ROOT/"validation/slice-witnesses.json",dict(inherited_profile="../joint-reference/exports/"+profile.name,settings_sha256=settings,
        units=dict(nominal_cube_mm=20,orca_stl_dimensions_mm=measured),purpose="Toolpath inspection on nominal geometry. Plates were temporary. Physical fit remains pending.",samples=result))
if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__);cli.add_argument("orca");cli.add_argument("blender")
    a=cli.parse_args();check(a.orca,a.blender)

