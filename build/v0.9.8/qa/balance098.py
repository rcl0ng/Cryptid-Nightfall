"""Measured native target windows plus reproducible pacing estimates, not win rates."""
from common098 import *
import random,csv
r={};start(trainer=True,two=False);boss_start();rows=[];rng=random.Random(981025)
def model(hits,deadline,rate,accuracy,trials=3000):
 wins=0
 for _ in range(trials):
  t=.5;done=0;ammo=12
  while done<hits and t<=deadline:
   if not ammo:t+=.65;ammo=12
   t+=max(.08,rng.gauss(1/rate,.035));ammo-=1
   if rng.random()<accuracy:
    done+=1
    if done%5==0 and done<hits:t+=.15
  wins+=done==hits and t<=deadline
 return round(wins/trials,3)
def native_profile(period,miss_every=5):
 trial();put('weapon',0);put('ammo',12);put('cool',0);run(30);shots=0;startframe=val('videoFrames')
 while val('targetState097')==1:
  if not val('ammo'):
   gunoff[1]=True;run(10);guntrig[1]=True;run(6);guntrig[1]=False;run(4);gunoff[1]=False;run(20);continue
  alive=[i for i in range(val('targetCount097')) if val('targetHP097',i)]
  if not alive:break
  i=alive[0];shots+=1;gunpos[1]=(16,60) if miss_every and shots%miss_every==0 else (signed('targetX097',i),signed('targetY097',i));run(3);guntrig[1]=True;run(4);guntrig[1]=False;run(period-7)
 return {'complete':all(val('targetHP097',i)==0 for i in range(val('targetCount097'))),'attempts':shots,'frames_after_reaction':(val('videoFrames')-startframe)%65536}
native=[]
for stage in range(7):
 if stage:normalise_play();goto(stage,1);boss_start()
 stable_boss();trial();n=val('targetCount097');window=val('targetLimit097');hits=n*5
 cap=1+(stage>=2)+(stage>=4);delay=100-stage*7
 row={'chapter':stage+1,'targets':n,'HP_each':5,'Agent_solo_seconds':round(window/60,2),'Agent_coop_seconds':round((window*3//4)/60,2),'Agent_attacker_cap':cap,'Agent_spawn_gap_frames':delay,'deliberate_pistol_model':model(hits,window/60,2.6,.8),'practiced_pistol_model':model(hits,window/60,3.4,.85),'experienced_pistol_model':model(hits,window/60,4.2,.9)}
 rows.append(row)
 if stage in [0,1,3,6]:
  stable_boss();result=native_profile(22 if stage<2 else 18);assert result['complete'],(stage,result);native.append({'chapter':stage+1,'shot_interval_frames':22 if stage<2 else 18,**result})
put('vesperForm',1);put('frameShown',65535);put('bossVisiblePose063',65535);put('poseKey098',0);put('poseLength098',0);stable_boss();trial();window=val('targetLimit097');rows.append({'chapter':'Vesperoth','targets':3,'HP_each':5,'Agent_solo_seconds':window/60,'Agent_coop_seconds':window*3//4/60,'Agent_attacker_cap':0,'Agent_spawn_gap_frames':0,'deliberate_pistol_model':model(15,window/60,2.6,.8),'practiced_pistol_model':model(15,window/60,3.4,.85),'experienced_pistol_model':model(15,window/60,4.2,.9)})
stable_boss();result=native_profile(18);assert result['complete'],result;native.append({'chapter':'Vesperoth','shot_interval_frames':18,**result})
with (root/'qa/balance098.csv').open('w') as f:w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
r['native_pistol_misses_reload_trials']=native;r['pacing_table']=rows;r['model_limit']='Model estimates concern target timing only; not campaign clear probabilities or human fun.'
report('balance098',r)
