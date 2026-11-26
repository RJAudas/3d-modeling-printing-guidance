"""Repeat the two handoff geometry cases without publishing a chest."""
from pathlib import Path
import json
import subprocess
import sys
import tempfile

EXAMPLE=Path(__file__).resolve().parent
BASE=json.loads((EXAMPLE/'layout.json').read_text(encoding='utf-8'))
with tempfile.TemporaryDirectory(prefix='mtg-layout-check-') as tmp:
    config=Path(tmp)/'layout.json'
    command=[sys.executable,str(EXAMPLE.parent/'chest.py'),'check','--input',str(EXAMPLE/'plain-input.blend'),
             '--config',str(config)]
    two_rows=dict(BASE,rows=2,columns=1,default_cards=60,overrides={})
    two_rows.pop('max_finished_mm',None)
    config.write_text(json.dumps(two_rows),encoding='utf-8')
    result=subprocess.run(command,capture_output=True,text=True,check=True)
    report=json.loads(result.stdout)
    bays=report['layout']['bays']
    if {bay['key'] for bay in bays}!={'1,1','2,1'} or any(b['release_angle_deg']<=8 for b in bays):
        raise RuntimeError('Two occupied 60-card rows were not checked')
    print('Two occupied rows cleared release, tilt and withdrawal.')
    tight=dict(BASE,max_finished_mm=[190,146,187])
    config.write_text(json.dumps(tight),encoding='utf-8')
    result=subprocess.run(command,capture_output=True,text=True)
    if result.returncode==0 or 'finished size limit' not in result.stderr:
        raise RuntimeError('Expected a uniform shell fit conflict: '+result.stderr)
    print(result.stderr.strip())

