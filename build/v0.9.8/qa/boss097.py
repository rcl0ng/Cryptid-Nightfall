from common097 import *
r={};start(trainer=True,two=False);boss_start();trial();assert val('targetCount097')==2 and val('targetLimit097')==180
old=val('bossHP');hitmark(0);assert val('targetHP097')==1 and val('bossHP')<old
hitmark(0);hitmark(1);hitmark(1);assert val('targetState097')==0;r['two_hit_markers_damage_and_cancel']=True;snap('cancelled')
trial();put('cheat',0);put('hp',20);put('inv',0);waitfor(lambda:val('targetState097')==0,label='solo heavy attack');assert val('hp')==15,(val('hp'),val('targetClock097'));r['solo_penalty']=5
put('players',2);put('hp',20);put('hp',20,1);put('retired',0,1);put('inv',0);put('inv',0,1);trial();assert val('targetLimit097')==135
waitfor(lambda:val('targetState097')==0,label='co-op heavy attack');assert [val('hp',i) for i in range(2)]==[15,15];r['coop_penalty_both']=5;r['coop_target_time']=135
put('bossDropActive',0);put('bossHealthDrops063',0);put('bphase',1);put('btimer',0);put('hp',20);put('hp',20,1);run(10);assert not val('bossDropActive')
put('hp',5);run(15);assert val('bossDropActive') and val('bossDropType')==1 and val('bossHealthDrops063')==1;r['last_chance_healing_only_when_critical']=True
put('bossDropActive',0);put('hp',20);put('inv',60000);put('inv',60000,1);put('bossFlash',600);put('bphase',1);put('btimer',0);put('bcycle',1);run(5)
palette=[]
for _ in range(90):run();palette.append(objects()[3]>>1&7)
assert set(palette)=={0,1} and 27<=palette.count(1)<=33,palette;r['normal_vs_highlight_frames']=[palette.count(0),palette.count(1)]
goto(3,1);boss_start();trial();assert val('targetCount097')==3
pos=[(signed('targetX097',i),signed('targetY097',i)) for i in range(3)]
a,b=min(((i,j) for i in range(3) for j in range(i)),key=lambda z:sum((pos[z[0]][q]-pos[z[1]][q])**2 for q in range(2)))
assert sum((pos[a][q]-pos[b][q])**2 for q in range(2))<=4096
put('weapon',3);put('rounds',3);put('cool',0);click((pos[a][0]+pos[b][0])//2,(pos[a][1]+pos[b][1])//2,delay=3)
assert val('targetHP097',a)==0 and val('targetHP097',b)==0;r['rocket_hits_multiple_two_HP_targets']=True;snap('crab_targets')
goto(5,1);boss_start();put('cheat',0);put('hp',20);put('hp',20,1);put('inv',0);put('inv',0,1);trial();assert val('targetCount097')==3 and val('targetLimit097')==129
waitfor(lambda:val('targetState097')==3,label='UFO beam');xs=[];saved=False
while val('targetState097')==3:
 run();xs.append(signed('beamX097'))
 if not saved and 100<=signed('beamX097')<=150:snap('beam');saved=True
assert all(a<=b for a,b in zip(xs,xs[1:])),xs
assert [val('hp',i) for i in range(2)]==[15,15]
r['UFO_lunge_beam_sweeps_both_agents']=True
# Kill the actual UFO, then verify entrance-triggered stopping before the old timer.
put('cheat',1);put('inv',60000);put('inv',60000,1);put('targetState097',0);put('bphase',4);put('btimer',0);put('bossHP',1);put('weapon',0);put('ammo',12);put('cool',0);run(8)
f=val('frameShown')%16;im=decode((root/'assets'/('boss5.pic' if f<4 else 'bossB5.pic')).read_bytes()[(f%4)*6144:(f%4+1)*6144],128,96);yy,xx=np.where(im);n=((xx-48)**2+(yy-40)**2).argmin();click(signed('bx')-32+int(xx[n]),signed('by')-40+int(yy[n]),delay=3)
assert val('state')==13
waitfor(lambda:val('roadStopped') and val('entranceShown096')==6,limit=1500,label='full entrance stops road')
assert val('deathClock')<600;r['entrance_stop_clock']=val('deathClock');road=val('roadY');run(30);assert val('roadY')==road;snap('entrance')
report('boss097',r)
