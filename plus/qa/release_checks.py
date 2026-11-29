"""Release scenarios: real input transitions, persistence and rendered-body hits.
Fixtures shorten encounters; this is not a human campaign playthrough.
"""
from harness import Host,ROOT
from pathlib import Path
import ctypes as C,json
out=ROOT/'qa/run-release';out.mkdir(exist_ok=True);rows=[]
def check(name,ok,detail=None):
 rows.append(dict(test=name,passed=bool(ok),detail=detail));print(rows[-1],flush=True)
 if not ok:raise AssertionError(name)
h=Host();L=h.lib;act=L.cn_test_action
try:
 # Credits include zero, named-case reload, restart and explicit loss retry.
 h.start(2,coop=1);act(4,0);act(5,99);h.start(2,coop=1)
 for balance in (0,1,4):
  act(3,balance);L.cn_test_flush();act(8,0);L.cn_test_resume(0)
  check('Named case resume preserves credits '+str(balance),h.get(12)==balance,h.get(12))
 L.cn_test_resume(1);check('Explicit restart restores full credits',h.get(12)==L.cn_test_credit_allowance(),h.get(12))
 for coop in (0,1):
  h.start(2,coop=coop);act(3,0);L.cn_test_resume(2)
  check('Post-loss retry allowance '+str(coop),h.get(12)==(4 if coop else 2),h.get(12))
 # Case loading must not restore an old global leaderboard.
 act(10,123456);board=h.get(67);act(8,0);check('Case reload preserves global leaderboard',h.get(67)==board and board>0)
 # Five original gates select distinct paintings; partial badges remain partial.
 scenes=[]
 for mode,bits,expected in [(0,0,0),(1,0,1),(2,(1<<21)-2,2),(2,(1<<21)-1,3),(4,(1<<21)-1,4)]:
  h.start(6);act(16,bits);act(17,mode);h.capture(out/f'ending-{expected}.png')
  check('Ending gate '+str(expected),h.get(48)==expected,h.get(48));scenes.append(L.cn_test_ending_scene())
 check('Five distinct ending splash scenes',len(set(scenes))==5,scenes)
 # Complete cards and fresh trigger gates for all 14 stage transitions.
 for ch in range(7):
  for sec in (0,1):
   h.start(ch,sec,coop=1);act(23,0);L.cn_test_complete(1 if not sec else 3);h.run(50)
   check(f'Chapter {ch+1}-{sec+1} waits on complete card',h.get(0)==23)
   h.capture(out/f'complete-{ch+1}-{sec+1}.png');h.tap()
   check('Fresh trigger advances complete card',h.get(0)!=23,h.get(0))
 # Every enemy kind uses actual drawn alpha and depth scaling.
 for k in range(18):
  h.start(5 if k==16 else 4);act(23,0);L.cn_test_single_enemy(k)
  x,y,w,ht=[L.cn_test_body(0,f) for f in (1,2,3,4)]
  hits=[(xx,yy) for yy in range(max(32,y*28//135),min(197,(y+ht)*28//135),3) for xx in range(max(1,x*2//15),min(254,(x+w)*2//15),3) if L.cn_test_hit(0,xx,yy)]
  check('Enemy alpha hitbox '+str(k),bool(hits));check('Outside body misses '+str(k),not L.cn_test_hit(0,0,0))
  xx,yy=hits[len(hits)//2];before=L.cn_test_enemy(0,4);L.cn_test_area(0,xx,yy)
  check('Rocket hits drawn enemy '+str(k),L.cn_test_enemy(0,4)<before or L.cn_test_enemy(0,0)!=1)
  if k<16:
   L.cn_test_single_enemy(k);L.cn_test_enemy_ground(110);far=L.cn_test_body(0,4);L.cn_test_enemy_ground(190);near=L.cn_test_body(0,4)
   check('Near enemy is larger '+str(k),near>far,[far,near])
  if k in (0,8,11,16):h.capture(out/f'enemy-{k}.png')
 # A road update must occur exactly once per simulation call.
 h.start(5);start=L.cn_test_extra(7);h.run(60);check('Road clock advances once per update',L.cn_test_extra(7)-start==60,L.cn_test_extra(7)-start)
 # Fixed-width vertical melt: all regular boss forms other than Vesper/UFO.
 for k in [0,1,2,3,4,7]:
  h.start(min(k,6),1,2 if k==7 else 1,1);h.run(10);act(30,0);h.run(5)
  w=L.cn_test_body(4,3);height=L.cn_test_body(4,4);h.run(100)
  check('Fixed-width melt '+str(k),L.cn_test_body(4,3)==w and L.cn_test_body(4,4)<height,[w,L.cn_test_body(4,3),height,L.cn_test_body(4,4)])
  h.capture(out/f'melt-{k}.png')
 check('No missing release-scenario assets',h.get(42)==0,h.get(42))
finally:
 (out/'results.json').write_text(json.dumps(rows,indent=2));h.close()
