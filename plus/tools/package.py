"""Assemble a versioned Windows RetroBat overlay without user configuration."""
from pathlib import Path
import argparse,json,re,shutil,zipfile,hashlib,subprocess
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--wip',action='store_true');ap.add_argument('--jpeg-quality',type=int,default=88);args=ap.parse_args()
 label='WIP' if args.wip else 'TEST CANDIDATE'
 version=re.search(r'#define CN_VERSION "([^"]+)"',(ROOT/'src/version.h').read_text())[1]
 name=f'Cryptid_Nightfall_Plus_v{version}_RetroBat_Windows_x64'+('_WIP' if args.wip else '')
 dest=ROOT/'dist'/name
 if dest.exists():shutil.rmtree(dest)
 rb=dest/'RetroBat';ra=rb/'emulators/retroarch';rom=rb/'roms/cryptidnightfallplus'
 for p in [ra/'cores',ra/'info',ra/'config/Cryptid Nightfall Plus',rom/'assets/art',rom/'assets/music',rb/'emulationstation/.emulationstation',dest/'Documentation']:p.mkdir(parents=True,exist_ok=True)
 dll=ROOT/'build/cryptid_nightfall_plus_libretro.dll'
 if not dll.exists():raise SystemExit('Build the Windows DLL first')
 shutil.copy2(dll,ra/'cores'/dll.name);shutil.copy2(ROOT/'CryptidNightfallPlus.game',rom/'CryptidNightfallPlus.game')
 # These three paintings are development references; the native road and UFO
 # beam use their own renderer. All chapter, roster and ending assets remain.
 omit={'highway-1','highway-2','boss-05-sweep','entrance-01'}|{f'dialogue-{i:02d}' for i in range(1,7)}
 meta=json.loads((ROOT/'assets/art/manifest.json').read_text())
 for p in (ROOT/'assets/art').iterdir():
  if not p.is_file() or p.name=='manifest.json':continue
  base=p.name.removesuffix('.alpha.png').removesuffix('.jpg')
  if base in omit:continue
  q=rom/'assets/art'/p.name
  if p.suffix=='.jpg':Image.open(p).convert('RGB').save(q,quality=args.jpeg_quality,subsampling=0,optimize=True)
  else:shutil.copy2(p,q)
 meta['textures']={k:v for k,v in meta['textures'].items() if k not in omit};meta['format']=f'JPEG RGB{args.jpeg_quality} download encoding + PNG lossless alpha';(rom/'assets/art/manifest.json').write_text(json.dumps(meta,indent=2))
 for p in (ROOT/'assets/music').iterdir():
  if p.is_file():shutil.copy2(p,rom/'assets/music'/p.name)
 Image.open(ROOT/'assets/source/title.png').convert('RGB').resize((960,540),Image.Resampling.LANCZOS).save(rom/'image.png')
 (rom/'gamelist.xml').write_text(f'''<?xml version="1.0"?><gameList><game><path>./CryptidNightfallPlus.game</path><name>Cryptid Nightfall Plus v{version} ({label})</name><desc>Seven-chapter HD libretro remake. Complete campaign test candidate; Windows and controller playtesting pending.</desc><image>./image.png</image><developer>RC Long</developer><publisher>RC Long</publisher><genre>Lightgun / Horror</genre><players>1-2</players></game></gameList>''')
 (rb/'emulationstation/.emulationstation/es_systems_cryptidnightfallplus.cfg').write_text('''<?xml version="1.0"?>
<systemList><system><fullname>Cryptid Nightfall Plus</fullname><hardware>port</hardware><manufacturer>RC Long</manufacturer><release>2026</release><name>cryptidnightfallplus</name><path>~\\..\\roms\\cryptidnightfallplus</path><extension>.game .GAME</extension><command>"%HOME%\\emulatorLauncher.exe" -gameinfo %GAMEINFOXML% %CONTROLLERSCONFIG% -system %SYSTEM% -emulator %EMULATOR% -core %CORE% -rom %ROM%</command><platform>pc</platform><theme>ports</theme><group>ports</group><emulators><emulator name="libretro"><cores><core>cryptid_nightfall_plus</core></cores></emulator></emulators></system></systemList>
''')
 (ra/'info/cryptid_nightfall_plus_libretro.info').write_text(f'''display_name = "Cryptid Nightfall Plus v{version} ({label})"
authors = "RC Long|Codex/ GPT"
supported_extensions = "game"
corename = "Cryptid Nightfall Plus"
systemname = "Cryptid Nightfall Plus"
systemid = "pc"
licenses = "See included third-party notices"
categories = "Game"
supports_no_game = "false"
firmware_count = "0"
savestate = "true"
block_extract = "false"
''')
 override='''input_libretro_device_p1 = "5377"
input_libretro_device_p2 = "5377"
video_aspect_ratio_auto = "true"
video_scale_integer = "false"
video_shader_enable = "false"
input_overlay_enable = "false"
config_save_on_exit = "false"
'''
 (ra/'config/Cryptid Nightfall Plus/Cryptid Nightfall Plus.cfg').write_text(override)
 sep=chr(92)
 launch_lines=['@echo off','setlocal',f'cd /d "%~dp0emulators{sep}retroarch"','if not exist "retroarch.exe" (','  echo Copy the contents of the included RetroBat folder into your actual RetroBat root first.','  pause','  exit /b 1',')',f'"retroarch.exe" --verbose --log-file "cryptid-nightfall-plus-launch.log" --appendconfig "config{sep}Cryptid Nightfall Plus{sep}Cryptid Nightfall Plus.cfg" -L "cores{sep}cryptid_nightfall_plus_libretro.dll" "%~dp0roms{sep}cryptidnightfallplus{sep}CryptidNightfallPlus.game"']
 (rb/'Launch-Cryptid-Nightfall-Plus.cmd').write_bytes(((chr(13)+chr(10)).join(launch_lines)+chr(13)+chr(10)).encode('ascii'))
 readme=f'''CRYPTID NIGHTFALL PLUS v{version} — {label} PACKAGE

This package contains the full campaign implementation.
See Documentation/VERIFICATION.md for measured checks and remaining playtest limitations.
Windows runtime and physical controller testing are pending.

INSTALL
1. Close RetroBat and RetroArch.
2. Copy the CONTENTS of this package's RetroBat folder into your existing RetroBat root.
   It adds a separate Cryptid Nightfall Plus system/core. It does not include RetroArch itself.
3. Restart RetroBat. Open Cryptid Nightfall Plus under Ports.
   Or run Launch-Cryptid-Nightfall-Plus.cmd from your RetroBat root.
4. Select Wiimote IR Hybrid (left analog + buttons) for both ports if needed.
   Keep your existing Lichtknarre/vJoy/VirtualHere controller bindings.

CONTROLS
Left analog X/Y: absolute full-screen aim, independently for each player.
RetroPad B: Trigger. RetroPad A: reload/back.
Start: start/pause; P2 Start joins solo play. Select/Minus: title leaderboard.
D-pad: all menus, named saves and initials. Trigger selects a key; Start accepts the name.
Credit loss: wait one second, then press Reload. An early held Reload must be released and pressed again.
Post-boss statistics: Pull Trigger to Continue. Credits used are per player; continues are shared per chapter.
Aim/IR selection is used only during gameplay.

SAVES
Named case files and leaderboard data are stored below the RetroArch save directory:
CryptidNightfallPlus/cases. Preserve that folder when updating this test build.
SNES savestates cannot be loaded into this native core.
Development savestates may become incompatible when the core changes.

CURRENT STATUS
Automated controller, pickup, badge, saved-credit, ending-gate, completion-card,
enemy hitbox, fixed-width melt, normal sweep, desperation, transformation and
UFO entrance scenarios have passed on Linux. The full campaign uses all chapters,
but these accelerated scenario tests do not replace a human start-to-finish playthrough.
The Windows x64 DLL is cross-built; RetroBat/Windows runtime and physical Wiimotes
with VirtualHere have not been run here. Linux measurements include occasional long frames.
The illustrated guide, individual SFX attributions and detailed timings are included in Documentation.
Every ending automatically leads to the credits: RC Long; Codex/ GPT; SFX: freesound.org.
Retry Chapter restores the normal full allowance. Retry Checkpoint grants 2 solo / 4 co-op.
Chapter-menu visits preserve the exact saved balance, including zero.

v0.4: Time-based walking continues through movement recovery. Intro animations use
calm holds and boss target poses breathe. Ground enemies move faster and attack
sooner once fully visible. Later chapters have more encounters and stronger bosses.
Weapon and low-HP healing drops now come from enemy kills, never supply crates.
Quarter/third/half heals are shared by living agents; no healing in Chapters 1-2.
Boss Badge 3 remains visible and immediately shootable during targets AND sweeps.
The UFO beam uses a cheaper compositor. The secret entrance emerges over the road
crest and approaches at road scale, with sliding doors and the crash in front.
Title, core, marker and package share version 0.4; creator credit is RC Long.

Badge 3 uses a half-HP boss crate. Shoot the crate, then its three perimeter targets;
the last target collects. Chapter 7 uses Vesperoth.
Original weapon sounds, approved baseball guard slide and SNES-referenced story scenes
are restored. New cases randomize suggested names without an x/50 counter.
Healing drops are limited to low-HP situations in Chapters 3-7; they do not revive players.

New rule: each boss/form has one very difficult target challenge near 20% HP.
Its resulting desperation sweep takes one HP per player, with normal invulnerability respected.
Regular target tiers retain their ordinary damage and rewards.

See Documentation/PROGRESS.md and the Plus branch for the latest source checkpoint.
https://github.com/rcl0ng/Cryptid-Nightfall/tree/plus
'''
 (dest/'READ-ME-FIRST.txt').write_text(readme)
 for n in ['PLUS-GUIDE.pdf','VERIFICATION.md','PROGRESS.md','BASELINE-RULES.md','THIRD-PARTY.md','FluidR3-GM-LICENSE.txt','DejaVu-LICENSE.txt','stb-LICENSE.txt','libretro-LICENSE.txt','SOUND-CREDITS.txt','CASE-NAME-SUGGESTIONS.txt','CHAPTER7-ENEMY-SPRITE-GUIDE-v0.4.pdf','SCENE-MAP-v0.2.json','ENTRANCE-v0.4.json','CHANGELOG-v0.4.md']:
  shutil.copy2(ROOT/'docs'/n,dest/'Documentation'/n)
 for source,report_name in [('reports-v04.json','QA-RESULTS-v0.4.json'),('performance-v04.json','CPU-TIMINGS-v0.4.json'),('sweep-performance-v04.json','UFO-SWEEP-TIMINGS-v0.4.json')]:
  shutil.copy2(ROOT/'qa'/source,dest/'Documentation'/report_name)
 sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
 manifest=dict(version=version,status='work in progress; release checks pending' if args.wip else 'complete campaign test candidate; automated scenario checks passed; Windows/hardware playtest pending',source_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),source_has_changes=subprocess.run(['git','diff','--quiet','HEAD','--','src','tools','reference','assets','docs','Makefile','CryptidNightfallPlus.game','README.md'],cwd=ROOT).returncode!=0,core_sha256=sha(dll),resolution=[1920,1080],simulation_hz=60,audio_hz=48000,controller_device_id=5377,runtime_textures=len(meta['textures']),windows_runtime_tested=False)
 (dest/'BUILD.json').write_text(json.dumps(manifest,indent=2))
 out=ROOT/'dist'/(name+'.zip')
 with zipfile.ZipFile(out,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
  for p in sorted(dest.rglob('*')):
   if p.is_file():z.write(p,p.relative_to(dest))
 with zipfile.ZipFile(out) as z:
  bad=z.testzip()
  if bad:raise SystemExit('ZIP checksum failure: '+bad)
 print(json.dumps(dict(zip=str(out),bytes=out.stat().st_size,sha256=sha(out),manifest=manifest),indent=2))
 if out.stat().st_size>=100*1024*1024:raise SystemExit('Package exceeds GitHub file-listing size limit')
 (out.with_suffix('.zip.sha256')).write_text(sha(out)+'  '+out.name+'\n')

if __name__=='__main__':main()
