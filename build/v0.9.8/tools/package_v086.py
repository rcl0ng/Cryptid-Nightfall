"""Package the tested native ROM and rebuild sources, verifying ZIP extraction."""
from pathlib import Path
import re,json,struct,hashlib,zipfile,shutil,sys
P=Path(__file__).resolve().parents[1];V='Cryptid_Nightfall_v0.8.6';rom=P/(V+'.sfc')
docs=['README.txt','CHANGES-v0.8.6.txt','QA.txt','SOUND-CREDITS.txt','CREDITS.txt','ART-SOURCES.txt','BUILD-ART.txt','LAUNCH-NOTES.txt','ROADMAP.txt']
files=[P/n for n in ['Makefile','hdr.asm','src/nightfall.c','src/data.asm','src/render082.asm','src/v085.inc','src/sfx_map.inc']+docs]
files += list((P/'tools').glob('*.py'))+[P/'qa'/n for n in ['smoke_v08.py','play_v08.py','play_display086.py','audit_v085.py','display_audit086.py','observe_display.py','boss_display086.py','focused086.py','pickup086.py','projectile086.py','overlay086.py','highway086.py','hero_audio086.py','attack_v085.py']]
files += [P/n for n in re.findall(r'\.incbin "([^"]+)"',(P/'src/data.asm').read_text())]
files += [P/'assets'/n for n in ['soundbank.asm','soundbank.bnk','soundbank.h','forest.it','bridge.it','swamp.it','desert.it','conspiracy.it','chase.it','lab.it','boss.it','clear.it','grow0.pic','scene38.png']]
files += list((P/'assets/reference085').glob('*'))+list((P/'assets/reference086').glob('*'))+list((P/'assets/audio').glob('*.wav'))+[P/'assets/audio/sfx-edits.json',P/'assets/audio/hero-voice-edits086.json']
# The source growth atlas is split for ROM packing, but retained for regeneration/QA.
files += [P/'assets'/f'grow{k}.pic' for k in range(18)]
assert all(p.is_file() for p in files),[str(p) for p in files if not p.is_file()]
if '--stage' in sys.argv:
 D=P.parent/'source-rebuild-v086'/V
 if D.exists():shutil.rmtree(D)
 for p in sorted(set(files)):
  dest=D/p.relative_to(P);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,dest)
 print(D);sys.exit()
symbols={}
for line in (P/(V+'.sym')).read_text().splitlines():
 a=line.split()
 if len(a)==2:
  try:symbols[a[1]]=int(a[0],16)
  except ValueError:pass
for label in re.findall(r'(\w+):\s*\.incbin', (P/'src/data.asm').read_text()):
 if label not in symbols:continue # Unreferenced asset sections are discarded by the linker.
 addr=symbols[label];assert (addr>>16)>=128 and (addr&65535)>=32768,('unsafe ROM asset bank',label,hex(addr))
b=rom.read_bytes();h=b[0x7fc0:0x8000];sha=hashlib.sha256(b).hexdigest();check=struct.unpack_from('<H',h,30)[0];comp=struct.unpack_from('<H',h,28)[0]
assert len(b)==4194304 and h[21:25]==bytes([32,2,12,3])
assert check==(sum(b)&65535) and check^comp==65535
for run in ['finalHybrid086','finalSolo086']:
 d=json.loads((P/'qa'/f'campaign-{run}.json').read_text());assert d['ROM_SHA256']==sha and len(d['chapters'])==7 and all(c['badges']==3 for c in d['chapters'])
 assert d['max_tiles']<=34 and d['max_objects']<=32
 assert not any(d[k] for k in ['dma_late','road_late','range_over','time_over']),d
for f in ['finalHybrid086-display.json','boss-display086.json']:
 d=json.loads((P/'qa'/f).read_text());assert d['ROM_SHA256']==sha and not d['bad_count'],d
d=json.loads((P/'qa/highway086.json').read_text());assert d['ROM_SHA256']==sha and d['mode7_frames']>=3600 and not any(d[k] for k in ['dma_late','road_late','range_over','time_over'])
d=json.loads((P/'qa/display-observed.json').read_text());assert d['ROM_SHA256']==sha and not d['bad'] and d['checked']>1000
for f in ['final-continue086.log','final-pickup086.log','final-projectile086.log','final-overlay086.log','final-highway086.log','final-hero-audio086.log','final-attack086.log','source-rebuild086.log']:
 s=(P/'qa'/f).read_text();assert 'PASS' in s and 'Traceback' not in s,f
(P/'SHA256SUMS.txt').write_text(sha+'  '+rom.name+'\n')
files += [rom,P/(V+'.sym'),P/'SHA256SUMS.txt']
files += [P/'qa'/n for n in ['campaign-finalHybrid086.json','campaign-finalSolo086.json','finalHybrid086-display.json','boss-display086.json','display-observed.json','final-growth086.log','final-continue086.log','final-pickup086.log','final-projectile086.log','final-overlay086.log','final-highway086.log','final-hero-audio086.log','final-attack086.log','source-rebuild086.log','build086.log']]
files += [P/'qa/highway086.json',P/'qa/highway086_montage.png',P/'qa/hero-audio086.json']
files += list((P/'qa').glob('finalOverlay086_*.png'))
files += list((P/'qa').glob('finalHybrid086_*.png'))+list((P/'qa').glob('finalContinue086_*.png'))
out=P.parent/'release'/(V+'.zip');tmp=out.with_suffix('.zip.tmp');out.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for p in sorted(set(files)):z.write(p,V+'/'+str(p.relative_to(P)))
with zipfile.ZipFile(tmp) as z:
 assert z.testzip() is None
 assert not any(n.endswith(('.obj','.srm','.so','.ps')) for n in z.namelist())
 D=P.parent/'zip-extraction-check-v086';z.extractall(D)
 for p in set(files):assert (D/V/p.relative_to(P)).read_bytes()==p.read_bytes()
tmp.replace(out);print(json.dumps(dict(file=str(out),bytes=out.stat().st_size,files=len(set(files)),ROM_SHA256=sha,CRC='PASS',extraction='PASS')))
