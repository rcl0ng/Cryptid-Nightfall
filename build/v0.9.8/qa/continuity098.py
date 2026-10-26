from common098 import *
r={};start(trainer=True,two=False);put('hp',5);put('credits',2);put('weapon',2);put('rounds',45);put('ammo',7);put('scoreP',4321);put('chapterBase',3000);boss_start()
gunstart[1]=True;run(12);gunstart[1]=False;run(20);buttons[0]={2};run(12);buttons[0]=set();run(45);assert val('state')==1
click(50,162,delay=2);waitfor(lambda:val('state')==4,label='boss retry');assert val('hp')==20 and val('rounds')==45 and val('credits')==2 and val('scoreP')==4321;r['checkpoint_retry_full_HP_preserves_resources']=True
# Replay completion provides an actual Next Chapter action without changing save.
waitfor(lambda:val('state')==3,label='reveal');stable_boss();saved=bytes(ram[syms['save']:syms['save']+192]);put('replayRun',1);put('stage',1);put('state',5);put('textdirty',1);put('sceneclock',0);run(50)
mp=C.string_at(lib.retro_get_memory_data(3),65536);word=lambda x,y:int.from_bytes(mp[0xe000+(y*32+x)*2:0xe002+(y*32+x)*2],'little')&1023
snap('replay_results');click(50,162,delay=2);waitfor(lambda:val('stage')==2 and val('state') in [2,3],label='next chapter in replay');assert val('replayRun')==1 and bytes(ram[syms['save']:syms['save']+192])==saved;r['replay_next_chapter_preserves_campaign']=True
dialogue();normalise_play();goto(6,1);boss_start();stable_boss();put('bossHP',1);put('weapon',0);put('ammo',12);put('cool',0);x,y=ink_center();click(x,y,delay=2)
waitfor(lambda:val('state')==17,label='Vesper collapse');fall=set()
while not val('collapseReady098'):
 run();f=val('bossVisiblePose063')
 if f!=65535:fall.add(f%32)
assert set(range(8,14)).issubset(fall),fall
anchor=(signed('bx'),signed('by'));old=DisplayAudit(api).body(objects(),list(range(12)),4);run(80);assert anchor==(signed('bx'),signed('by'));snap('collapsed_Vesper')
click(112,160,delay=2);waitfor(lambda:val('state')==16 and val('bossVisiblePose063')==256,label='morph start from collapsed pose')
now=DisplayAudit(api).body(objects(),list(range(12)),4);assert np.array_equal(old,now) and anchor==(signed('bx'),signed('by'));r['collapse_to_morph_exact_native_position_pixels']=True
run(150);click(112,160);run(70);click(112,160,delay=2);waitfor(lambda:val('transformPage')==1,label='start transformation');poses=set()
for _ in range(2200):
 run();f=val('bossVisiblePose063')
 if f//32==8:poses.add(f%32)
 if val('morphDone'):break
assert val('morphDone') and poses==set(range(16)),poses
r['all_sixteen_native_morph_frames']=True;snap('Vesperoth_transformed')
run(150);click(112,160);run(70);click(112,160);run(150);click(112,160);waitfor(lambda:val('state')==3,label='second fight');stable_boss()
# Final form transitions use the same publication-gated framework.
put('bphase',2);put('bcycle',1);put('btimer',0);seen=set()
for _ in range(700):
 run();seen.add(val('bossVisiblePose063')%32)
 if {18,19,5}.issubset(seen) and val('bphase')==4:break
assert {18,19,5}.issubset(seen),seen;r['Vesperoth_cast_transitions']=True
stable_boss();put('bossHP',1);put('weapon',0);put('ammo',12);put('cool',0);x,y=ink_center();click(x,y,delay=2);waitfor(lambda:val('state')==13,label='Vesperoth death');waitfor(lambda:val('bossDefeatShown'),limit=2000,label='Vesperoth smolder')
at=(signed('bx'),signed('by'));f=val('frameShown');run(700);assert (signed('bx'),signed('by'))==at and val('frameShown')==f and f%32==13
r['Vesperoth_no_drift_or_wrap_700frames']=True;snap('Vesperoth_smolder')
report('continuity098',r)
