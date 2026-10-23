"""Package v0.9.5 only after matching ROM/QA checks, then CRC/extraction audit."""
from pathlib import Path
import json,hashlib,struct,re,zipfile,tempfile
P=Path(__file__).resolve().parents[1];V='Cryptid_Nightfall_v0.9.5';rom=P/(V+'.sfc');b=rom.read_bytes();sha=hashlib.sha256(b).hexdigest()
h=b[0x7fc0:0x8000];check,comp=struct.unpack_from('<H',h,30)[0],struct.unpack_from('<H',h,28)[0]
assert len(b)==4194304 and h[21:25]==bytes([32,2,12,3]);assert check==(sum(b)&65535) and check^comp==65535
r=json.loads((P/'qa/save095.json').read_text());assert r['ROM_SHA256']==sha and r['preserved']
for run in ['solo095','coop095']:
 r=json.loads((P/'qa'/f'campaign-{run}.json').read_text());assert r['ROM_SHA256']==sha and len(r['chapters'])==7 and all(x['badges']==3 for x in r['chapters']);assert not any(r[k] for k in ['dma_late','road_late','range_over','time_over'])
 r=json.loads((P/'qa'/f'{run}-display.json').read_text());assert r['ROM_SHA256']==sha and not r['bad_count']
r=json.loads((P/'qa/regression095.json').read_text());assert r['ROM_SHA256']==sha and r['boundary_recovery_cases']==108 and r['slow_and_missed_shots']['reached_boss']
r=json.loads((P/'qa/features095.json').read_text());assert r['ROM_SHA256']==sha and r['vesper_first_form']['missing_body_frames']==0 and r['transformation']['second_HP']==64 and r['transformation']['resources_preserved'] and not r['display']['bad_count']
r=json.loads((P/'qa/road095.json').read_text());assert r['ROM_SHA256']==sha and len(r['road_motion'])==5 and r['ufo_live_stress_frames']==4000 and r['ufo_prompt']['held_trigger_rejected'] and not r['render']['dma_late']
r=json.loads((P/'qa/endings095.json').read_text());assert r['ROM_SHA256']==sha and len(r['pages'])==15 and all(x['inside_panel'] for x in r['pages'])
for run in ['solo095','coop095']:
 r=json.loads((P/'qa'/f'campaign-{run}.json').read_text());assert r['chapters'][5]['roster']==sum(1<<k for k in [1,3,14,16])
for extra in ['notes095','highway095','pickups095']:
 r=json.loads((P/'qa'/f'{extra}.json').read_text());assert r['ROM_SHA256']==sha
assert json.loads((P/'qa/art-rebuild095.json').read_text())['changed']==[]
for n in ['solo095','coop095','regression095','features095','road095','endings095','save095','clean-rebuild095']:
 s=(P/'qa'/f'{n}.log').read_text();assert 'PASS' in s and 'Traceback' not in s,n
symbols={}
for line in (P/(V+'.sym')).read_text().splitlines():
 a=line.split()
 if len(a)==2:
  try:symbols[a[1]]=int(a[0],16)
  except ValueError:pass
for label in re.findall(r'(\w+):\s*\.incbin',(P/'src/data.asm').read_text()):
 if label in symbols:assert symbols[label]>>16>=128 and symbols[label]&65535>=32768,(label,hex(symbols[label]))
(P/'SHA256SUMS.txt').write_text(sha+'  '+rom.name+'\n')
files=list(P.glob('*.txt'))+[P/'Makefile',P/'hdr.asm',rom,P/(V+'.sym')]
files += [x for x in (P/'src').iterdir() if x.suffix in ['.c','.inc','.asm'] and x.name!='nightfall.asm']
files += list((P/'tools').glob('*.py'))
files += [x for x in (P/'assets').rglob('*') if x.is_file() and x.suffix not in ['.obj','.srm','.ps','.so','.tmp']]
files += list((P/'qa').glob('*.py'))+[P/'qa/encounter42-v090.json']
for x in (P/'qa').iterdir():
 if '095' not in x.name or x.suffix not in ['.json','.log','.png','.gif']:continue
 if any(k in x.name for k in ['debug','failure','bad-']):continue
 if x.suffix=='.json':
  value=json.loads(x.read_text())
  if isinstance(value,dict) and 'ROM_SHA256' in value:assert value['ROM_SHA256']==sha,x.name
 files.append(x)
files=sorted(set(files));assert all(x.is_file() for x in files)
out=P.parent/(V+'.zip');temp=out.with_suffix('.zip.tmp')
with zipfile.ZipFile(temp,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for x in files:z.write(x,V+'/'+x.relative_to(P).as_posix())
with zipfile.ZipFile(temp) as z:
 assert z.testzip() is None
 assert not any(n.endswith(('.obj','.srm','.state1','.so','.ps')) for n in z.namelist())
 with tempfile.TemporaryDirectory(dir=P.parent,prefix='v095-zip-check-') as td:
  z.extractall(td)
  for x in files:assert (Path(td)/V/x.relative_to(P)).read_bytes()==x.read_bytes()
temp.replace(out)
result=dict(file=str(out),bytes=out.stat().st_size,files=len(files),ROM_SHA256=sha,ZIP_SHA256=hashlib.sha256(out.read_bytes()).hexdigest(),CRC='PASS',extraction='PASS')
(P.parent/'package095-result.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
