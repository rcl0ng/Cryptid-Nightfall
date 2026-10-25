"""Package only matching v0.9.0 source/assets and freshly checked QA evidence."""
from pathlib import Path
import re,json,struct,hashlib,zipfile,shutil,tempfile
P=Path(__file__).resolve().parents[1];V='Cryptid_Nightfall_v0.9.0';rom=P/(V+'.sfc');b=rom.read_bytes();sha=hashlib.sha256(b).hexdigest()
h=b[0x7fc0:0x8000];check,comp=struct.unpack_from('<H',h,30)[0],struct.unpack_from('<H',h,28)[0]
assert len(b)==4194304 and h[21:25]==bytes([32,2,12,3]);assert check==(sum(b)&65535) and check^comp==65535
for run in ['final090c','solo090c']:
 r=json.loads((P/'qa'/f'campaign-{run}.json').read_text());assert r['ROM_SHA256']==sha and len(r['chapters'])==7 and all(x['badges']==3 for x in r['chapters']);assert not any(r[k] for k in ['dma_late','road_late','range_over','time_over'])
 r=json.loads((P/'qa'/f'{run}-display.json').read_text());assert r['ROM_SHA256']==sha and not r['bad_count']
for ch in range(1,8):
 r=json.loads((P/'qa'/f'boss-prompt090-ch{ch}.json').read_text());assert r['ROM_SHA256']==sha and r['held_rejected'] and r['advanced_to']==2
for n in ['features090.json','bursts090.json','highway086.json','boss-buffer-final090.json']:
 r=json.loads((P/'qa'/n).read_text());assert r['ROM_SHA256']==sha,(n,r['ROM_SHA256'],sha)
 if n.startswith('boss-buffer'):assert not r['bad'] and r['checked']>=22000
for n in ['features090.log','continue090.log','menu090.log','bursts090.log','road090.log','pickup090.log','projectile090.log','overlay090.log','boss090.log','clean-rebuild090.log','boss-buffer-final.log','safety090.log','boss-prompt090.log']:
 s=(P/'qa'/n).read_text();assert 'PASS' in s and 'Traceback' not in s,n
r=json.loads((P/'qa/audio-stress.json').read_text());assert len(r)==5 and all(x['ROM_SHA256']==sha and x['sounds'][4]==80 and x['held_sounds'][4]==0 for x in r)
# All linked graphics must live in upper LoROM mirrors, never WRAM banks.
symbols={}
for line in (P/(V+'.sym')).read_text().splitlines():
 a=line.split()
 if len(a)==2:
  try:symbols[a[1]]=int(a[0],16)
  except ValueError:pass
for label in re.findall(r'(\w+):\s*\.incbin',(P/'src/data.asm').read_text()):
 if label in symbols:assert symbols[label]>>16>=128 and symbols[label]&65535>=32768,(label,hex(symbols[label]))
(P/'SHA256SUMS.txt').write_text(sha+'  '+rom.name+'\n')
files=[P/n for n in ['Makefile','hdr.asm','README.txt','CHANGES-v0.9.0.txt','QA.txt','SOUND-CREDITS.txt','CREDITS.txt','ART-SOURCES.txt','BUILD-ART.txt','LAUNCH-NOTES.txt','ROADMAP.txt','SHA256SUMS.txt',rom.name,V+'.sym']]
files += [x for x in (P/'src').iterdir() if x.suffix in ['.c','.inc','.asm'] and x.name!='nightfall.asm']
files += list((P/'tools').glob('*.py'))
files += [x for x in (P/'assets').rglob('*') if x.is_file() and x.suffix not in ['.obj','.srm','.ps','.so','.asm.tmp']]
files += list((P/'qa').glob('*.py'))
for pattern in ['*090*.json','*090*.log','*090*.png','audio-stress.json','menu-runtime.json','highway086.json','highway086_montage.png','build090.log','boss-buffer-final.log']:
 files += list((P/'qa').glob(pattern))
# Superseded intermediate test runs are excluded, not misrepresented as final evidence.
files=[x for x in files if x.name not in ['campaign-final090.json','final090-display.json','campaign-solo090.json','solo090-display.json','campaign090.log','solo090.log','boss-buffer-before_fix090.json'] and not x.name.startswith('before_fix090')]
# Keep final-run pictures and metadata, never intermediate ROM evidence.
allowed_png=('final090c_','solo090c_','features090_','continue090_','menu090_','burst090_','road090_','pickup090_','projectile090_','overlay090_','boss090_','safety090_','boss_prompt090_')
files=[x for x in files if not (x.parent==P/'qa' and x.suffix=='.png' and not (x.name.startswith(allowed_png) or x.name=='highway086_montage.png'))]
files=[x for x in files if not (x.parent==P/'qa' and ('final090b' in x.name or 'solo090b' in x.name))]
# Optional reports from development iterations must not masquerade as this ROM.
clean=[]
for x in files:
 if x.parent==P/'qa' and x.suffix=='.json':
  value=json.loads(x.read_text())
  if isinstance(value,dict) and 'ROM_SHA256' in value and value['ROM_SHA256']!=sha:continue
 clean.append(x)
files=sorted(set(clean));assert all(x.is_file() for x in files)
out=P.parent/(V+'.zip');temp=out.with_suffix('.zip.tmp')
with zipfile.ZipFile(temp,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for x in files:z.write(x,V+'/'+x.relative_to(P).as_posix())
with zipfile.ZipFile(temp) as z:
 assert z.testzip() is None
 assert not any(n.endswith(('.obj','.srm','.so','.ps')) for n in z.namelist())
 with tempfile.TemporaryDirectory(dir=P.parent,prefix='v090-zip-check-') as td:
  z.extractall(td)
  for x in files:assert (Path(td)/V/x.relative_to(P)).read_bytes()==x.read_bytes()
temp.replace(out)
print(json.dumps(dict(file=str(out),bytes=out.stat().st_size,files=len(files),ROM_SHA256=sha,CRC='PASS',extraction='PASS'),indent=2))
