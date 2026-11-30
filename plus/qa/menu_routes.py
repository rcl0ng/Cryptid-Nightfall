"""Controller-only navigation routes with no active save required."""
from harness import Host,ROOT
import json
out=ROOT/'qa/run-menu-routes';out.mkdir(exist_ok=True);rows=[]
def check(name,ok,detail=None):
 rows.append(dict(test=name,passed=bool(ok),detail=detail));print(rows[-1],flush=True)
 if not ok:raise AssertionError(name)
h=Host()
try:
 h.run(30);h.tap(key=3);h.run(25);check('Start opens main menu',h.get(0)==27)
 h.tap(key=5);h.tap(key=5);h.tap();h.run(25);check('Audio opens without loading a case',h.get(0)==9,h.get(0))
 h.tap(key=8);h.run(25);check('Audio Reload returns to main menu',h.get(0)==27)
 for _ in range(3):h.tap(key=5)
 h.tap();h.run(25);check('Main menu opens leaderboard',h.get(0)==25)
 h.tap(key=8);h.run(25);check('Leaderboard returns to main menu',h.get(0)==27)
 h.tap(key=8);h.run(25);check('Main menu Reload returns to title',h.get(0)==15)
 h.tap(key=2);h.run(25);h.tap(key=8);check('Title leaderboard still returns to title',h.get(0)==15)
 h.tap(key=3);h.run(25);h.tap(key=5);h.tap();h.run(25);check('Load Case opens case browser',h.get(0)==0)
 h.tap(key=8);h.run(25);check('Case browser Reload returns to main menu',h.get(0)==27)
finally:
 (out/'results.json').write_text(json.dumps(rows,indent=2));h.close()
