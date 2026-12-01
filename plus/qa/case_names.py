"""Actual controller creation flow: suggestions, CAP, setup and saved metadata."""
from harness import Host,ROOT
import ctypes as C,json
out=ROOT/'qa/run-cases-v01a';out.mkdir(exist_ok=True);rows=[]
def check(name,ok,detail=None):
 rows.append(dict(test=name,passed=bool(ok),detail=detail));print(rows[-1],flush=True)
 if not ok:raise AssertionError(name)
h=Host();L=h.lib;L.cn_test_case_text.restype=C.c_char_p
try:
 h.run(30);h.tap(key=3);h.run(25);h.tap();h.run(20)
 names=[]
 for _ in range(50):
  names.append(L.cn_test_case_text().decode());h.tap(key=7)
 check('50 distinct suggested names',len(set(names))==50)
 check('Names respect 24-character limit',all(0<len(n)<=24 for n in names))
 check('Suggestion browsing wraps',L.cn_test_case_text().decode()==names[0])
 # Default acceptance needs only a confirm; no keyboard typing required.
 h.tap();h.run(25);check('Accept suggestion opens setup',h.get(0)==7 and L.cn_test_detail(11,0)==4)
 # Set Rookie, trainer, co-op, then save through the actual menu.
 h.tap(key=6);h.tap(key=5);h.tap();h.tap(key=5);h.tap();h.tap(key=5);h.tap()
 check('Setup creates a co-op case',h.get(0)==1 and h.get(62)==2)
 paths=list(__import__('pathlib').Path(h.tmp.name).rglob('*.cncase'));check('Case written to disk',len(paths)==1)
 data=paths[0].read_bytes()
 check('Saved setup keeps selected difficulty, trainer and players',int.from_bytes(data[56:60],'little')==2 and int.from_bytes(data[72:76],'little')==0 and int.from_bytes(data[76:80],'little')==1)
 check('Default name persisted',data[16:48].split(b'\0')[0].decode()==names[0])
 # Return to browser, create a second case, type lowercase via CAP.
 h.run(25)
 h.tap(key=8);h.run(25)
 check('File menu returns to main menu',h.get(0)==27)
 h.tap();h.run(20)
 check('Second case opens name screen',h.get(0)==26,h.get(0))
 h.tap(key=5)
 for _ in range(4):h.tap(key=5)
 for _ in range(5):h.tap(key=7)
 check('CAP occupies spare bottom-right slot',L.cn_test_detail(15,0)==29)
 h.tap();check('CAP toggles to lowercase',L.cn_test_case_setting(0)==0)
 # From CAP (bottom right) up 4 rows -> F; row-left five -> A.
 for _ in range(4):h.tap(key=4)
 for _ in range(5):h.tap(key=6)
 h.tap();h.tap(key=7);h.tap();h.tap(key=7);h.tap()
 check('Typing replaces suggested name and supports lowercase',L.cn_test_case_text()==b'abc',L.cn_test_case_text().decode())
 h.tap(key=8);check('Reload backspaces name',L.cn_test_case_text()==b'ab')
 h.tap(key=3);h.run(25);check('Start accepts custom name',h.get(0)==7)
 check('No missing menu audio/art',h.get(42)==0)
 defaults=[]
 for _ in range(20):
  L.cn_test_action(4,0);defaults.append(L.cn_test_case_setting(1))
 check('New cases randomize default suggestions',len(set(defaults))>8,defaults)
 check('New cases avoid immediately repeated suggestions',all(a!=b for a,b in zip(defaults,defaults[1:])))
 h.capture(out/'random-default-no-counter.png')
finally:
 (out/'results.json').write_text(json.dumps(rows,indent=2));h.close()
