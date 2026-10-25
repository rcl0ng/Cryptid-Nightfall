"""Assemble actual frame-start PPU sprites and require complete source poses."""
import ctypes as C,numpy as np
from oam096 import logical_oam
class DisplayAudit:
 def __init__(self,a):
  self.a=a;self.cache={};self.last={};self.checked={'ordinary':0,'growth':0,'boss':0};self.kinds=set();self.poses=set();self.bad=[]
  for n in ['oam','vram','cgram']:getattr(a.lib,'nightfall_qa_frame_'+n).restype=C.c_void_p
  self.op=a.lib.nightfall_qa_frame_oam();self.vp=a.lib.nightfall_qa_frame_vram();self.cp=a.lib.nightfall_qa_frame_cgram();self.pals=(a.root/'assets/actorPals.pal').read_bytes()
 def dec(self,b,w,h):
  t=np.frombuffer(b,np.uint8).reshape(-1,32);p=np.zeros((len(t),8,8),np.uint8)
  for k in range(4):p|=np.unpackbits(t[:,k//2*16+k%2:k//2*16+16:2],axis=1).reshape(-1,8,8)<<k
  return p.reshape(h//8,w//8,8,8).transpose(0,2,1,3).reshape(h,w)
 def body(self,o,ids,cols):
  parts=[]
  for i in ids:
   x,y,t,at=o[i*4:i*4+4];tile=t+((at&1)<<8);p=np.zeros((32,32),np.uint8)
   for yy in range(4):
    for xx in range(4):
     n=(tile&256)|((tile+yy*16)&240)|((tile+xx)&15);p[yy*8:yy*8+8,xx*8:xx*8+8]=self.dec(C.string_at(self.vp+((32768+n*32)&65535),32),8,8)
   if at&64:p=p[:,::-1]
   if at&128:p=p[::-1]
   parts.append(p)
  return np.vstack([np.hstack(parts[r:r+cols]) for r in range(0,len(parts),cols)])
 def checkbody(self,typ,k,o,ids,cols):
  signature=o[ids[0]*4:ids[-1]*4+4]+C.string_at(self.vp,65536)
  if self.last.get((typ,ids[0]))==signature:return
  self.last[typ,ids[0]]=signature
  highway=self.a.val('stage')==5 and typ=='ordinary' and k in [1,14];key=typ,k,highway
  if key not in self.cache:
   P=self.a.root/'assets'
   if typ=='ordinary':
    b=(P/('highwayMoth.pic' if k==1 else 'highwaySaucer.pic')).read_bytes() if highway else (P/f'actor{k}.pic').read_bytes();poses=[]
    for f in range(16):
     ff=(4 if f>=8 else 0)+f%4 if highway else f;st=self.dec(b[ff*2048:(ff+1)*2048],128,32);poses.append(np.vstack([st[:,:64],st[:,64:]]))
   elif typ=='growth':
    b=(P/f'grow{k}.pic').read_bytes()+(P/f'growB{k}.pic').read_bytes();wide=(P/'growWide.bin').read_bytes()[k];poses=[self.dec(b[f*4096:(f+1)*4096],128,64)[:,:96] if wide else self.dec(b[f*4096:(f+1)*4096],64,128)[:96] for f in range(12)]
   else:
    b=(b''.join((P/f'form{f}.pic').read_bytes() for f in range(14)) if k==7 else b''.join((P/f'{n}{k}.pic').read_bytes() for n in ['boss','bossB','bossDead','bossDeadB']));poses=[self.dec(b[f*6144:(f+1)*6144],128,96)[:,:128 if k==7 or f in [6,7] else 96] for f in range(14)]
   self.cache[key]=poses
  got=self.body(o,ids,cols);flip=o[ids[0]*4+3]&64;want=[p[:,::-1] if flip else p for p in self.cache[key]];self.checked[typ]+=1
  matches=[f for f,p in enumerate(want) if got.shape==p.shape and np.array_equal(got,p)]
  if not matches:
   self.bad.append((typ,k,self.a.val('stage'),self.a.val('largePending'),self.a.val('framePending')))
   import json
   r=dict(type=typ,kind=k,banks=[o[i*4+3]&1 for i in ids],tiles=[o[i*4+2] for i in ids],meta={n:self.a.val(n) for n in ['bossBuffer','frameShown','frameWanted','bossChunk','framePending','state','videoFrames']})
   (self.a.root/'qa'/('bad-detail-'+__import__('os').environ.get('RUN_NAME','native')+'.json')).write_text(json.dumps(r,indent=2));self.a.snap('assembled_failure')
  else:self.kinds.add((typ,k));self.poses.add((typ,k,matches[0]))
 def check(self):
  a=self.a;o=logical_oam(C.string_at(self.op,544));cg=C.string_at(self.cp,512)
  for slot in range(3):
   i=slot*4
   if o[i*4+1]>=224 or (o[i*4+3]>>1&7)!=4+slot:continue
   p=cg[256+(4+slot)*32:288+(4+slot)*32];ks=[k for k in range(18) if p==self.pals[k*32:k*32+32]]
   if a.val('stage')==5 and p==(a.root/'assets/highwaySaucer.pal').read_bytes():ks=[14]
   if ks:self.checkbody('ordinary',ks[0],o,list(range(i,i+4)),2)
  if o[193]<224:
   ks=[k for k in range(18) if cg[256:288]==self.pals[k*32:k*32+32]]
   if ks:self.checkbody('growth',ks[0],o,list(range(48,54)),3 if (a.root/'assets/growWide.bin').read_bytes()[ks[0]] else 2)
  if not (a.val('stage')==5 and a.val('state')==13 and a.val('deathClock')>=240) and o[1]<224 and (o[3]>>1&7) in [0,1] and a.val('boss') and a.val('state')!=16:self.checkbody('boss',7 if a.val('stage')==6 and a.val('vesperForm') else a.val('stage'),o,list(range(12 if o[37]<224 and (o[39]>>1&7) in [0,1] else 9)),4 if o[37]<224 and (o[39]>>1&7) in [0,1] else 3)
 def report(self):return dict(ROM_SHA256=__import__('hashlib').sha256(self.a.data).hexdigest(),checked=self.checked,bad_count=len(self.bad),bad_samples=self.bad[:20],kinds=sorted(self.kinds),poses=len(self.poses))
