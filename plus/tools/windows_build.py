"""Cross-build a self-contained Windows x64 libretro DLL."""
from pathlib import Path
import shutil,subprocess,os
ROOT=Path(__file__).resolve().parents[1]
local=Path('/workspace/toolchains/mingw/usr')
cc=os.environ.get('MINGW_CC') or shutil.which('x86_64-w64-mingw32-gcc') or str(local/'bin/x86_64-w64-mingw32-gcc-posix')
cmd=[cc,'-std=c99','-shared','-O3','-fwrapv','-fno-strict-aliasing','-static-libgcc','-static','-s','-Wl,--no-insert-timestamp','-Wno-implicit-function-declaration','-Wno-incompatible-pointer-types','-Wno-pointer-to-int-cast','-Wno-int-conversion']
if cc.startswith(str(local)):
 versions=sorted((local/'lib/gcc/x86_64-w64-mingw32').glob('*-posix'));assert versions,'Local MinGW runtime missing'
 cmd += ['-B'+str(versions[-1])+'/', '-B'+str(local/'x86_64-w64-mingw32/bin')+'/', '-I'+str(local/'x86_64-w64-mingw32/include'),'-L'+str(local/'x86_64-w64-mingw32/lib')]
cmd += [str(ROOT/'build/game.c'),'-lm','-o',str(ROOT/'build/cryptid_nightfall_plus_libretro.dll')]
subprocess.run(cmd,cwd=ROOT,check=True)
print('Windows x64 DLL:',(ROOT/'build/cryptid_nightfall_plus_libretro.dll').stat().st_size,'bytes')
