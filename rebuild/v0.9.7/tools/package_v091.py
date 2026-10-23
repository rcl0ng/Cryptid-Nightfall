"""Package v0.9.1 only after matching ROM/QA checks, then CRC/extraction audit."""
from pathlib import Path
import json,hashlib,struct,re,zipfile,tempfile
P=Path(__file__).resolve().parents[1];V='Cryptid_Nightfall_v0.9.1';rom=P/(V+'.sfc');b=rom.read_bytes();sha=hashlib.sha256(b).hexdigest()
h=b[0x7fc0:0x8000];check,comp=struct.unpack_from('<H',h,30)[0],struct.unpack_from('<H',h,28)[0]
assert len(b)==4194304 and h[21:25]==bytes([32,2,12,3]);assert check==(sum(b)&65535) and check^comp==65535
for run in ['solo091','coop091']:
 r=json.loads((P/'qa'/f'campaign-{run}.json').read_text());assert r['ROM_SHA256']==sha and len(r['chapters'])==7 and all(x['badges']==3 for x in r['chapters']);assert not any(r[k] for k in ['dma_late','road_late','range_over','time_over'])
 r=json.loads((P/'qa'/f'{run}-display.json').read_text());assert r['ROM_SHA256']==sha and not r['bad_count']
r=json.loads((P/'qa/regression091.json').read_text());assert r['ROM_SHA256']==sha and r['boundary_recovery_cases']==108 and r['slow_and_missed_shots']['reached_boss']
r=json.loads((P/'qa/presentation091.json').read_text());assert r['ROM_SHA256']==sha and len(r['boss_checks'])==7 and not r['display']['bad_count'] and r['score_layouts']['coop_game']==358023 and r['unloaded_attack_gate'].startswith('PASS')
for n in ['solo091','coop091','regression091','presentation091','clean-rebuild091']:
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
 if '091' not in x.name or x.suffix not in ['.json','.log','.png']:continue
 if 'debug' in x.name or x.name.startswith('bad-'):continue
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
 with tempfile.TemporaryDirectory(dir=P.parent,prefix='v091-zip-check-') as td:
  z.extractall(td)
  for x in files:assert (Path(td)/V/x.relative_to(P)).read_bytes()==x.read_bytes()
temp.replace(out)
result=dict(file=str(out),bytes=out.stat().st_size,files=len(files),ROM_SHA256=sha,ZIP_SHA256=hashlib.sha256(out.read_bytes()).hexdigest(),CRC='PASS',extraction='PASS')
(P.parent/'package091-result.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
