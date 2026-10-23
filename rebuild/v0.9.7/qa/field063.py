from common063 import *
r={};start(trainer=True,two=False);run(50);r['first_section_health_box_available']=val('crate',6)==0
pickups=[]
for stage,section,k in [(0,0,0),(0,1,1),(1,1,2),(3,0,3)]:
 if (val('stage'),val('section'))!=(stage,section):goto(stage,section)
 if section:assert val('crate',6)==2;r['second_section_health_box_removed']=True
 quiet();put('lootActive096',1);put('lootType096',0);put('lootAge096',70);put('lootWX096',val('camera')+144);put('lootY096',120)
 gun_check(90,40,k,2);snap('pickup_'+str(k));o=objects();x=o[90*4]+12;y=o[90*4+1]+8;put('cool',0);before=val('weapons_taken');click(x,y);run(20);assert val('weapons_taken')==before+1
 pickups.append({'stage':stage+1,'section':section+1,'HUD_art':k,'visible_center_collects':True})
r['weapon_drops']=pickups
# No traveling laser balls remain after a real laser shot.
quiet();put('weapon',1);put('rounds',40);put('cool',0);click(210,170,delay=4);run(8);o=objects();assert all(o[i*4+1]>=224 for i in range(40,46));r['laser_has_no_traveling_balls']=True
# Compact splash: targets near the impact die; a target outside32px from its ink survives.
quiet();foe(0,0,75);foe(1,5,112);foe(2,8,212);ready(3);put('weapon',3);put('rounds',3);put('cool',0);victims=val('rocketVictims062');click(94,132,delay=3)
assert val('rocketVictims062')>=victims+2 and val('foes',34)==3
for _ in range(100):
 o=objects()
 if any(o[j*4+1]<224 for j in range(120,124)):break
 run()
assert any(o[j*4+1]<224 for j in range(120,124));r['rocket_splash']={'radius':32,'near_kills':val('rocketVictims062')-victims,'distant_HP':val('foes',34)};snap('compact_rocket')
# Real pistol organic kills and a rocket mechanical kill publish compact effects.
effects=[]
for kind,mechanical,pal in [(0,False,1),(5,False,7),(10,True,7)]:
 quiet();foe(0,kind,110,1);ready(1);run(8);put('weapon',3 if mechanical else 0);put('rounds',3);put('ammo',12);put('cool',0)
 a=DisplayAudit(api);body=a.body(objects(),list(range(4)),2);ys,xs=np.nonzero(body);idx=np.argmin((xs-32)**2+(ys-15)**2);x=signed('foes')+int(xs[idx]);y=signed('foes',1)+int(ys[idx]);click(x,y,delay=2)
 found=False;ids=[72,73,74] if mechanical else [72,73]
 for _ in range(100):
  o=objects()
  if all(o[j*4+1]<224 for j in ids):
   cx=signed('deathCenterX');cy=signed('deathCenterY')
   for j in ids:
    x=o[j*4];ex=o[512+j//4]>>(j%4*2);x=x-256 if ex&1 else x;assert abs(x+8-cx)<=11 and abs(o[j*4+1]+8-cy)<=24
    assert o[j*4+3]>>1&7==pal
    tile=o[j*4+2]+((o[j*4+3]&1)<<8);assert tile in ([456] if mechanical else [458,484]);assert not mechanical or not o[j*4+3]&128
   found=True;break
  run()
 assert found,('death effect',kind,val('foes',2),val('foes',5),val('shots'))
 effects.append({'kind':kind,'mechanical':mechanical,'native_sprites':len(ids),'palette':pal});snap('mechanical_fire' if mechanical else 'green_organic' if kind==5 else 'red_organic')
r['compact_death_effects']=effects
# Real water-entry fixture publishes the detailed wave tile with blue/white palette.
quiet();foe(0,2,130);put('waterEntry',1);put('entryAge',0);run(8)
for _ in range(100):
 o=objects()
 if o[16*4+1]<224 and (o[16*4+2]+((o[16*4+3]&1)<<8))==454 and (o[16*4+3]>>1&7)==7:break
 run()
assert (o[16*4+2]+((o[16*4+3]&1)<<8))==454;r['foam_wave_native']=True;snap('water_wave')
report('field063',r)
