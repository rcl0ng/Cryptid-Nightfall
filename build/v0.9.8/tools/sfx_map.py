"""Resolve converter-deduplicated sample IDs for each module's 16 effects."""
from pathlib import Path
P=Path(__file__).resolve().parents[1];b=(P/'assets/soundbank.bnk').read_bytes();rows=[]
backup=P/'assets/soundbank-unpatched096.bnk'
# Re-entrant generation: the audible music never references reserved FX sample slots.
o=int.from_bytes(b[4:6],'little')-0x8000+b[6]*0x8000
if len(set(b[o+6+i*2:o+8+i*2] for i in range(16)))==1 and backup.exists():b=backup.read_bytes()
else:backup.write_bytes(b)
for n in range(11):
 o=4+n*3;p=int.from_bytes(b[o:o+2],'little')-0x8000+b[o+2]*0x8000
 assert int.from_bytes(b[p+2:p+4],'little')>=17
 rows.append([int.from_bytes(b[p+4+i*2:p+6+i*2],'little') for i in range(1,17)])
(P/'src/sfx_map.inc').write_text('/* Generated from soundbank.bnk; module-local SFX -> global sample. */\nstatic const u16 sfxMap[176]={\n'+',\n'.join(','.join(map(str,r)) for r in rows)+'\n};\n')
with (P/'src/sfx_map.inc').open('a') as f:f.write('static const u16 laserSample='+str(rows[3][4])+';\n')
print('Mapped eleven modules / sixteen sound slots')

# FX are loaded separately by spcLoadEffect. During module loading fill reserved
# unused music-directory entries with the tiny bass loop, avoiding a second
# 28KiB copy of effects in 64KiB SPC RAM. Preserve the global source table.
patched=bytearray(b)
for n in range(11):
 o=4+n*3;p=int.from_bytes(b[o:o+2],'little')-0x8000+b[o+2]*0x8000
 for i in range(1,17):patched[p+4+i*2:p+6+i*2]=b[p+4:p+6]
(P/'assets/soundbank.bnk').write_bytes(patched)
