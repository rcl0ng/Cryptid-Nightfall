from common063 import *
r={'bosses':[]};start(trainer=True,two=False)
def phase_damage(stage,phase,lunge=False,form=False):
 for j in range(6):put('bolts',0,j*10+3)
 put('bossDropActive',0);put('bcycle',0 if lunge else 1);put('bphase',phase);put('btimer',0);put('exposure',12);put('weapon',0);put('ammo',12);put('cool',0)
 run(12);f=val('frameShown')%16;wide=form or f in [6,7];b=(root/'assets'/('formBounds.bin' if form else 'bossBounds.bin')).read_bytes()[(0 if form else stage*56)+f*4:(0 if form else stage*56)+f*4+4];x=signed('bx')-(48 if wide else 32)+(b[0]+b[2])//2;y=signed('by')-40+(b[1]+b[3])//2
 old=val('bossHP');click(x,y,delay=8);run(20);new=val('bossHP');assert new<old,('boss phase did not take damage',stage,phase,lunge,old,new,signed('bx'),signed('by'),val('frameShown'))
 return {'phase':phase,'lunge':lunge,'HP_before':old,'HP_after':new}
def casting(stage,form=False):
 for j in range(6):put('bolts',0,j*10+3)
 put('bossDropActive',0);put('bcycle',1);put('bphase',1);put('btimer',0);run(45)
 put('bphase',2);put('btimer',0);before=val('projectiles_spawned');seen=None;launch_frame=None;frames=0
 a=DisplayAudit(api);raw=(root/'assets'/('form5.pic' if form else f'bossB{stage}.pic')).read_bytes();want=decode(raw if form else raw[6144:12288],128,96)[:,:128 if form else 96]
 for _ in range(420):
  run();frames+=1;o=objects();cols=4 if form else 3
  if o[1]<224 and np.array_equal(a.body(o,list(range(cols*3)),cols),want):
   if seen is None:seen=val('videoFrames')
  if val('projectiles_spawned')>before and launch_frame is None:
   launch_frame=val('videoFrames');assert seen is not None and launch_frame>seen,('launched before visible cast',stage,form,seen,launch_frame)
   assert np.array_equal(a.body(o,list(range(cols*3)),cols),want),('wrong actual pose at launch',stage,form)
  if launch_frame is not None and o[32*4+1]<224:
   assert M[32]<M[0] and (o[32*4+3]>>4&3)>(o[3]>>4&3);break
 else:assert False,('no visible cast/projectile',stage,form,val('bphase'),val('btimer'),val('frameShown'),val('bossVisiblePose063'))
 snap(('final_' if form else '')+'casting_'+str(stage+1))
 return {'first_visible_cast_frame':seen,'first_launch_frame':launch_frame,'projectile_in_front':True}
for stage in range(7):
 if stage:goto(stage)
 put('players',1 if stage==0 else 2)
 if stage:put('hp',20,1);put('retired',0,1)
 boss_start();expected=(36+val('difficulty')*8)*4+stage*8;expected=expected if stage==0 else expected*8//5;assert val('bossMaxHP')==expected
 cast=casting(stage)
 damage=[phase_damage(stage,p) for p in [1,2,3,4]]
 if stage!=5:damage.append(phase_damage(stage,3,True))
 if stage==0:
  put('bphase',4);put('bcycle',2);put('bossDropActive',0);put('bossDropLast',99);run(25);assert val('bossHealthDrops063')==1 and val('bossDropActive') and val('bossDropType')==1
  put('bossDropActive',0);put('bcycle',6);put('bossDropLast',99);put('bphase',4);put('btimer',0);run(25);assert not val('bossDropActive') and val('bossHealthDrops063')==1;r['boss_health_limited_to_one']=True
 put('bossDropActive',1);put('bossDropType',0);put('bossDropAge',70);put('bossDropX',220);put('bphase',1);put('btimer',0)
 k=(stage+1)%3;k=3 if not k and stage>=3 else k;gun_check(60,40,k,6 if stage==5 else 2)
 r['bosses'].append({'chapter':stage+1,'players':1 if stage==0 else 2,'max_HP':expected,'damage_in_all_four_phases':damage,'casting':cast,'boss_weapon_matches_HUD':True});snap('boss_'+str(stage+1))
# Enter the last dialogue page directly; exercise real second-form HP initialization.
put('state',16);put('vesperForm',1);put('morphDone',1);put('transformPage',2);put('transformShown',0);put('textdirty',1);run(180)
for _ in range(5):
 if val('state')==3:break
 click(112,160);run(150)
assert val('state')==3 and val('bossMaxHP')==((52+val('difficulty')*12)*4+48)*8//5
r['final_form']={'max_HP':val('bossMaxHP'),'casting':casting(6,True),'damage_in_all_four_phases':[phase_damage(6,p,form=True) for p in [1,2,3,4]]}
report('boss063',r)
