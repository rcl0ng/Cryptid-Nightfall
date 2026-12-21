"""Joining a live solo stage must match the quota of starting it in co-op."""
from harness import Host,ROOT
import json
h=Host();rows=[]
try:
 for difficulty in range(3):
  for chapter in range(7):
   h.start(chapter,coop=1,diff=difficulty);expected=h.get(23)
   h.start(chapter,coop=0,diff=difficulty);h.tap(1,3)
   ok=h.get(62)==2 and h.get(23)==expected and h.get(5)>0 and not h.get(39)
   row=dict(test=f'Live co-op join quota mode{difficulty} chapter{chapter+1}',passed=bool(ok),detail=[h.get(23),expected]);rows.append(row);print(row,flush=True);assert ok,row
finally:
 (ROOT/'qa/run-v04/join-results.json').write_text(json.dumps(rows,indent=2));h.close()
