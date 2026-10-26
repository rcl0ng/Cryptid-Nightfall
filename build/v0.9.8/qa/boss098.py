from common098 import *
r={};start(trainer=True,two=False);boss_start();stable_boss();trial()
assert val('targetCount097')==2 and [val('targetHP097',i) for i in range(2)]==[5,5]
assert val('targetLimit097')==390
o=objects();assert all(o[(54+i)*4+1]<224 and M[54+i]<M[0] for i in range(2))
hp0=val('bossHP');put('weapon',0);put('ammo',12);put('cool',0);click(signed('bx')+16,signed('by')+8,delay=2);assert val('bossHP')==hp0
for i in range(2):
 for _ in range(5):hitmark(i)
assert val('targetState097')==0 and val('bossHP')==hp0;r['five_HP_foreground_targets_and_body_shield']=True;snap('targets_cleared')
run(30);put('cool',0);put('ammo',12);x,y=ink_center();click(x,y,delay=3);assert val('bossHP')<hp0;r['normal_body_damage_resumes']=True
# New five-HP targets still permit one rocket to cancel adjacent markers.
stable_boss();trial();hp0=val('bossHP');put('weapon',3);put('rounds',2);put('cool',0)
x=(signed('targetX097')+signed('targetX097',1))//2;y=(signed('targetY097')+signed('targetY097',1))//2
click(x,y,delay=3);assert val('targetState097')==0 and val('targetHP097')==val('targetHP097',1)==0 and val('bossHP')==hp0
r['rocket_splash_clears_multiple_five_HP_targets_without_body_damage']=True;put('weapon',0)
# All seven bosses must visibly traverse authored cast/lunge/recovery frames.
flows=[]
for stage in range(7):
 if stage:normalise_play();goto(stage,1);boss_start()
 stable_boss();put('bcycle',1);put('bphase',2);put('btimer',0);seen=set()
 for _ in range(650):
  run();f=val('bossVisiblePose063')
  if f!=65535:seen.add(f%32)
  if 5 in seen and val('bphase')==4:break
 assert {18,19,5}.issubset(seen),(stage,seen)
 if stage!=5:
  clear_bolts();put('bcycle',0);put('bphase',2);put('btimer',0);more=set()
  for _ in range(900):
   run();f=val('bossVisiblePose063')
   if f!=65535:more.add(f%32)
   if {4,6,20,21,7}.issubset(more) and val('bphase')==4 and not val('poseLength098'):break
  assert {16,17,4,6,20,21,7}.issubset(more),(stage,more)
  seen|=more
 flows.append({'chapter':stage+1,'visible_frames':sorted(seen)});snap('boss_'+str(stage+1))
r['all_boss_cast_and_lunge_transitions']=flows
# UFO target failure uses the detailed centered beam and the established penalty.
stable_boss();put('players',2);put('hp',20);put('hp',20,1);put('retired',0,1)
normalise_play();goto(5,1);boss_start();stable_boss();put('hp',20);put('hp',20,1);put('cheat',0);put('inv',0);put('inv',0,1);trial()
assert val('targetLimit097')==360
waitfor(lambda:val('targetState097')==3,label='beam begins');xs=[]
while val('targetState097')==3:
 run();xs.append(signed('beamX097'))
 if 110<signed('beamX097')<145:snap('UFO_beam')
assert all(a<=b for a,b in zip(xs,xs[1:]));assert [val('hp',i) for i in range(2)]==[15,15]
r['centered_UFO_beam_sweep_25percent_both']=True
# Each ordinary boss reaches a fixed final remnant that continues to smoke.
smolders=[]
for stage in range(6):
 normalise_play();goto(stage,1);boss_start();stable_boss();put('bossHP',1);put('weapon',0);put('ammo',12);put('cool',0);x,y=ink_center();click(x,y,delay=3)
 waitfor(lambda:val('state')==13,label='boss death starts');waitfor(lambda:val('bossDefeatShown'),limit=2200,label='boss defeat prompt')
 x0,y0=signed('bx'),signed('by');f0=val('frameShown');o0=objects();smoke=[]
 for _ in range(150):
  run();assert signed('bx')==x0 and signed('by')==y0
  if stage!=5:assert val('frameShown')==f0 and val('frameShown')%32==13
  smoke.append(bytes(objects()[32*4:38*4]))
 assert len(set(smoke))>2,(stage,'frozen smoke');smolders.append(stage+1);snap('smolder_'+str(stage+1))
r['fixed_smolder_until_trigger_all_six_bosses']=smolders
report('boss098',r)
