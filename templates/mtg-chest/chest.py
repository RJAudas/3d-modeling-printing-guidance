"""Build or reslice a self-contained MTG chest. Run python chest.py --help."""
import argparse
import hashlib
import json
from pathlib import Path
import os
import subprocess
import sys
import tempfile

sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/"tools"))
from layout import layout


def run(command,work,label):
    log=work/(label+'.log')
    with log.open('wb') as stream:
        result=subprocess.run(command,cwd=work,stdout=stream,stderr=subprocess.STDOUT,
                              creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
    if result.returncode:
        raise RuntimeError(f"{label} exited {result.returncode}\n"+log.read_text(errors='replace')[-6000:])


def blender(args,work,file,action,*fields):
    run([args.blender,'--background','--factory-startup','--disable-autoexec',str(file),'--python-exit-code','1',
         '--python',str(ROOT/'tools/blend_io.py'),'--',action,*map(str,fields)],work,'blender-'+action)


def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('action',choices=['layout','check','build','reslice'])
    p.add_argument('--config',type=Path,help='Layout JSON for layout, check or build')
    p.add_argument('--input',type=Path,help='Saved source blend, or finished blend for reslice')
    p.add_argument('--output',type=Path,help='New output folder for build or reslice')
    p.add_argument('--blender',default=os.environ.get('BLENDER','C:/Program Files/Blender Foundation/Blender 5.2/blender.exe'))
    p.add_argument('--orca',default=os.environ.get('ORCA','C:/Program Files/OrcaSlicer/orca-slicer.exe'))
    args=p.parse_args()
    if args.action!='reslice':
        if not args.config: p.error('--config is required')
        cfgpath=args.config.resolve(strict=True)
        cfg=json.loads(cfgpath.read_text('utf-8-sig'))
        plan=layout(cfg)
        if args.action=='layout':
            print(json.dumps(plan,indent=2))
            return
    if not args.input: p.error('--input is required')
    src=args.input.resolve(strict=True)
    if src.suffix.lower()!='.blend': p.error('Expected a saved .blend input')
    dest=None
    if args.action!='check':
        if args.output is None: p.error('--output must name a new folder')
        dest=args.output.resolve()
        if dest.exists(): p.error('Output already exists. Choose a new folder.')
        dest.parent.mkdir(parents=True,exist_ok=True)
    from geometry import construct
    from plates import make_project,verify
    with tempfile.TemporaryDirectory(prefix='chest-build-',dir=dest.parent if dest else None) as tmp:
        work=Path(tmp)
        out=work/'finished'
        out.mkdir()
        blend=src
        if args.action!='reslice':
            blender(args,work,src,'extract',cfgpath,work/'input.npz')
            spec=construct(cfg,work/'input.npz',work)
            report={k:v for k,v in spec.items() if k!='meshes'}
            report['sizing']=cfg['sizing']
            report['source_sha256']=sha(src)
            report['config_sha256']=sha(cfgpath)
            if args.action=='check':
                print(json.dumps(report,indent=2))
                return
            blend=out/'chest.blend'
            blender(args,work,src,'assemble',cfgpath,work,blend)
        else:
            report={'mode':'Reslice of edited scene. Geometry fit checks belong to its mesh revision.'}
        # Run a fresh Blender read on the actual saved assembly for plate construction.
        blender(args,work,blend,'print',work)
        print_spec=json.loads((work/'print.json').read_text())
        source_project=work/'plates.3mf'
        plates=make_project(work,print_spec,source_project)
        run([args.orca,'--debug','2','--arrange','0','--slice','0','--export-3mf','sliced.3mf',
             '--outputdir',str(work),str(source_project)],work,'orca-slice')
        sliced=work/'sliced.3mf'
        report['plates']=verify(sliced,plates,print_spec)
        report['reinforcement_regions']=sum(m['role']=='modifier' for m in print_spec['meshes'])
        run([args.orca,'--info',str(sliced)],work,'orca-readback')
        report.update(parts=sum(len(x['parts']) for x in plates),
                      seconds=sum(x['seconds'] for x in report['plates']),
                      grams=round(sum(x['grams'] for x in report['plates']),2),
                      blend_sha256=sha(blend),orca_3mf_sha256=sha(sliced))
        sliced.rename(out/'chest.3mf')
        (out/'report.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
        if dest.exists(): raise FileExistsError(dest)
        out.rename(dest)
        print(f"{dest} | {report['parts']} parts | {len(plates)} plates | {report['seconds']} s | {report['grams']} g")


if __name__=='__main__':
    try:
        main()
    except (ValueError,FileNotFoundError,RuntimeError) as exc:
        sys.exit(str(exc))

