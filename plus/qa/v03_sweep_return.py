"""Sweep growth advances toward the foreground and returns without a floor snap."""
from harness import Host,ROOT
import json
(ROOT/'qa/run-v03').mkdir(exist_ok=True)
rows=[];h=Host();L=h.lib
try:
 for k in range(8):
  h.start(min(k,6),1,2 if k==7 else 1,1);L.cn_test_action(23,0)
  old=L.cn_test_body(4,2)+L.cn_test_body(4,4);L.cn_test_action(11,0);deltas=[]
  for t in range(105):
   h.run();y=L.cn_test_body(4,2)+L.cn_test_body(4,4)
   if t<7 or t>92:deltas.append(abs(y-old))
   if k in (3,5,6) and t in (0,4,94,98,100):h.capture_path=str(ROOT/f'qa/run-v03/sweep-return-{k}-{t}.png')
   old=y
  r=dict(test=f'Boss{k} sweep floor eases into and out of foreground',passed=max(deltas)<=6,detail=max(deltas));rows.append(r);print(r,flush=True);assert r['passed'],r
finally:
 (ROOT/'qa/run-v03/sweep-return-results.json').write_text(json.dumps(rows,indent=2));h.close()
