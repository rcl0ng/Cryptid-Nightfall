"""Curate native sources, validate release evidence, atomically create compact ZIP."""
from pathlib import Path
import json,re,zipfile,hashlib,struct,shutil,sys
P=Path(__file__).resolve().parents[1];V='Cryptid_Nightfall_v0.8.6';rom=P/(V+'.sfc')
docs=['README.txt','CHANGES-v0.8.6.txt','QA.txt','SOUND-CREDITS.txt','CREDITS.txt','ART-SOURCES.txt','BUILD-ART.txt','LAUNCH-NOTES.txt','ROADMAP.txt']
tools=['music.py','import_sfx.py','sfx_map.py','assets_v085.py','chapter_menu_v085.py','native_codec.py','convert_art.py','verify.py','package_v085.py']
qa=['smoke_v08.py','play_v08.py','audit_v085.py','stress_v085.py','highway_v085.py','contracts_v085.py','rewards_v085.py','endings_v085.py','additions_v085.py','attack_v085.py','balance_v085.py','vesper_v085.py','regression_v085.py','audio_v085.py','laser_v085.py','TESTING.txt']
source=[P/n for n in ['Makefile','hdr.asm','src/nightfall.c','src/data.asm','src/render082.asm','src/v085.inc','src/sfx_map.inc']+docs]+[P/'tools'/n for n in tools]+[P/'qa'/n for n in qa]
source += [P/n for n in re.findall(r'\.incbin "([^"]+)"',(P/'src/data.asm').read_text())]
source += [P/'assets'/n for n in ['soundbank.asm','soundbank.bnk','soundbank.h','forest.it','bridge.it','swamp.it','desert.it','conspiracy.it','chase.it','lab.it','boss.it','clear.it']]
source += list((P/'assets/reference085').glob('*'))+list((P/'assets/audio').glob('*.wav'))+[P/'assets/audio/sfx-edits.json']
assert all(p.is_file() for p in source),[str(p) for p in source if not p.is_file()]
if '--stage' in sys.argv:
 D=P.parent/'source-rebuild-v085'/V;D.mkdir(parents=True,exist_ok=True)
 for p in sorted(set(source)):
  dest=D/p.relative_to(P);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,dest)
 print(D);sys.exit()
b=rom.read_bytes();h=b[0x7fc0:0x8000];checksum=struct.unpack_from('<H',h,30)[0];complement=struct.unpack_from('<H',h,28)[0]
assert len(b)==4194304 and h[21:25]==bytes([32,2,12,3]);assert checksum==(sum(b)&65535) and checksum^complement==65535
sha=hashlib.sha256(b).hexdigest()
for name in ['hybridVerified','soloVerified']:
 d=json.loads((P/'qa'/f'campaign-{name}.json').read_text());assert d['ROM_SHA256']==sha and len(d['chapters'])==7 and all(c['badges']==3 for c in d['chapters']);assert d['max_tiles']<=34 and d['max_objects']<=32;assert not any(d[k] for k in ['dma_late','road_late','range_over','time_over'])
for n in ['contracts','rewards','audio','vesper','laser']:
 d=json.loads((P/'qa'/f'{n}-v085.json').read_text());assert d.get('pass',d.get('pass_test',False)),n
assert len(json.loads((P/'qa/endings-v085.json').read_text()))==6
assert len(json.loads((P/'qa/balance-v085.json').read_text()))==6
for n in ['regression-verified.log','attack-verified.log','source-rebuild-v085.log']:
 s=(P/'qa'/n).read_text();assert 'PASS' in s and 'Traceback' not in s,n
(P/'SHA256SUMS.txt').write_text(sha+'  '+rom.name+'\n')
validation=dict(bytes=len(b),mapping='LoROM',SRAM_bytes=8192,checksum=hex(checksum),sha256=sha)
(P/'qa/rom-validation-v085.json').write_text(json.dumps(validation,indent=2))
include=source+[rom,P/(V+'.sym'),P/'SHA256SUMS.txt']
include += [P/'qa'/n for n in ['campaign-hybridVerified.json','campaign-soloVerified.json','contracts-v085.json','rewards-v085.json','audio-v085.json','laser-v085.json','vesper-v085.json','endings-v085.json','balance-v085.json','additions-v085.json','rom-validation-v085.json','source-rebuild-v085.log','regression-verified.log','attack-verified.log','build085-release.log']]
include += list((P/'qa').glob('checksVerified_*.png'))
out=P.parent/'release'/(V+'.zip');out.parent.mkdir(exist_ok=True);tmp=out.with_suffix('.zip.tmp')
with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for p in sorted(set(include)):z.write(p,V+'/'+str(p.relative_to(P)))
with zipfile.ZipFile(tmp) as z:
 assert z.testzip() is None
 assert not any(n.endswith(('.obj','.srm','.dll','.so','.ps')) for n in z.namelist())
 D=P.parent/'zip-extraction-check-v085';z.extractall(D);assert hashlib.sha256((D/V/rom.name).read_bytes()).hexdigest()==sha
 for p in set(include):assert (D/V/p.relative_to(P)).read_bytes()==p.read_bytes()
tmp.replace(out)
print(json.dumps(dict(zip=str(out),MiB=round(out.stat().st_size/1048576,2),files=len(set(include)),ROM_SHA256=sha,CRC='PASS',full_extraction='PASS')))
