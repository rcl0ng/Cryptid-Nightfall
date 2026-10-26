from common098 import *
import verify as engine
r={};start(trainer=True,two=False);quiet()
for i,k in enumerate([0,3,8]):
 foe(i,k,70+i*60,50)
 for n in ['entryActive098','walkLoops098','actorDraw098','attackSent','walkCycle','travelRemainder098']:put(n,0,i)
 put('actorVisible098',65535,i);put('walkWanted097',0,i);put('walkSeen097',65535,i);put('attackAt',75,i)
seen=[[] for i in range(3)];raws=[[(root/'assets'/f'actor{k}.pic').read_bytes()[((0 if k==3 else 8)+f)*2048:((0 if k==3 else 8)+f+1)*2048] for f in range(6)] for k in [0,3,8]];display=DisplayAudit(api)
for _ in range(420):
 run();o=objects()
 for i in range(3):
  if val('foes',i*16+5)!=1 or val('giantSlot')==i:continue
  a=display.body(o,list(range(i*4,i*4+4)),2)
  for f in range(6):
   q=decode(raws[i][f],128,32);im=np.vstack([q[:,:64],q[:,64:]])
   if np.array_equal(a,im):
    if not seen[i] or seen[i][-1][0]!=f:seen[i].append((f,val('videoFrames')))
  if val('attackSent',i):assert val('walkLoops098',i)>0
for i,poses in enumerate(seen):
 unique={p[0] for p in poses};assert unique==set(range(6)),(i,poses)
 for a,b in zip(poses[1:],poses[2:]):
  if b[0]==(a[0]+1)%6:assert (b[1]-a[1])%65536>=9,(i,poses)
r['actual_native_complete_walking_and_flight_cycles']=True;r['first_attack_waits_for_full_visible_cycle']=True;snap('movement')
quiet();put('save',0,91)
weapons=[]
for wanted in [1,2,3]:
 put('lootActive096',1);put('lootType096',0);put('lootAge096',70);put('lootWX096',val('camera')+144);put('lootY096',120);run(30)
 put('cool',0);click(144,132,delay=20);assert val('weapon')==wanted,(wanted,val('weapon'));weapons.append(val('weapon'))
assert val('save',91)==3;r['saved_campaign_pickup_order']=weapons;snap('rocket_launcher_label')
# A visible supply expires at the shorter216frame Agent deadline.
quiet();put('crate',1,2);put('supplyReady',0,2);put('supplyAge097',0,2);put('supplyStarted097',1,2);run(230);assert val('crate',2)==2;r['Agent_window']=216
goto(5,1);quiet();put('wave',0);put('nextSpawn',0);put('clockn',0);put('camera',0);run(5)
waitfor(lambda:val('entryActive098') or val('entryActive098',1),label='authentic highway entry')
styles=set();frames=set();outside=False
for _ in range(350):
 for i in range(2):
  if val('entryActive098',i):
   styles.add(val('entryStyle098',i));frames.add((val('entryStyle098',i),val('entryFrame098',i)));x=signed('foes',i*16+8)-val('camera');outside|=x<0 or x>256
 run()
assert 0 in styles and 2 in styles and outside,(styles,frames)
assert all((2,f) in frames for f in range(8));r['offscreen_and_all_eight_horizon_growth_frames']=True;snap('highway_entry')
quiet();put('hp',20);put('inv',0);put('cheat',0);put('bossHealthDrops063',1)
for i,v in enumerate([128,120,53,1,0,0,128,120,128,120]):put('bolts',v,i)
put('boltDelay',0);put('boltRing',0);put('boltHP',1);waitfor(lambda:val('hp')<20,label='real highway hit')
visible=0
for _ in range(90):
 run();w,h,p,b=engine.frame;pix=np.frombuffer(b,np.uint16).reshape(h,p//2)[:,:w];a=pix[56:80,104:152];red=((a>>11)>23)&(((a>>5)&63)<30)&((a&31)<20)
 if red.sum()>80:visible+=1
assert visible>=35,visible;r['highway_damaged_graphic_visible_frames']=visible;snap('highway_damage')
report('field098',r)
