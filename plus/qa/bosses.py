"""Render every boss, full target timeout/sweep/return, and both finale scenes."""
from harness import Host,ROOT
from pathlib import Path
import json
OUT=ROOT/'qa/run-bosses';OUT.mkdir(exist_ok=True)
h=Host();L=h.lib;act=L.cn_test_action;rows=[]
def check(name,v,detail=None):
 rows.append(dict(test=name,passed=bool(v),detail=detail));print(rows[-1],flush=True)
 if not v:raise AssertionError((name,detail))
try:
 for k in range(8):
  h.start(min(k,6),1,2 if k==7 else 1,1);h.run(12);h.capture(OUT/f'boss-{k:02d}-idle.png');before=[h.get(4),h.get(5)];act(32,0);L.cn_test_target(1)
  for _ in range(450):
   h.run()
   if h.get(17)==1:break
  check(f'Boss {k} target windup reaches live targets',h.get(17)==1,[h.get(17),h.get(37),h.get(35)])
  h.capture(OUT/f'boss-{k:02d}-targets.png');limit=h.get(36)
  for _ in range(limit+20):
   h.run()
   if h.get(19):break
  check(f'Boss {k} missed targets start sweep',bool(h.get(19)))
  h.run(48);h.capture(OUT/f'boss-{k:02d}-sweep.png');snap=h.snapshot();stamp=h.get(60);h.run(4);h.restore(snap);check(f'Boss {k} mid-sweep state restores',h.get(60)==stamp)
  h.run(56);h.capture(OUT/f'boss-{k:02d}-returned.png');check(f'Boss {k} sweep restores ordinary boss',not h.get(19) and h.get(37)!=65535,[h.get(19),h.get(37)])
  check(f'Boss {k} sweep hits both players once',h.get(4)<before[0] and h.get(5)<before[1] and h.get(4)==h.get(5),[before,[h.get(4),h.get(5)]])
 for k in range(8):
  h.start(min(k,6),1,2 if k==7 else 1,1);act(32,0);act(36,0);before=[h.get(4),h.get(5)];h.run(180)
  check(f'Boss {k} desperation triggers at 20 percent',L.cn_test_extra(20)==1)
  check(f'Boss {k} desperation takes exactly one HP each',[h.get(4),h.get(5)]==[before[0]-1,before[1]-1])
  check(f'Boss {k} desperation returns to normal',not h.get(19) and not L.cn_test_extra(19))
 h.start(6,1,1,1);act(30,0);h.run(150);h.capture(OUT/'vesper-prone.png');check('Vesper lies down before transformation',h.get(50))
 h.tap();h.run(120);h.tap();h.run(65);h.tap();h.run(3);check('Transformation waits for dialogue trigger',h.get(47)==1,[h.get(0),h.get(47)])
 for t in range(145):
  h.run()
  if t in [0,24,48,72,96,120]:h.capture(OUT/f'morph-{t:03d}.png')
 check('All transformation keys complete',h.get(46)==1,[h.get(46),L.cn_test_extra(13)])
 check('Dedicated Vesperoth music starts after morph',h.get(59)==11,h.get(59))
 h.start(5,1,1,1);act(30,0)
 for t in range(620):
  h.run()
  if t in [30,150,300,440,570,610]:h.capture(OUT/f'entrance-{t:03d}.png')
 check('UFO crash reaches entrance and complete card',h.get(0)==23,[h.get(0),h.get(52)])
 check('No missing boss, animation or audio assets',h.get(42)==0,h.get(42))
finally:
 (OUT/'results.json').write_text(json.dumps(rows,indent=2));h.close()
