from common097 import *
r={}
# Real SRAM migration, with an older populated third file and an empty first file.
words=[0]*56;words[0]=0x4e46;words[1]=7;words[4]=1;words[7]=2;words[13]=4;words[16]=15;words[25]=10;words[38]=4321
c=0x71a3
for i in range(55):c^=(words[i]+i*31)&65535
words[55]=c;raw=b''.join(x.to_bytes(2,'little') for x in words)
sram[:]=bytes(len(sram));sram[:len(raw)]=raw;lib.retro_reset();run(260)
assert val('save',1)==8 and val('save',4)==1 and val('save',38)==4321 and val('save',25)==10
r['v7_to_v8_preserves_progress_scores']=True
start(trainer=True,two=False);put('hp',11);put('credits',2);put('weapon',2);put('rounds',45);put('ammo',7);put('scoreP',4321);put('chapterBase',3000);put('save',7,14)
boss_start();assert val('save',55)==1 and val('save',64)==11 and val('save',76)==45
def file_menu():
 gunstart[1]=True;run(12);gunstart[1]=False;run(20);buttons[0]={2};run(12);buttons[0]=set();run(35);assert val('state')==1
def resume():
 run(35);click(50,162,delay=2);waitfor(lambda:val('state')==4,label='boss checkpoint resume')
def snapshot():return [val(n) for n in ['players','credits','hp','weapon','rounds','ammo','scoreP','chapterBase']]
file_menu();resume();expected=[1,2,11,2,45,7,4321,3000];assert snapshot()==expected,snapshot();r['campaign_entry_resources']=snapshot();snap('boss_checkpoint')
# A native projectile takes a credit; a real reset must retain that debit.
put('state',3);put('bphase',1);put('btimer',0);put('bcycle',1);put('hp',1);put('inv',0);put('cheat',0);put('bossHealthDrops063',1)
for i,x in enumerate([100,100,53,1,0,0,100,100,100,100]):put('bolts',x,i)
put('boltDelay',0);put('boltRing',0);put('boltHP',1)
waitfor(lambda:val('credits')==1,label='native projectile credit loss');run(30)
assert int.from_bytes(bytes(sram)[122:124],'little')==1
lib.retro_reset();run(260);gunstart[1]=True;run(12);gunstart[1]=False;run(30);click(50,162);assert val('state')==1;resume();expected[1]=1;assert snapshot()==expected,snapshot();r['credit_loss_survives_reset']=True
# Replay uses RAM and must not replace the campaign checkpoint.
waitfor(lambda:val('state')==3,label='resume reveal finishes');file_menu();saved=bytes(ram[syms['save']:syms['save']+184])
put('replayRun',1);put('stage',2);put('resumeSection',1);put('resumeBattle',1);put('dialogKind',1);put('dialogPage',2);put('dialogShown',999);put('dialogReady',0);put('textdirty',1);put('state',2)
click(110,160);waitfor(lambda:val('state')==3,label='replay field');put('hp',13);put('credits',4);put('weapon',3);put('rounds',3);put('ammo',9);put('scoreP',7654);put('chapterBase',7000);boss_start()
assert bytes(ram[syms['save']:syms['save']+184])==saved
put('state',6);put('textdirty',1);put('sceneclock',0);run(40);click(50,162,delay=2);waitfor(lambda:val('state')==4,label='replay boss retry')
assert snapshot()==[1,4,13,3,3,9,7654,7000],snapshot()
assert bytes(ram[syms['save']:syms['save']+184])==saved;r['separate_replay_retry_preserves_campaign']=True
# Bounded final-defeat fixtures exercise actual finishChapter -> ending routing.
pages=json.loads((root/'assets/ending-dialogue-v097.json').read_text());hashes=[]
for kind in range(5):
 put('replayRun',0);put('stage',6);put('section',1);put('boss',1);put('state',13);put('vesperForm',1);put('frameShown',65535);put('framePending',0);put('bossChunk',0);put('deathClock',599);put('bossDefeatShown',1);put('defeatReady',0);put('cheat',int(kind==0));put('difficulty',0 if kind==1 else 2 if kind==4 else 1);put('save',32767 if kind>=3 else 0,17);put('save',63 if kind>=3 else 0,26)
 click(112,160,delay=2);waitfor(lambda:val('state')==14 and val('endingShown')>0,label='direct selected ending');assert val('endingKind')==kind
 hashes.append(hashlib.sha256(C.string_at(lib.retro_get_memory_data(3),0x7000)).hexdigest());snap('ending_'+str(kind))
 for page,text in enumerate(pages[kind]):
  assert val('endingPage')==page
  click(112,160,delay=2);waitfor(lambda:val('endingShown')==len(text),limit=60,label='early reveal')
  ready=val('endingReady')
  if page==0:
   guntrig[1]=True;run(95);assert val('endingPage')==page;guntrig[1]=False;run(5)
  else:run(65)
  assert (val('videoFrames')-ready)%65536<32768
  click(112,160,delay=2)
  if page+1<len(pages[kind]):waitfor(lambda:val('endingPage')==page+1,limit=60,label='fresh press advances')
  else:waitfor(lambda:val('state')==5,limit=60,label='ending finishes')
assert len(set(hashes))==5;r['distinct_native_splash_screens']=5;r['dialogue_pages_reveal_hold_and_advance']=17;r['direct_final_defeat_routing']=True
report('saves_endings097',r)
