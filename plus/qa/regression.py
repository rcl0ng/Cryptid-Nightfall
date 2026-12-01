"""Input-driven regressions and rendered scenario captures for the native core."""
from harness import Host,ROOT
from pathlib import Path
import ctypes as C,json,time
OUT=ROOT/'qa/run-native';OUT.mkdir(exist_ok=True)
results=[]
def check(name,condition,detail=''):
 row=dict(test=name,passed=bool(condition),detail=detail);results.append(row);print(row,flush=True)
 if not condition:raise AssertionError(name+': '+str(detail))
h=Host();L=h.lib;L.cn_test_item.restype=C.c_int;L.cn_test_extra.restype=C.c_uint;L.cn_test_choice.restype=C.c_uint
act=L.cn_test_action;item=L.cn_test_item
try:
 h.run(60);h.capture(OUT/'title.png');h.tap(key=2);check('Select title leaderboard',h.get(0)==25);h.run(20);h.tap(key=8);check('Reload leaves leaderboard',h.get(0)==15)
 h.tap(key=3);h.run(25);check('Title Start opens main menu',h.get(0)==27);h.tap(key=5);h.tap();h.run(25);check('Load Case opens browser',h.get(0)==0)
 # Create six named cases through the controller UI, exceeding the old cap.
 for n in range(6):
  h.tap(key=5);h.tap(key=4);h.tap(key=0);h.run(15);check(f'New case {n+1} name screen',h.get(0)==26)
  h.tap(key=5) # leave suggested-name strip for the A-Z keyboard
  for _ in range(n):h.tap(key=7)
  h.tap(key=0);h.tap(key=3);h.run(25);check('Name confirmation opens setup',h.get(0)==7)
  h.tap(key=5);h.tap(key=5);h.tap(key=5);h.tap(key=3);h.run(25);check('Create saves named file',h.get(0)==1 and h.get(56)==n+1,str((h.get(0),h.get(56))))
  h.tap(key=8);h.run(25);check('File menu returns to main menu',h.get(0)==27);h.tap(key=5);h.tap();h.run(25);check('Load Case returns to browser',h.get(0)==0)
 h.capture(OUT/'case-browser.png');files=list(Path(h.tmp.name).rglob('*.cncase'));check('Six separate persistent case files',len(files)==6,[p.name for p in files])
 # Reload saved case. A controller-selected file must not be overridden by idle IR.
 h.tap(key=5);h.tap(key=0);h.run(25);check('D-pad selection opens existing named case',h.get(0)==1)
 h.start(coop=1);act(23,0);h.aim(0,36,130);h.aim(1,219,170);h.run(1);check('Independent absolute hybrid aim',h.get(25)==36 and h.get(27)==219,str((h.get(25),h.get(27))))
 for p in (0,1):
  L.cn_test_weapon(p,2,5);before=h.get(29+p);h.tap(p);h.run(30);check(f'P{p+1} MG five shots per tap',h.get(29+p)-before==5 and h.get(8+p)==0,str((h.get(29+p)-before,h.get(8+p))))
  h.tap(p);check(f'P{p+1} pistol fires after MG exhaustion',h.get(29+p)-before==6)
  h.tap(p,8);h.run(40);check(f'P{p+1} reload shortcut refills',h.get(6+p)==12)
 h.start();h.tap(1,3);check('P2 Start joins without pausing',h.get(62)==2 and not h.get(39))
 for ch in range(7):
  h.start(ch,coop=1);act(14,0);before=(h.get(4),h.get(5));L.cn_test_bonus(1,0);after=(h.get(4),h.get(5));check(f'Chapter {ch+1} shared health rule',after==before if ch<2 else after[0]>before[0] and after[1]>before[1],str((before,after)))
  L.cn_test_weapon(0,0,0);L.cn_test_weapon(1,0,0);
  if ch==5:L.cn_test_camera(32)
  act(13,0);check(f'Chapter {ch+1} pending weapon reserves slot',L.cn_test_choice(0)!=0)
  act(15,0);check(f'Chapter {ch+1} final arena no supply crates',all(item(1,i,3)==2 for i in range(8)))
 # Both badge target counts, visible timers and actual trigger hits.
 for badge in (1,2):
  h.start(0,1,1 if badge==2 else 0);act(23,0);L.cn_test_camera(0);act(12,0)
  if badge==2:
   L.cn_test_badge_half();h.aim(0,35,157);h.tap()
  else:L.cn_test_badge(badge)
  h.run(3);check(f'Badge {badge+1} opens target challenge',h.get(33)==badge and h.get(66)!=65535)
  h.capture(OUT/f'badge-{badge+1}.png');start=h.get(63);h.run(20);check('Badge countdown advances',h.get(63)>start)
  for t in range(badge+1):
   h.aim(0,item(3,t,0),item(3,t,1));h.run(4);h.tap();h.run(4)
  check(f'Last target collects badge {badge+1}',item(0,badge,5) and h.get(33)==99,str((item(0,badge,5),h.get(33),h.get(65))))
 # Snapshots restore both play and active animation state; reject damaged data.
 h.start(4,coop=1);h.run(150);b=h.snapshot();v=h.get(20);h.run(10);h.restore(b);check('State restores gameplay clock',h.get(20)==v);bad=C.create_string_buffer(bytes(b));bad[40]=b'X';check('Corrupt state rejected',not L.retro_unserialize(bad,len(bad)))
 check('No missing artwork/audio',h.get(42)==0,h.get(42))
finally:
 (OUT/'regression.json').write_text(json.dumps(results,indent=2));h.close()
