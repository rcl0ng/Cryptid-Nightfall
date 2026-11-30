"""Feedback visuals, one-second fresh-edge reload gating, expiry and co-op."""
import json
from harness import Host, ROOT

out = ROOT / 'qa/run-feedback-v01b'
out.mkdir(exist_ok=True)
rows = []
def check(name, value):
 rows.append(dict(test=name, passed=bool(value)))
 print(rows[-1], flush=True)
 assert value, name

h = Host()
L = h.lib
def start(coop=1):
 h.buttons=[0,0]
 h.start(4,coop=coop)
 L.cn_test_action(12,0)
 L.cn_test_action(25,60000)
 L.cn_test_action(23,0)

try:
 for coop,p in [(0,0),(1,0),(1,1)]:
  tag=f'{"coop" if coop else "solo"}-p{p+1}'
  start(coop)
  L.cn_test_lost_credit(p)
  h.run()
  check(tag+' starts a 60-update delay at credit loss',L.cn_test_feedback(p,1)==59)
  check(tag+' writes no legacy credit text',L.cn_test_legacy_credit_text()==0)
  h.run(57)
  h.tap(p,8)
  check(tag+' rejects early Reload',L.cn_test_feedback(p,0)==1 and h.get(4+p)==0)
  h.tap(p,8)
  check(tag+' accepts a fresh Reload after delay',L.cn_test_feedback(p,0)==0 and h.get(4+p)>0)
  check(tag+' clears the loss overlay on recovery',L.cn_test_feedback(p,2)==0)
  start(coop)
  L.cn_test_lost_credit(p)
  h.run()
  h.buttons[p]=1<<8
  h.run(65)
  check(tag+' held Reload cannot bypass delay',L.cn_test_feedback(p,0)==1)
  h.buttons[p]=0
  h.run()
  h.tap(p,8)
  check(tag+' release and new Reload recover',L.cn_test_feedback(p,0)==0)
  start(coop)
  L.cn_test_lost_credit(p)
  h.run()
  h.run(58)
  h.tap(p,8)
  check(tag+' unlocks at exactly one second',L.cn_test_feedback(p,0)==0)
 # A boss sweep must neither extend the deadline nor accept an old held key.
 h.start(4,1,1,1)
 L.cn_test_action(11,0)
 L.cn_test_lost_credit(1)
 h.buttons[1]=1<<8
 h.run(160)
 check('Boss sweep does not extend the one-second deadline',L.cn_test_feedback(1,1)<0)
 check('Reload held through a boss sweep still requires a fresh press',L.cn_test_feedback(1,0))
 h.buttons[1]=0
 h.run()
 h.tap(1,8)
 check('Fresh Reload after boss sweep recovers',not L.cn_test_feedback(1,0))
 # Simultaneous notices must remain independent, including the input lockout.
 start()
 for p in (0,1):L.cn_test_lost_credit(p)
 h.capture(out/'both-credit-loss.png')
 h.run(60)
 h.tap(0,8)
 check('P1 recovery leaves P2 waiting',not L.cn_test_feedback(0,0) and L.cn_test_feedback(1,0))
 h.tap(1,8)
 check('P2 recovers independently',not L.cn_test_feedback(1,0))
 # Reference images are actual native rendering; no screenshot compositing.
 start()
 L.cn_test_action(32,0)
 for p in (0,1):L.cn_test_damage(p)
 h.capture(out/'both-damaged.png')
 h.run(65)
 check('Damage notifications expire',not L.cn_test_feedback(0,4) and not L.cn_test_feedback(1,4))
 start()
 L.cn_test_damage(1)
 h.capture(out/'p2-damaged.png')
 L.cn_test_lost_credit(1)
 h.capture(out/'p2-credit-loss.png')
 check('P2 capture has one native credit notice',L.cn_test_feedback(1,0) and not L.cn_test_legacy_credit_text())
 start(0)
 L.cn_test_damage(0)
 h.capture(out/'solo-damaged.png')
 L.cn_test_lost_credit(0)
 h.capture(out/'solo-credit-loss.png')
 # With no credits, the remaining partner still gets an explicit native state.
 start()
 L.cn_test_action(3,0)
 L.cn_test_lost_credit(1)
 h.capture(out/'out-of-credits.png')
 check('Retired co-op agent has Out of Credits state',L.cn_test_feedback(1,3) and L.cn_test_feedback(1,2)==2)
 check('No missing feedback asset',h.get(42)==0)
finally:
 (out/'results.json').write_text(json.dumps(rows,indent=2))
 h.close()
