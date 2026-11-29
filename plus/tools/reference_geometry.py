"""Decode the user's original background references for composition review."""
import sys,json
from pathlib import Path
from PIL import Image
sys.path.insert(0,'/workspace/work/Cryptid_Nightfall_v1.0.3/tools')
from native_codec import unpack,rgb
A=Path('/workspace/work/Cryptid_Nightfall_v1.0.3/assets');ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'reference/backgrounds';OUT.mkdir(exist_ok=True)
for k,name in enumerate(['forest','bridge','swamp','outpost','cbi','highway','lab']):
 for sec in range(2):
  n=(k if not sec else 12+k) if k<3 else 20+(k-3)*2+sec
  raw=(A/f'scene{n}.pic').read_bytes();mp=(A/f'scene{n}.map').read_bytes();pal=(A/f'scene{n}.pal').read_bytes();im=Image.new('RGB',(256,224))
  for y in range(28):
   for x in range(32):
    v=int.from_bytes(mp[(y*32+x)*2:(y*32+x+1)*2],'little');tile=unpack(raw[(v&1023)*32:(v&1023)*32+32],8,8)
    if v&0x4000:tile=tile[:,::-1]
    if v&0x8000:tile=tile[::-1]
    im.paste(rgb(tile,pal[((v>>10)&7)*32:]),(x*8,y*8))
  im.save(OUT/f'{name}-{sec+1}.png')
(ROOT/'docs/ground-reference.json').write_text(json.dumps({'coordinate_system':'original 256x224 canvas; ground contacts in original world space','horizon_logical':[[78,80],[66,78],[74,76],[70,76],[62,62],[96,96],[62,62]],'rule':'Match original reference composition, then scale all grounded sprites by distance below its horizon. Highway uses the original perspective tables.'},indent=2))
