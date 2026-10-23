"""Verify current focused reports and package the reconstructed v0.9.7 release."""
from pathlib import Path
import hashlib,json,zipfile,tempfile
P=Path(__file__).resolve().parents[1];V='Cryptid_Nightfall_v0.9.7';rom=P/(V+'.sfc');raw=rom.read_bytes();sha=hashlib.sha256(raw).hexdigest()
assert len(raw)==4194304 and raw[0x7fd5:0x7fd9]==bytes([32,2,12,3])
cs=int.from_bytes(raw[0x7fde:0x7fe0],'little');co=int.from_bytes(raw[0x7fdc:0x7fde],'little');assert cs==(sum(raw)&65535) and cs^co==65535
names=['art097','field097','boss097','saves_endings097']
for n in names:
    r=json.loads((P/'qa'/f'{n}.json').read_text());log=(P/'qa'/f'{n}.log').read_text()
    assert r['ROM_SHA256']==sha and 'PASS '+n in log and 'Traceback' not in log,n
(P/'QA.txt').write_text(f'''v0.9.7 RECONSTRUCTED RELEASE — FOCUSED VALIDATION
ROM SHA256: {sha}

PASS art097: 288 actor masks/bounds, 16 highway masks, opaque body anchors,
UFO hover identity, 17 distinct panel-fitting dialogue pages.
PASS field097: actual displayed walking/flying six-pose order and holds,
foreground enlarged badge, supply expiry, removed health box, P2 trigger join
with one credit grant, two Agent/three Veteran simultaneous ranged attackers.
PASS boss097: two-hit targets and ordinary damage, cancellation, solo/co-op
25% punishment and 75% clock, conditional healing, native highlight publication,
rocket damage to multiple targets, UFO beam sweeping both agents, road stop at
fully revealed entrance before old600frame timer.
PASS saves_endings097: real v7 SRAM migration, campaign boss loadout/scores,
credit debit after real reset, separate replay retry preserving campaign save,
all five final-defeat routes, distinct native ending graphics, all17 pages,
early reveal, held-trigger protection and one-second fresh-press advance.

Uses Linux Snes9x IR Gun debug core, simulated input and bounded numerical
fixtures. Not a full human campaign or Windows/Wiimote hardware certification.
Older unreported bugs were not rerun. Exact late-boss target pacing and art feel
need playtesting. This recreation is not byte-identical to the lost build.
ZIP CRC and every extracted file byte are verified during packaging.
''')
(P/'SHA256SUMS.txt').write_text(sha+'  '+rom.name+'\n')
roots=['README.txt','CHANGES-v0.9.7.txt','BALANCE-v0.9.7.txt','BUILD-ART.txt','ART-SOURCES.txt','SOUND-CREDITS.txt','QA.txt','SHA256SUMS.txt','Makefile','hdr.asm',rom.name,V+'.sym']
files=[P/n for n in roots]
files += [x for x in P.glob('*LICENSE*') if x.is_file()]
files += [x for x in (P/'src').iterdir() if x.suffix in ['.c','.h','.inc','.asm'] and x.name!='nightfall.asm']
files += list((P/'tools').glob('*.py'))
files += [x for x in (P/'assets').rglob('*') if x.is_file() and x.suffix not in ['.obj','.ps','.srm','.sfc','.so','.tmp'] and '__pycache__' not in x.parts]
helpers=['common097.py','common063.py','smoke_v08.py','audit_v085.py','display_audit086.py','oam096.py','CORE-DEBUG.txt']
for n in names:
    helpers.extend([n+'.py',n+'.json',n+'.log']);files+=list((P/'qa').glob(n+'_*.png'))
files += [P/'qa'/n for n in helpers];files=sorted(set(files));assert all(x.is_file() for x in files)
out=P.parent/(V+'.zip');tmp=out.with_suffix('.zip.tmp')
with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for f in files:z.write(f,V+'/'+f.relative_to(P).as_posix())
with zipfile.ZipFile(tmp) as z:
    assert z.testzip() is None
    with tempfile.TemporaryDirectory(dir='/tmp',prefix='nightfall097-') as t:
        z.extractall(t)
        for f in files:assert (Path(t)/V/f.relative_to(P)).read_bytes()==f.read_bytes()
tmp.replace(out)
r={'file':str(out),'bytes':out.stat().st_size,'files':len(files),'ROM_SHA256':sha,'ZIP_SHA256':hashlib.sha256(out.read_bytes()).hexdigest(),'CRC':'PASS','extracted_bytes':'PASS'}
(P.parent/'package097-result.json').write_text(json.dumps(r,indent=2));print(json.dumps(r,indent=2))
