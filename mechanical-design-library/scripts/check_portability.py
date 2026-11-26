import argparse,subprocess,shutil,tempfile
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def check(blender):
    for f in sorted(root.glob("*.blend")):
        with tempfile.TemporaryDirectory() as work:
            isolated=Path(work)/f.name
            shutil.copy2(f,isolated)
            subprocess.run([blender,"-b","--factory-startup",str(isolated),"--python-exit-code","1",
                            "--python",str(root/"scripts/verify_file.py")],check=True)
if __name__=="__main__":
    cli=argparse.ArgumentParser();cli.add_argument("blender");check(cli.parse_args().blender)

