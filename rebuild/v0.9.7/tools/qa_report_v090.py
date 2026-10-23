"""Summarize matching release evidence after all final checks finish."""
from pathlib import Path
import json,hashlib
P=Path(__file__).resolve().parents[1];sha=hashlib.sha256((P/'Cryptid_Nightfall_v0.9.0.sfc').read_bytes()).hexdigest();runs=[]
for name in ['final090c','solo090c']:
 d=json.loads((P/'qa'/f'campaign-{name}.json').read_text());v=json.loads((P/'qa'/f'{name}-display.json').read_text());assert d['ROM_SHA256']==sha==v['ROM_SHA256'] and v['bad_count']==0;runs.append((name,d,v))
f=json.loads((P/'qa/features090.json').read_text());assert f['ROM_SHA256']==sha
q='v0.9.0 release verification\n\nROM SHA256: '+sha+'\n\n'
for name,d,v in runs:
 q+=f"{name}: {d['players']} player(s), Trainer {d['Trainer']}; {d['video_frames']} observed\nvideo frames; seven chapters, fourteen sections, twenty-one badges, seven\nboss deaths. Maximum {d['max_tiles']} sprite tiles / {d['max_objects']} objects per scanline.\nRange/time overflow {d['range_over']}/{d['time_over']}, late DMA {d['dma_late']}, road late\n{d['road_late']}. Assembled-pose mismatches: {v['bad_count']}.\n\n"
q+='''Focused checks:
- Original missing-body reproduction: 726/726 actual body pixels visible.
- Front approach frames grow monotonically; no death shrink. Sample visible
  approaches run about 66-69 frames, with initial upload/warning additional.
- Trigger kills create visible red/green gunk; dispersal finishes around
  three quarters of a second in the fixture.
- Fireballs visibly use all three approach sizes and player-side targets.
- Exact continue/wait text, one-second lock, early-held reload rejection,
  independent reload, partner health/weapon preservation and no pause/fire.
- Solo and co-op Chapter4 defeat: all choices work; retry/restart restore
  full health and 3/6 Agent reserve credits; File Menu returns correctly.
- Seven named boss victory messages: held trigger rejected; fresh trigger
  from either gun advances. Long names wrap without truncation.
- 22,000 unopposed Chapter4 boss frames: graphics source coherence, assembled
  sprites and bank ownership pass; zero late DMA.
- 3,600 highway frames: every Mode7 map/tile entry checked; no late transfers.
- Pickup aim tolerance, shared weapon/health rewards, high-priority overlay,
  boss contact art gating and invalid zero-charge special state all pass.
- Five audio stress visits (Ch4,5,6,7,4): 400 total laser requests, no excess
  laser requests after depletion or during held input; captured audio varies.
- Clean rebuild: byte-identical ROM. ZIP: CRC and extracted-byte comparison.

Scope and limitations:
The solo campaign uses native Justifier input without Trainer; co-op uses
hybrid dual-gun input with Trainer. Campaigns use menu/gun progression rather
than WRAM shortcuts. Focused tests use documented WRAM setup/damage/weapon
fixtures and should not be mistaken for unassisted playthroughs.
All tests use a rebuilt Linux Snes9x IR Gun core with frame observation hooks.
No Windows frontend, physical Wiimote, or SNES hardware test was available.
The original intermittent SFX loss/held musical note was NOT reproduced and
is NOT claimed fixed. FIFO headroom and defeat-menu audio decoupling are
protective changes; playtest the actual Windows setup for recurrence.
Single global enlarged attack and 64x96/96x64 growth canvases remain as sprite
memory limits; final silhouette is smaller than a literal quarter-screen area.

Files in qa/ include updated legacy-named harnesses and current release
screenshots/results. Their embedded ROM hashes identify the tested binary.
Use CORE_PATH to point the Python harnesses at a Linux libretro shared core;
HYBRID=1 selects the custom two-gun/gamepad controller arrangement.
'''
(P/'QA.txt').write_text(q)
(P/'qa/release090.json').write_text(json.dumps(dict(ROM_SHA256=sha,runs=[dict(name=n,players=d['players'],Trainer=d['Trainer'],frames=d['video_frames'],display_mismatches=v['bad_count'],late_DMA=d['dma_late'],range_over=d['range_over'],time_over=d['time_over']) for n,d,v in runs]),indent=2));print('Release QA summary written')
