"""Validate the versioned RetroBat distribution and load its actual assets on Linux."""
from pathlib import Path
import os,sys,json,hashlib,zipfile,subprocess,re,xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'qa'))
from harness import Host
version=re.search(r'#define CN_VERSION "([^"]+)"',(root/'src/version.h').read_text())[1]
name=f'Cryptid_Nightfall_Plus_v{version}_RetroBat_Windows_x64'
folder=root/'dist'/name
archive=root/'dist'/(name+'.zip')
rb=folder/'RetroBat'
rom=rb/'roms/cryptidnightfallplus'
manifest=json.loads((folder/'BUILD.json').read_text())
checks=[]
def check(name,value):
 assert value,name
 checks.append(name)
 print('PASS',name,flush=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
check('Versioned archive below GitHub file limit',archive.stat().st_size<100*1024*1024)
check('Manifest version matches core and records clean source',manifest['version']==version and not manifest['source_has_changes'])
dll=rb/'emulators/retroarch/cores/cryptid_nightfall_plus_libretro.dll'
check('Packaged DLL matches built DLL and recorded SHA256',sha(dll)==manifest['core_sha256']==sha(root/'build/cryptid_nightfall_plus_libretro.dll'))
pe=subprocess.check_output(['objdump','-p',str(dll)],text=True)
check('Windows x64 DLL has only standard Windows dependencies',all(x in ['KERNEL32.dll','msvcrt.dll'] for x in [r.split('DLL Name:')[1].strip() for r in pe.splitlines() if 'DLL Name:' in r]) and 'pei-x86-64' in pe)
check('Release DLL exports libretro API without fixtures','retro_run' in pe and 'retro_load_game' in pe and 'cn_test_' not in pe)
check('Comic damage asset includes lossless alpha',(rom/'assets/art/feedback-damaged.jpg').is_file() and (rom/'assets/art/feedback-damaged.alpha.png').is_file())
check('New entrance facade includes lossless alpha',(rom/'assets/art/bunker-entry.jpg').is_file() and (rom/'assets/art/bunker-entry.alpha.png').is_file())
check('Marker is packaged',(rom/'CryptidNightfallPlus.game').read_bytes().startswith(b'CNPL'))
for p in [rom/'gamelist.xml',rb/'emulationstation/.emulationstation/es_systems_cryptidnightfallplus.cfg']:
 ET.parse(p)
check('Gamelist and RetroBat system XML parse',True)
config=(rb/'emulators/retroarch/config/Cryptid Nightfall Plus/Cryptid Nightfall Plus.cfg').read_text()
check('Both ports use hybrid device 5377',all(f'input_libretro_device_p{p} = "5377"' in config for p in [1,2]))
launcher=(rb/'Launch-Cryptid-Nightfall-Plus.cmd').read_bytes()
check('Windows launcher uses CRLF and references included DLL',b'cryptid_nightfall_plus_libretro.dll' in launcher and b'\r\n' in launcher and b'\n' not in launcher.replace(b'\r\n',b''))
for f in ['PLUS-GUIDE.pdf','VERIFICATION.md','PROGRESS.md','BASELINE-RULES.md','SOUND-CREDITS.txt','CASE-NAME-SUGGESTIONS.txt','CHAPTER7-ENEMY-SPRITE-GUIDE-v0.4.pdf','SCENE-MAP-v0.2.json','ENTRANCE-v0.4.json','CHANGELOG-v0.4.md','QA-RESULTS-v0.4.json','CPU-TIMINGS-v0.4.json','UFO-SWEEP-TIMINGS-v0.4.json']:
 check('Documentation '+f,(folder/'Documentation'/f).is_file())
check('SHA256 sidecar matches final archive',archive.with_suffix('.zip.sha256').read_text().split()[0]==sha(archive))
# package.py has already checked the complete ZIP CRC; inspect manifest paths too.
with zipfile.ZipFile(archive) as z:
 check('Archive includes BUILD metadata and Windows launcher','BUILD.json' in z.namelist() and 'RetroBat/Launch-Cryptid-Nightfall-Plus.cmd' in z.namelist())
os.environ['CN_QA_CORE']=str(root/'build/cryptid_nightfall_plus_qa.so')
h=Host(content=rom/'CryptidNightfallPlus.game')
try:
 h.run(30)
 h.capture(root/'build/final-packaged-title.png')
 for chapter in range(7):
  for sec in [0,1]:
   h.start(chapter,sec,0,1);h.run(15)
   check(f'Actual package assets: Chapter {chapter+1} Stage {sec+1}',h.get(42)==0)
  for beat in range(3):
   h.lib.cn_test_scene_v02(beat);h.run(1)
   check(f'Actual package story: Chapter {chapter+1} beat {beat}',h.get(42)==0)
 for boss in range(8):
  h.start(min(boss,6),1,2 if boss==7 else 1,1);h.run(15)
  check(f'Actual package assets: Boss form {boss}',h.get(42)==0)
 h.start(5,1,1,1);h.lib.cn_test_v04_entrance(480);h.capture(root/'build/final-packaged-entrance.png')
 check('Actual package entrance route loads its facade and doors',h.get(42)==0)
 h.lib.cn_test_action(11,0);h.run(60)
 check('Actual package UFO sweep loads without omitted artwork',h.get(42)==0)
finally:h.close()
(root/'build/final-package-checks.json').write_text(json.dumps(dict(checks=checks,passed=True,archive_sha256=sha(archive),windows_runtime_tested=False),indent=2))
print('All',len(checks),'packaging checks passed.',flush=True)
