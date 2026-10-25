"""Package only current v0.9.62 source/assets and focused release evidence."""
from pathlib import Path
import hashlib,json,zipfile,tempfile
P=Path(__file__).resolve().parents[1];V='Cryptid_Nightfall_v0.9.62';rom=P/(V+'.sfc');raw=rom.read_bytes();sha=hashlib.sha256(raw).hexdigest()
assert len(raw)==4194304 and raw[0x7fd5:0x7fd9]==bytes([32,2,12,3]) and b'v0.9.62' in raw
checksum=int.from_bytes(raw[0x7fde:0x7fe0],'little');complement=int.from_bytes(raw[0x7fdc:0x7fde],'little');assert checksum==(sum(raw)&65535) and checksum^complement==65535
reports={}
for name in ['release062','art062']:
 report=json.loads((P/'qa'/f'{name}.json').read_text());log=(P/'qa'/f'{name}.log').read_text();assert report['ROM_SHA256']==sha and 'PASS' in log and 'Traceback' not in log,name;reports[name]=report
r=reports['release062'];run=r['sustained_coop_fire'];assert run['longest_lunge_loading_frames']<90 and not run['render']['dma_late'] and not run['display']['bad_count']
assert r['pending_lunge_visible_body_takes_damage']['after_HP']<r['pending_lunge_visible_body_takes_damage']['before_HP']
assert r['rocket_splash']['nearby_kills']>=2 and r['rocket_splash']['outside_radius_unchanged']
assert len(r['death_effects']['mechanical_red_organic_green_organic'])==3 and reports['art062']['frames_with_matching_masks_and_bounds']==288
qa=f'''CRYPTID: NIGHTFALL v0.9.62 — FOCUSED RELEASE VALIDATION
ROM SHA256: {sha}

Sustained two-player Machine Gun firing: {run['frames']} video frames,
accepted shots {run['shots']}. Actor uploads: {run['actor_uploads']}.
Longest observed initial lunge graphics wait: {run['longest_lunge_loading_frames']} video frames.
This bounded initial upload is not an invulnerability window: the displayed
normal sprite remains shootable while the lunge art is pending.
Observed walking/flight poses per actor slot: {run['unique_poses_per_slot']}.
Projectile launches were checked against the visible attacker's bounds/age.
Observed launch samples: {len(run['visible_projectile_origins'])}.
Frame-start sprite assembly matched source poses; no late DMA or sprite overflow.

An intentionally held-back lunge upload still accepted a real pistol shot on the
visible normal sprite and reduced its HP. A rocket shot between two nearby
stationary fixture enemies killed both; a distant target retained its HP.
The impact appeared in native OAM. Actual kills emitted fire, red organic and
green organic sprites. All288normal art frames matched their masks/bounds;
three rotated section atlases preserved the active gun and shared icons.
The Chapter1 music file is byte-identical to the preserved v0.9.5 original.

QA uses the Linux Snes9x IR Gun debug core and simulated lightgun inputs.
The pressure run uses normal encounter AI; short numerical fixtures isolate
pending-art damage, splash geometry and material effects. It is not a human
playthrough or Windows/Wiimote hardware certification. Full campaigns and older
unreported bugs were not rerun. Hardware audio reports remain unconfirmed.
ZIP CRC and every extracted file are compared during packaging.
'''
(P/'QA.txt').write_text(qa);(P/'SHA256SUMS.txt').write_text(sha+'  '+rom.name+'\n')
rootnames=['README.txt','CHANGES-v0.9.62.txt','BUILD-ART.txt','ART-SOURCES.txt','SOUND-CREDITS.txt','QA.txt','SHA256SUMS.txt','Makefile','hdr.asm',rom.name,V+'.sym']
files=[P/n for n in rootnames if (P/n).is_file()]
files += [x for x in P.glob('*LICENSE*') if x.is_file()]
files += [x for x in (P/'src').iterdir() if x.suffix in ['.c','.inc','.asm'] and x.name!='nightfall.asm']
files += list((P/'tools').glob('*.py'))
files += [x for x in (P/'assets').rglob('*') if x.is_file() and x.suffix not in ['.obj','.ps','.srm','.sfc','.so','.tmp'] and '__pycache__' not in x.parts]
helpers=['release062.py','art062.py','smoke_v08.py','audit_v085.py','display_audit086.py','oam096.py','release062.json','release062.log','art062.json','art062.log']
files += [P/'qa'/n for n in helpers]
files += list((P/'qa').glob('release062_*.png'))
files=sorted(set(files));assert all(x.is_file() for x in files)
out=P.parent/(V+'.zip');tmp=out.with_suffix('.zip.tmp')
with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for x in files:z.write(x,V+'/'+x.relative_to(P).as_posix())
with zipfile.ZipFile(tmp) as z:
 assert z.testzip() is None
 with tempfile.TemporaryDirectory(dir='/tmp',prefix='nightfall062-') as td:
  z.extractall(td)
  for x in files:assert (Path(td)/V/x.relative_to(P)).read_bytes()==x.read_bytes()
tmp.replace(out)
r={'file':str(out),'bytes':out.stat().st_size,'files':len(files),'ROM_SHA256':sha,'ZIP_SHA256':hashlib.sha256(out.read_bytes()).hexdigest(),'CRC':'PASS','extracted_bytes':'PASS'};(P.parent/'package062-result.json').write_text(json.dumps(r,indent=2));print(json.dumps(r,indent=2))
