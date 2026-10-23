from smoke_v08 import *
import smoke_v08 as api,hashlib,json,numpy as np
from oam096 import logical_oam,M
from audit_v085 import Audit
from display_audit086 import DisplayAudit
for n in ['oam','vram','cgram']:getattr(lib,'nightfall_qa_frame_'+n).restype=C.c_void_p
def objects():return logical_oam(C.string_at(lib.nightfall_qa_frame_oam(),544))
def vram():return C.string_at(lib.nightfall_qa_frame_vram(),65536)
def cgram():return C.string_at(lib.nightfall_qa_frame_cgram(),512)
def decode(raw,w,h):
 t=np.frombuffer(raw,np.uint8).reshape(-1,32);p=np.zeros((len(t),8,8),np.uint8)
 for k in range(4):p|=np.unpackbits(t[:,k//2*16+k%2:k//2*16+16:2],axis=1).reshape(-1,8,8)<<k
 return p.reshape(h//8,w//8,8,8).transpose(0,2,1,3).reshape(h,w)
def small(id):
 o=objects();at=o[id*4+3];n=o[id*4+2]+((at&1)<<8);vr=vram();out=np.zeros((16,16),np.uint8)
 for y in range(2):
  for x in range(2):out[y*8:y*8+8,x*8:x*8+8]=decode(vr[32768+(n+y*16+x)*32:32768+(n+y*16+x+1)*32],8,8)
 return out
pieces=[[134,135,136,137,138,139],[140,141,142,143,232,233],[234,235,236,237,238,239],[249,250,251,252,240,254]]
def hud_gun(k):
 out=np.zeros((16,24),np.uint8)
 for i,n in enumerate(pieces[k]):
  raw=(root/'assets/hudWeapons.pic').read_bytes()[(n-128)*32:(n-127)*32] if n<144 else (root/'assets/hudTail096.pic').read_bytes() if n==254 else (root/'assets/rewardTiles.pic').read_bytes()[(n-232)*32:(n-231)*32]
  out[i//3*8:i//3*8+8,i%3*8:i%3*8+8]=decode(raw,8,8)
 return out
def gun_check(left,right,k,pal):
 for _ in range(180):
  o=objects()
  if o[left*4+1]<224 and o[right*4+1]<224:
   a=np.hstack([small(left),small(right)[:,:8]])
   if np.array_equal(a,hud_gun(k)):
    assert (o[left*4+3]>>1&7)==pal and cgram()[256+pal*32:288+pal*32]==(root/'assets/ui.pal').read_bytes();return
  run()
 assert False,('HUD gun mismatch',left,right,k,list(objects()[left*4:left*4+4]))
def goto(stage,section=0):
 gunstart[1]=True;run(12);gunstart[1]=False;run(20);buttons[0]={2};run(12);buttons[0]=set();run(50);assert val('state')==1,('file menu',val('state'))
 put('save',stage,11);put('save',stage*2+section+1 if section else 0,23);click(50,162);dialogue();run(45);assert val('state')==3 and val('stage')==stage and val('section')==section

def quiet():
 put('wave',val('sectionQuota'));put('finalStarted',0);put('cameraNext',60000);put('nextSpawn',60000)
 for i in range(4):put('foes',0,i*16+5);put('lootActive096',0,i)
 for i in range(6):put('bolts',0,i*10+3)
 put('giantSlot',99);put('largePending',0);run(35)
def foe(i,k,cx,hp=3):
 for n,v in enumerate([cx-32,96,hp,0,k,1,0,0,cx+val('camera'),160,0,0,56,0,0,0]):put('foes',v,i*16+n)
 put('actorShown',65535,i);put('actorRendered062',0,i);put('visibleAge062',0,i);put('attackAt',60000,i);put('pathBase',160,i);put('pathMode',0,i);put('waterEntry',0,i)
def ready(n):
 for _ in range(200):
  if all(val('actorShown',i)!=65535 for i in range(n)):return
  run()
 assert False,'actor fixture did not load'
def boss_start():
 quiet();put('section',1);put('wave',val('sectionQuota'));put('camera',256);put('finalStarted',1);put('finalUntil',1);put('clockn',1000)
 for i in range(3):put('badgeOpen',2,i)
 for _ in range(1400):
  run()
  if val('state') in [3,4] and val('boss'):break
 assert val('boss'),('boss did not start',val('state'),val('wave'),val('camera'))
 for _ in range(12):
  if val('state')==3:break
  click(112,160);run(150)
 assert val('state')==3
 for p in range(2):put('inv',60000,p)
 put('bossDropActive',0);run(40)
def report(name,r):
 r['ROM_SHA256']=hashlib.sha256(data).hexdigest();assert not val('dmaLate') and not val('ppuRangeOver') and not val('ppuTimeOver') and not val('roadNmiLate'),('hardware',val('dmaLate'),val('roadNmiLate'))
 (root/'qa'/f'{name}.json').write_text(json.dumps(r,indent=2));print(json.dumps(r,indent=2));print('PASS '+name)
