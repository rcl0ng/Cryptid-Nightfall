from common063 import *
r={};start(trainer=True,two=True);goto(5);quiet()
# An enemy drop uses exactly the HUD rocket pixels and UI palette6 on the road.
put('lootActive096',1);put('lootType096',0);put('lootAge096',70);put('lootWX096',val('camera')+150);put('lootY096',130);gun_check(90,40,2,6);r['road_pickup_matches_HUD']=True;snap('road_pickup')
put('lootActive096',0);put('weapon',3);put('rounds',4);put('cool',0);put('camera',100);put('cameraNext',60000);put('signSeen096',1);put('signBorn096',val('roadFrames'))
click(128,150,delay=3)
for _ in range(100):
 o=objects()
 if any(o[j*4+1]<224 and (o[j*4+3]>>1&7)==7 for j in range(120,124)):break
 run()
assert any(o[j*4+1]<224 and (o[j*4+3]>>1&7)==7 for j in range(120,124));r['road_rocket_draws']=True;snap('road_rocket')
# Pause must show native text in the road area, and resume restores the road.
gunstart[1]=True;run(12);gunstart[1]=False;run(80);assert val('paused');snap('road_pause')
w,h,p,b=__import__('verify').frame;a=np.frombuffer(b,'<u2').reshape(h,p//2)[:,:w];white=(a>>11>24)&((a>>5&63)>49)&((a&31)>24)
assert white[96:120,32:224].sum()>80,int(white[96:120,32:224].sum());r['pause_text_visible_pixels']=int(white[96:120,32:224].sum());before=val('roadFrames');run(30);assert val('roadFrames')==before
gunstart[1]=True;run(12);gunstart[1]=False;run(60);assert not val('paused') and val('roadFrames')>before;r['pause_freezes_and_resumes_road']=True
# Actual saucer ring fixture: palette survives highway setup and is pale cyan.
quiet();put('bolts',100);put('bolts',120,1);put('bolts',0,2);put('bolts',1,3);put('bolts',0,4);put('bolts',0,5);put('bolts',100,6);put('bolts',120,7);put('bolts',180,8);put('bolts',160,9);put('boltRing',1);put('boltHP',1);put('boltDelay',0);run(12)
assert cgram()[480:512]==(root/'assets/effects090.pal').read_bytes();r['ring_effect_palette_restored']=True;snap('pale_ring')
boss_start();assert 78<=signed('by')<=89,(signed('by'),val('state'));r['UFO_higher_y']=signed('by');r['UFO_HP']=val('bossMaxHP');snap('higher_UFO')
report('road063',r)
