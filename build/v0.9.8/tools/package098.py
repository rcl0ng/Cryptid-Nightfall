"""Verify focused v0.9.8 reports and package the complete established layout."""
from pathlib import Path
import hashlib,json,zipfile,tempfile
P=Path(__file__).resolve().parents[1];V='Cryptid_Nightfall_v0.9.8';rom=P/(V+'.sfc');raw=rom.read_bytes();sha=hashlib.sha256(raw).hexdigest()
assert len(raw)==4194304 and raw[0x7fd5:0x7fd9]==bytes([32,2,12,3])
cs=int.from_bytes(raw[0x7fde:0x7fe0],'little');co=int.from_bytes(raw[0x7fdc:0x7fde],'little');assert cs==(sum(raw)&65535) and cs^co==65535
names=['art098','field098','boss098','continuity098','balance098','saves098']
for n in names:
 r=json.loads((P/'qa'/f'{n}.json').read_text());log=(P/'qa'/f'{n}.log').read_text()
 assert r['ROM_SHA256']==sha and 'PASS '+n in log and 'Traceback' not in log,n
(P/'QA.txt').write_text(f'''v0.9.8 FOCUSED VALIDATION
ROM SHA256: {sha}

PASS art098:36distinct six-pose actor cycles,288matching masks/bounds,
256boss pose slots/bounds,32horizon-entry frames, exact Vesper collapse/morph
and Vesperoth morph endpoints with shared palette. All RLE roundtrips verified
by the art exporter.
PASS field098: actual native complete walk/flight cycles, minimum pose holds,
first-attack cycle gate, Shotgun/MachineGun/RocketLauncher pickup sequence,
Agent supply expiry, offscreen/horizon entry, real highway hit with Damaged
visible86of90sampled frames.
PASS boss098: five-hit foreground markers, body shield and normal damage after
cancel, one rocket clearing multiple targets without body damage, all seven
cast/lunge/recovery sequences, co-op UFO beam and25% penalty to both players,
all six pre-final bosses stationary and actively smoking until trigger.
PASS continuity098: fullHP checkpoint retry retaining resources, NextChapter
replay action retaining campaign data, every Vesper collapse pose, exact native
collapse-to-morph pixels/position, all16morph frames, Vesperoth cast bridges,
final smolder stays fixed700frames after prompt.
PASS balance098: measured target windows, native solo pistol challenges with
misses and an actual reload, seeded3000-trial timing models per chapter/profile.
PASS saves098: complete v8-prefix migration except explicit legacyLaser ID,
v9 save survives reset, v7 progress/scores migrate. New save size192bytes,
aligned with checksum in its final word.

Native runs assert zero lateDMA/roadNMI and zero PPU sprite range/time overflows.
Uses the Linux Snes9x IR Gun debug core, simulated input and bounded fixtures.
This is not a full human campaign or Windows/Wiimote hardware certification.
Difficulty estimates concern target timing, not campaign win rates. Existing
unreported issues/endings/music were not swept again. Please playtest feel.
ZIP CRC and every extracted file byte are verified during packaging.
'''.replace('art098:36','art098: 36').replace('cycles,288','cycles, 288').replace('256boss','256 boss').replace(',32horizon',', 32 horizon').replace('MachineGun','Machine Gun').replace('RocketLauncher','Rocket Launcher').replace('visible86of90sampled','visible 86 of 90 sampled').replace('and25','and 25').replace('fullHP','full HP').replace('NextChapter','Next Chapter').replace('all16morph','all 16 morph').replace('fixed700frames','fixed 700 frames').replace('seeded3000','seeded 3000').replace('legacyLaser','legacy Laser').replace('size192bytes','size 192 bytes').replace('lateDMA/roadNMI','late DMA/road NMI'))
(P/'SHA256SUMS.txt').write_text(sha+'  '+rom.name+'\n')
roots=['README.txt','CHANGES-v0.9.8.txt','BALANCE-v0.9.8.txt','BUILD-ART.txt','ART-SOURCES.txt','SOUND-CREDITS.txt','QA.txt','SHA256SUMS.txt','Makefile','hdr.asm',rom.name,V+'.sym']
files=[P/n for n in roots];files += [x for x in P.glob('*LICENSE*') if x.is_file()]
files += [x for x in (P/'src').iterdir() if x.suffix in ['.c','.h','.inc','.asm'] and x.name!='nightfall.asm']
files += list((P/'tools').glob('*.py'))
files += [x for x in (P/'assets').rglob('*') if x.is_file() and x.suffix not in ['.obj','.ps','.srm','.sfc','.so','.tmp'] and '__pycache__' not in x.parts]
helpers=['common098.py','common063.py','smoke_v08.py','audit_v085.py','display_audit086.py','oam096.py','CORE-DEBUG.txt','balance098.csv']
for n in names:
 helpers.extend([n+'.py',n+'.json',n+'.log']);files+=list((P/'qa').glob(n+'_*.png'))
files += [P/'qa'/n for n in helpers];files=sorted(set(files));assert all(x.is_file() for x in files)
out=P.parent/(V+'.zip');tmp=out.with_suffix('.zip.tmp')
with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for f in files:z.write(f,V+'/'+f.relative_to(P).as_posix())
with zipfile.ZipFile(tmp) as z:
 assert z.testzip() is None
 with tempfile.TemporaryDirectory(dir='/tmp',prefix='nightfall098-') as t:
  z.extractall(t)
  for f in files:assert (Path(t)/V/f.relative_to(P)).read_bytes()==f.read_bytes()
tmp.replace(out)
r={'file':str(out),'bytes':out.stat().st_size,'files':len(files),'ROM_SHA256':sha,'ZIP_SHA256':hashlib.sha256(out.read_bytes()).hexdigest(),'CRC':'PASS','extracted_bytes':'PASS'}
(P.parent/'package098-result.json').write_text(json.dumps(r,indent=2));print(json.dumps(r,indent=2))
