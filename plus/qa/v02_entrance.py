"""Actual UFO defeat -> complete card -> hidden entrance conversation."""
from harness import Host,ROOT
import json
out=ROOT/'qa/run-v02-entrance';out.mkdir(exist_ok=True);rows=[]
def check(name,ok,detail=None):
 rows.append(dict(test=name,passed=bool(ok),detail=detail));print(rows[-1],flush=True);assert ok,(name,detail)
h=Host();L=h.lib
try:
 h.start(5,1,1,1);L.cn_test_action(23,0);L.cn_test_action(30,0);h.run(620)
 check('Real UFO crash reaches boss complete gate',h.get(0)==23,[h.get(0),h.get(52)])
 h.run(60);h.tap();h.run(3)
 check('Post-UFO trigger selects SNES hidden entrance scene 33',L.cn_test_scene_v02(3)==33,L.cn_test_scene_v02(3))
 check('Hidden entrance dialogue retains Stage 2 chapter label',h.get(1)==5 and h.get(2)==1)
 h.tap();h.capture(out/'hidden-entrance-dialogue.png')
 check('Hidden entrance dialogue has no missing artwork',h.get(42)==0,h.get(42))
finally:
 (out/'results.json').write_text(json.dumps(rows,indent=2));h.close()
