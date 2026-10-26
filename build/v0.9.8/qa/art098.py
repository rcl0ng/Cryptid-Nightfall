from pathlib import Path
import sys,json,hashlib,numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
from native_codec import *
r={};b=(A/'actorBounds.bin').read_bytes()
for k in range(18):
 raw=(A/f'actor{k}.pic').read_bytes();mask=(A/f'mask{k}.bin').read_bytes()
 for f in range(16):
  q=unpack(raw[f*2048:(f+1)*2048],128,32);im=np.vstack([q[:,:64],q[:,64:]]);yy,xx=np.where(im);assert len(xx)>20;assert b[(k*16+f)*4:(k*16+f+1)*4]==bytes([xx.min(),yy.min(),xx.max(),yy.max()]);assert np.packbits(im!=0,axis=1).tobytes()==mask[f*512:(f+1)*512]
 for bank in [0,8]:assert len({raw[(bank+f)*2048:(bank+f+1)*2048] for f in range(6)})==6
r['distinct_native_actor_cycles']=36;r['matching_actor_masks_bounds']=288
for k in range(8):
 fs=[]
 if k==7:fs=[(A/f'form{f}.pic').read_bytes() for f in range(14)]
 else:
  for prefix in ['boss','bossB','bossDead','bossDeadB']:
   raw=(A/f'{prefix}{k}.pic').read_bytes();fs.extend(raw[i:i+6144] for i in range(0,len(raw),6144))
 fs=fs[:14]+(fs[14:16] if len(fs)>14 else [fs[0],fs[0]])
 raw=(A/f'bossBridge{k}.pic').read_bytes();fs.extend(raw[i:i+6144] for i in range(0,len(raw),6144));fs.extend([fs[0]]*10)
 bounds=(A/f'poseBounds098_{k}.bin').read_bytes();assert len(fs)==32 and len(bounds)==128
 for f,raw in enumerate(fs):
  im=unpack(raw,128,96);yy,xx=np.where(im);assert len(xx)>20 and bounds[f*4:f*4+4]==bytes([xx.min(),yy.min(),xx.max(),yy.max()])
r['boss_frames_and_bridges_checked']=256
assert (A/'morph0.pic').read_bytes()==(A/'bossDeadB6.pic').read_bytes()[6144:12288]
assert (A/'morph15.pic').read_bytes()==(A/'form0.pic').read_bytes()
assert (A/'bossPals.pal').read_bytes()[192:224]==(A/'form.pal').read_bytes()
r['exact_collapsed_Vesper_and_Vesperoth_morph_endpoints']=True
for k in [1,3,14,16]:
 raw=(A/f'entry098_{k}.pic').read_bytes();mask=(A/f'entry098_{k}.bin').read_bytes();sizes=[]
 for f in range(8):
  q=unpack(raw[f*2048:(f+1)*2048],128,32);im=np.vstack([q[:,:64],q[:,64:]]);yy,xx=np.where(im);sizes.append(max(xx.max()-xx.min(),yy.max()-yy.min()));assert np.packbits(im!=0,axis=1).tobytes()==mask[f*512:(f+1)*512]
 assert all(a<=b for a,b in zip(sizes,sizes[1:])),sizes
r['authored_horizon_entry_frames']=32
r['ROM_SHA256']=hashlib.sha256((A.parent/'Cryptid_Nightfall_v0.9.8.sfc').read_bytes()).hexdigest();(A.parent/'qa/art098.json').write_text(json.dumps(r,indent=2));print(json.dumps(r,indent=2));print('PASS art098')
