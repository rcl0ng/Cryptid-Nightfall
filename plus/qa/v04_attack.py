"""Natural offscreen arrivals reach an attack sooner as chapter/mode rises."""
from harness import Host, ROOT
import json

h=Host();L=h.lib;rows=[];timings=[]
def check(name,ok,detail):
 row=dict(test=name,passed=bool(ok),detail=detail);rows.append(row);print(row,flush=True);assert ok,row
try:
 for diff in range(3):
  waits=[]
  for ch in [0,3,6]:
   h.start(ch,diff=diff);L.cn_test_action(12,0);L.cn_test_action(25,60000)
   L.cn_test_v04_clear_props();L.cn_test_camera(0);L.cn_test_spawn(0)
   first=None;attack=None
   for t in range(900):
    h.run();x,y,w,ht=[L.cn_test_body(0,f) for f in (1,2,3,4)]
    if L.cn_test_body(0,0) and x>=25 and x+w<=1895 and y>=150 and y+ht<950 and first is None:first=t
    if L.cn_test_v02_info(5,0):attack=t;break
   row=dict(chapter=ch+1,mode=diff,fully_visible=first,attack=attack,wait_after_visible=attack-first if attack is not None and first is not None else None)
   timings.append(row)
   check(f'Natural arrival attacks after full visibility mode{diff} chapter{ch+1}',first is not None and attack is not None and attack>=first,row)
   wait=row['wait_after_visible'];waits.append(wait)
   check(f'Natural arrival has bounded first-attack wait mode{diff} chapter{ch+1}',wait is not None and wait<=(100 if diff==0 else 70 if diff==1 else 58),row)
  check(f'First-attack wait decreases by chapter mode{diff}',all(a>b for a,b in zip(waits,waits[1:])),waits)
finally:
 (ROOT/'qa/run-v04/attack-results.json').write_text(json.dumps(rows,indent=2))
 (ROOT/'qa/run-v04/attack-timings.json').write_text(json.dumps(timings,indent=2));h.close()
