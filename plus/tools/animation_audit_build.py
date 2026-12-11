"""Build an observation-only QA core for the moving animation recordings."""
from pathlib import Path
import subprocess,os
root=Path(__file__).resolve().parents[1]
subprocess.run(['python3','tools/port.py'],cwd=root,check=True)
s=(root/'build/game.c').read_text()+'\n'+(root/'qa/animation_observers.inc').read_text()
p=root/'build/animation_audit_v03.c';p.write_text(s)
subprocess.run([os.environ.get('CC','cc'),'-std=c99','-fPIC','-shared','-O3','-fwrapv','-fno-strict-aliasing','-Wno-implicit-function-declaration','-Wno-incompatible-pointer-types','-Wno-pointer-to-int-cast','-Wno-int-conversion','-DCN_TEST',str(p),'-lm','-Wl,--no-undefined','-o',str(root/'build/animation_audit_v03.so')],cwd=root,check=True)
