"""Deterministic native art regeneration from included reference assets."""
from pathlib import Path
import subprocess,sys,hashlib,json
P=Path(__file__).resolve().parents[1];A=P/'assets'
def hashes():return {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in A.iterdir() if p.suffix in ['.pic','.pal','.bin','.rle']}
before=hashes()
for n in ['props096.py','boss_motion096.py','morph096.py','ui096.py','compress096.py']:subprocess.run([sys.executable,str(P/'tools'/n)],cwd=P,check=True)
after=hashes();r={'changed':[n for n in before if before[n]!=after.get(n)],'native_assets_checked':len(before)};(P/'qa/art-rebuild096.json').write_text(json.dumps(r,indent=2));print(json.dumps(r,indent=2));assert not r['changed']
