"""Joining co-op uses the same chapter quota factors as starting co-op."""
from harness import Host,ROOT
import json
rows=[];h=Host()
try:
 for diff in range(3):
  for ch in (0,3,6):
   h.start(ch,coop=0,diff=diff);h.tap(1,3)
   base=(30*[120,175,225][diff]+99)//100;expected=(base*[85,90,100,115,135,150,165][ch]+99)//100
   ok=h.get(62)==2 and h.get(23)==expected
   row=dict(test=f'Joining uses chapter pressure mode{diff} chapter{ch+1}',passed=bool(ok),detail=[h.get(23),expected]);rows.append(row);print(row,flush=True);assert ok,row
finally:
 (ROOT/'qa/run-v03/join-results.json').write_text(json.dumps(rows,indent=2));h.close()
