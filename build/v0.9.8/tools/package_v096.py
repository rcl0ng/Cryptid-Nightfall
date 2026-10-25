"""Ship only the exact tested ROM, with source/art and verified ZIP contents."""
from pathlib import Path
import json,hashlib,re,struct,zipfile,tempfile
P=Path(__file__).resolve().parents[1];V='Cryptid_Nightfall_v0.9.6';rom=P/(V+'.sfc');b=rom.read_bytes();sha=hashlib.sha256(b).hexdigest();h=b[0x7fc0:0x8000]
assert len(b)==4194304 and h[21:25]==bytes([32,2,12,3]);check=int.from_bytes(h[30:32],'little');comp=int.from_bytes(h[28:30],'little');assert check==(sum(b)&65535) and check^comp==65535
release=json.loads((P/'qa/final-build096.json').read_text());assert release['ROM_SHA256']==sha and release['only_version_label_and_header_checksums'];tested_sha=release['tested_gameplay_SHA256']
reports={}
final_checks=['features096','changes096','road096','loot096','clean-rebuild096']
for name in final_checks:
 report=json.loads((P/'qa'/f'{name}.json').read_text());assert report['ROM_SHA256']==tested_sha,(name,report.get('ROM_SHA256'),tested_sha);reports[name]=report
 log=(P/'qa'/f'{name}.log').read_text();assert 'PASS' in log and 'Traceback' not in log,name
baseline=json.loads((P/'qa/baseline-campaigns096.json').read_text())
for run in baseline['runs']:
 r=run['campaign'];d=run['display']
 assert r['ROM_SHA256']==d['ROM_SHA256'] and len(r['chapters'])==7 and all(c['badges']==3 for c in r['chapters'])
 assert not any(r[k] for k in ['dma_late','road_late','range_over','time_over']) and d['bad_count']==0
assert reports['features096']['transformation']['second_HP']==64 and reports['features096']['vesper_first_form']['missing_body_frames']==0
assert len(reports['features096']['morph_pulse_sequence'])==32
assert reports['changes096']['hud']['no_spacer_rows'] and reports['changes096']['hud']['center_rows']==['level','credits','badges']
assert reports['road096']['ufo_live_stress_frames']==4000 and reports['road096']['crash']['entrance_growth_stages']==list(range(7))
assert not reports['road096']['render']['dma_late'] and not reports['road096']['display']['bad_count']
assert len(reports['loot096']['cases'])==6
assert reports['clean-rebuild096']['byte_identical']
syms={}
for line in (P/(V+'.sym')).read_text().splitlines():
 parts=line.split()
 if len(parts)==2:
  try:syms[parts[1]]=int(parts[0],16)
  except ValueError:pass
for label in re.findall(r'(\w+):\s*\.incbin',(P/'src/data.asm').read_text()):
 if label in syms:assert syms[label]>>16>=128 and syms[label]&65535>=32768,(label,hex(syms[label]))
assert (syms['bossStage096']&65535)+6144<65536
(P/'SHA256SUMS.txt').write_text(sha+'  '+rom.name+'\n')
qa='CRYPTID: NIGHTFALL v0.9.6 — VALIDATION AND PROVENANCE\nROM SHA256: '+sha+'\n\n'
qa+='''RELEASE GAMEPLAY CHECKS PASSED
- Exactly three adjacent center HUD rows: level, credit coin/count, badge slots.
  Stale CONT? cleared, detailed24px weapons, foreground projectile rendering.
- Timed badge windows and pause; real-trigger collection and supply budget.
- Machine Gun tap/held behavior and final-boss first-form visibility.
-32-step morph pulse through16poses, both final HP drains, preserved resources.
-4,000frame UFO fight, cruising hull damage, shoulder scenery, persistent mangled
  wreck, seven entrance sizes, road stopping at arrival before defeat prompt.
- Weapon/health/credit enemy drops: six actual collections across field/highway.
- Isolated clean rebuild matched the tested gameplay ROM. The final build only
  updates the displayed version number to v0.9.6 and header checksums; a byte
  comparison verifies this. Test reports retain their original ROM hashes.
- ZIP CRC and every extracted byte
  are compared to the packaged source files by package_v096.py.

EARLIER-CANDIDATE BASELINE (NOT A FINAL-ROM FULL-CAMPAIGN CLAIM)
Solo and co-op campaigns completed all7chapters,14sections,21badges and both
final forms on an earlier v0.9.6 candidate. Both recorded zero assembled-pose
mismatches, late graphics/road uploads and hardware sprite overflow. Original
ROM hashes and results are preserved in qa/baseline-campaigns096.json.
The release gameplay checks cover the subsequent HUD, graphics and drop work.
Full campaigns were not repeated after those final changes.

Earlier development also exercised endings, save import, the old4-2 fixture,
weapon sound-event guards, boss-drop backgrounds and native music captures.
Those are development baselines, not fresh final-ROM regression claims.

Testing uses the Linux Snes9x IR Gun core and simulated lightgun inputs.
Numerical fixtures isolate edge cases; no Windows/Wiimote hardware certification
or human difficulty review is implied. The intermittent hardware audio freeze
and extra laser sound reports remain unconfirmed.
Use SRAM to upgrade; old-version emulator states are not upgrade files.
'''
(P/'QA.txt').write_text(qa)
(P/'AUDIT-v0.9.6.txt').write_text(qa)
files=list(P.glob('*.txt'))+[P/'Makefile',P/'hdr.asm',rom,P/(V+'.sym')]
files+=[x for x in (P/'src').iterdir() if x.suffix in ['.c','.inc','.asm'] and x.name!='nightfall.asm']
files+=list((P/'tools').glob('*.py'))
files+=[x for x in (P/'assets').rglob('*') if x.is_file() and x.suffix not in ['.obj','.srm','.ps','.so','.tmp']]
files+=list((P/'qa').glob('*.py'))+[P/'qa/encounter42-v090.json']
files.append(P/'qa/baseline-campaigns096.json');files.append(P/'qa/final-build096.json')
for x in (P/'qa').iterdir():
 if x.suffix not in ['.json','.log','.png']:continue
 if any(x.name==n+ext for n in final_checks for ext in ['.json','.log']) or any(x.name.startswith(n+'_') and x.suffix=='.png' for n in final_checks):files.append(x)
files=[x for x in files if not any(k in x.name for k in ['debug','failure','bad-','assembled_failure'])]
files=sorted(set(files));assert all(x.is_file() for x in files)
out=P.parent/(V+'.zip');temp=out.with_suffix('.zip.tmp')
with zipfile.ZipFile(temp,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for x in files:z.write(x,V+'/'+x.relative_to(P).as_posix())
with zipfile.ZipFile(temp) as z:
 assert z.testzip() is None
 assert not any(n.endswith(('.obj','.srm','.state1','.so','.ps')) for n in z.namelist())
 with tempfile.TemporaryDirectory(dir='/tmp',prefix='nightfall096-zip-') as td:
  z.extractall(td)
  for x in files:assert (Path(td)/V/x.relative_to(P)).read_bytes()==x.read_bytes()
temp.replace(out)
r=dict(file=str(out),bytes=out.stat().st_size,files=len(files),ROM_SHA256=sha,ZIP_SHA256=hashlib.sha256(out.read_bytes()).hexdigest(),CRC='PASS',extraction='PASS');(P.parent/'package096-result.json').write_text(json.dumps(r,indent=2));print(json.dumps(r,indent=2))
