from pathlib import Path
import sys,json,hashlib,numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
from native_codec import *
r={};b=(A/'actorBounds.bin').read_bytes()
for k in range(18):
 raw=(A/f'actor{k}.pic').read_bytes();mask=(A/f'mask{k}.bin').read_bytes()
 for f in range(16):
  q=unpack(raw[f*2048:(f+1)*2048],128,32);im=np.vstack([q[:,:64],q[:,64:]]);yy,xx=np.where(im)
  assert len(xx)>30 and b[(k*16+f)*4:(k*16+f+1)*4]==bytes([xx.min(),yy.min(),xx.max(),yy.max()])
  assert np.packbits(im!=0,axis=1).tobytes()==mask[f*512:(f+1)*512]
r['native_actor_frames_masks_bounds']=288
for name in ['highwayMoth','highwaySaucer']:
 raw=(A/(name+'.pic')).read_bytes();mask=(A/(name+'Mask.bin')).read_bytes()
 for f in range(8):
  q=unpack(raw[f*2048:(f+1)*2048],128,32);im=np.vstack([q[:,:64],q[:,64:]]);assert np.packbits(im!=0,axis=1).tobytes()==mask[f*512:(f+1)*512]
r['highway_native_masks']=16
raw=(A/'bossB5.pic').read_bytes();assert all(raw[(f-4)*6144:(f-3)*6144]==(A/'boss5.pic').read_bytes()[:6144] for f in [4,6,7]);r['UFO_hover_identity']=True
anchors=(A/'bossTargets097.bin').read_bytes();assert len(anchors)==672
for k in range(8):
 f=5 if k==5 else 4;raw=(A/'form4.pic').read_bytes() if k==7 else (A/f'bossB{k}.pic').read_bytes()[(f-4)*6144:(f-3)*6144];im=unpack(raw,128,96)
 for i in range(3):x,y=anchors[(k*14+f)*6+i*2:(k*14+f)*6+i*2+2];assert im[y,x]
r['opaque_warning_anchors']=24
pages=json.loads((A/'ending-dialogue-v097.json').read_text());flat=[x for g in pages for x in g];assert len(set(flat))==17 and all('badge' not in x.lower() for x in flat) and any('Ask for overtime pay.' in x for x in flat);assert all(max(map(len,t.splitlines()))<=28 and len(t.splitlines())<=3 for t in flat);r['unique_dialogue_pages']=17
r['ROM_SHA256']=hashlib.sha256((A.parent/'Cryptid_Nightfall_v0.9.7.sfc').read_bytes()).hexdigest();(A.parent/'qa/art097.json').write_text(json.dumps(r,indent=2));print(json.dumps(r,indent=2));print('PASS art097')
