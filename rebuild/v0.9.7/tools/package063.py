"""Package only current v0.9.63 source/assets and focused release evidence."""
from pathlib import Path
import hashlib,json,zipfile,tempfile
P=Path(__file__).resolve().parents[1];V='Cryptid_Nightfall_v0.9.63';rom=P/(V+'.sfc');raw=rom.read_bytes();sha=hashlib.sha256(raw).hexdigest()
assert len(raw)==4194304 and raw[0x7fd5:0x7fd9]==bytes([32,2,12,3]) and b'v0.9.63' in raw
checksum=int.from_bytes(raw[0x7fde:0x7fe0],'little');complement=int.from_bytes(raw[0x7fdc:0x7fde],'little');assert checksum==(sum(raw)&65535) and checksum^complement==65535
reports={}
for name in ['art063','field063','road063','boss063']:
 report=json.loads((P/'qa'/f'{name}.json').read_text());log=(P/'qa'/f'{name}.log').read_text();assert report['ROM_SHA256']==sha and 'PASS '+name in log and 'Traceback' not in log,name;reports[name]=report
qa=f'''CRYPTID: NIGHTFALL v0.9.63 — FOCUSED RELEASE VALIDATION
ROM SHA256: {sha}

Native art: eight field/boss weapon atlases and three road reward atlases use
exact HUD gun pixels; UI colors match in native gameplay. Native ring colors,
foam, droplet clusters and29scene/route/sky HUD backing caches are checked.

Field: all four gun types were collected at their visible centers. A laser shot
has no traveling balls. Rocket splash killed two nearby fixture enemies while
a distant target retained its HP. Native impact/six-drop organic/wave effects
were visible. The second-section healing box was absent; first-section retained.

Highway: native HUD-matching pickup colors, visible rocket impact, readable
pause text, paused road freeze/resume, restored pale ring palette, higher UFO.

Bosses: all seven initial boss HP pools match solo/co-op initialization. Real
pistol shots reduce HP in all four combat phases and in non-UFO lunges. The
second Vesper form uses its larger co-op HP pool and takes damage in all four
combat phases. Native field/boss weapon sprites match HUD pixels and palette.
For every boss, including Vesperoth, actual frame-start OAM/VRAM reconstruction
matches its casting pose before the first launch. Projectiles render ahead of
boss bodies. Only one boss healing drop is allowed. No late DMA, road VBlank
overrun, sprite range overflow or sprite time overflow in these focused runs.

QA uses the Linux Snes9x IR Gun debug core and simulated lightgun input with
short numerical fixtures to isolate these reported issues. It is not a human
playthrough or Windows/Wiimote hardware certification. Full campaigns and older
unreported bugs were not rerun. Boss balance and effect appearance still need
Ron's playtesting. ZIP CRC and all extracted file bytes are verified.
'''
(P/'QA.txt').write_text(qa);(P/'SHA256SUMS.txt').write_text(sha+'  '+rom.name+'\n')
rootnames=['README.txt','CHANGES-v0.9.63.txt','BUILD-ART.txt','ART-SOURCES.txt','SOUND-CREDITS.txt','QA.txt','SHA256SUMS.txt','Makefile','hdr.asm',rom.name,V+'.sym']
files=[P/n for n in rootnames if (P/n).is_file()]
files += [x for x in P.glob('*LICENSE*') if x.is_file()]
files += [x for x in (P/'src').iterdir() if x.suffix in ['.c','.inc','.asm'] and x.name!='nightfall.asm']
files += list((P/'tools').glob('*.py'))
files += [x for x in (P/'assets').rglob('*') if x.is_file() and x.suffix not in ['.obj','.ps','.srm','.sfc','.so','.tmp'] and '__pycache__' not in x.parts]
helpers=['common063.py','smoke_v08.py','audit_v085.py','display_audit086.py','oam096.py']
for name in ['art063','field063','road063','boss063']:
 helpers.extend([name+'.py',name+'.json',name+'.log'])
 files += list((P/'qa').glob(name+'_*.png'))
files += [P/'qa'/n for n in helpers]
files=sorted(set(files));assert all(x.is_file() for x in files)
out=P.parent/(V+'.zip');tmp=out.with_suffix('.zip.tmp')
with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for x in files:z.write(x,V+'/'+x.relative_to(P).as_posix())
with zipfile.ZipFile(tmp) as z:
 assert z.testzip() is None
 with tempfile.TemporaryDirectory(dir='/tmp',prefix='nightfall063-') as td:
  z.extractall(td)
  for x in files:assert (Path(td)/V/x.relative_to(P)).read_bytes()==x.read_bytes()
tmp.replace(out)
r={'file':str(out),'bytes':out.stat().st_size,'files':len(files),'ROM_SHA256':sha,'ZIP_SHA256':hashlib.sha256(out.read_bytes()).hexdigest(),'CRC':'PASS','extracted_bytes':'PASS'};(P.parent/'package063-result.json').write_text(json.dumps(r,indent=2));print(json.dumps(r,indent=2))
