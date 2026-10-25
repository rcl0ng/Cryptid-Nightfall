from common097 import *
r={};start(trainer=True,two=False);quiet()
for i,k in enumerate([0,3,6]):
 foe(i,k,70+i*65,20);put('walkWanted097',0,i);put('walkSeen097',65535,i);put('entryAge',0,i);put('walkCycle',0,i);put('attackSent',0,i)
ready(3);seen=[[] for _ in range(3)]
for _ in range(360):
 run()
 for i in range(3):
  f=val('actorShown',i)
  if f!=65535 and (not seen[i] or seen[i][-1][0]!=f):seen[i].append((f,val('videoFrames')))
for i,poses in enumerate(seen):
 assert len(poses)>=8,(i,poses)
 for a,b in zip(poses[1:],poses[2:]):
  assert b[0]%8==(a[0]%8+1)%6,(i,poses)
  assert (b[1]-a[1])%65536>=12,(i,poses)
r['displayed_six_pose_cycles_no_skips']=True;snap('walking_flying')
quiet();put('camera',100);put('clockn',2000);put('section',0);put('badgeOpen',1);put('badgeReady',1);put('badgeStarted096',1);put('badgeAge096',0)
waitfor(lambda:all(objects()[j*4+1]<224 for j in [54,26,27]),limit=180,label='native badge parts');o=objects();assert all(M[j]<M[0] for j in [54,26,27]);snap('CBI_badge');r['foreground_large_badge']=True
assert val('crate',4)==2
put('crate',1,2);put('supplyReady',0,2);put('supplyStarted097',0,2);put('supplyAge097',0,2)
run(260);assert val('crate',2)==2;r['Agent_supply_expiry']=True
quiet();put('players',1);put('credits',2);gunpos[2]=(210,150);run(5);guntrig[2]=True;run(8);guntrig[2]=False;run(20)
assert val('players')==2 and val('credits')==5,(val('players'),val('credits'))
guntrig[2]=True;run(8);guntrig[2]=False;run(20);assert val('credits')==5;r['trigger_join_grants_three_once']=True
for diff,wanted in [(1,2),(2,3)]:
 quiet();put('difficulty',diff)
 for i in range(3):
  foe(i,5,70+i*55,30);put('foes',116,i*16+9);put('pathBase',116,i);put('foes',52,i*16+1);put('walkWanted097',0,i);put('walkSeen097',65535,i);put('entryAge',0,i);put('walkCycle',0,i);put('attackSent',0,i);put('attackAt',120,i)
 ready(3);peak=0
 for _ in range(300):
  run();peak=max(peak,sum(bool(val('bolts',i*10+3)) for i in range(6)))
 assert peak>=wanted,(diff,peak);r['simultaneous_ranged_'+str(diff)]=peak
report('field097',r)
