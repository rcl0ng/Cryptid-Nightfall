"""Post-boss progression, real credit/retry accounting and case persistence."""
import json
from harness import Host, ROOT

out = ROOT / 'qa/run-results-screen'
out.mkdir(exist_ok=True)
rows = []

def check(name, ok):
 rows.append(dict(test=name, passed=bool(ok)))
 print(rows[-1], flush=True)
 assert ok, name

h = Host()
L = h.lib
try:
 L.cn_test_action(4, 0)
 L.cn_test_action(5, 42)
 h.start(0, coop=1)
 L.cn_test_action(6, 2)
 check('New case has no spent credits or continues',
       L.cn_test_usage(0, 0) == L.cn_test_usage(0, 1) == L.cn_test_usage(1, 0) == 0)
 for p in (0, 1, 1):
  for _ in range(8):
   L.cn_test_damage(p)
  h.run(20)
  h.tap(p, 8)
 check('Spent credits counted once per lost life and separately per agent',
       L.cn_test_usage(0, 0) == 1 and L.cn_test_usage(0, 1) == 2)
 L.cn_test_loss_menu()
 h.run(25)
 h.tap()
 L.cn_test_begin()
 check('Checkpoint retry counts as one continue', L.cn_test_usage(1, 0) == 1)
 L.cn_test_loss_menu()
 h.run(25)
 h.tap(key=5)
 h.tap()
 L.cn_test_begin()
 check('Chapter retry counts as one additional continue', L.cn_test_usage(1, 0) == 2)
 L.cn_test_flush()
 L.cn_test_action(7, 0)
 L.cn_test_action(8, 0)
 check('Named case reload preserves usage totals',
       L.cn_test_usage(0, 0) == 1 and L.cn_test_usage(0, 1) == 2 and L.cn_test_usage(1, 0) == 2)
 L.cn_test_action(10, 32500)
 L.cn_test_result_stats(0, 32500, 20000, 120, 94)
 L.cn_test_result_stats(1, 28750, 17500, 110, 82)
 L.cn_test_action(16, 3)
 L.cn_test_scene(5)
 h.run(25)
 check('Results have no menu choices', L.cn_test_detail(11, 0) == 0)
 h.capture(out / 'post-boss-coop.png')
 for key in (5, 4, 6, 7, 8, 3):
  h.tap(key=key)
 check('D-pad, Reload and Start cannot activate removed choices', h.get(0) == 5)
 snap = h.snapshot()
 h.tap(1)
 check('P2 Trigger advances exactly one chapter', h.get(1) == 1 and h.get(0) != 5)
 h.restore(snap)
 h.tap()
 check('P1 Trigger advances exactly one chapter', h.get(1) == 1 and h.get(0) != 5)
 check('Moving to a new chapter starts its own usage totals',
       L.cn_test_usage(0, 0) == L.cn_test_usage(0, 1) == L.cn_test_usage(1, 0) == 0)
 h.restore(snap)
 check('Savestate restores usage totals', L.cn_test_usage(1, 0) == 2)
 # The same layout must also fit solo play.
 L.cn_test_action(6, 1)
 h.start(2, coop=0)
 L.cn_test_scene(5)
 h.run(25)
 h.capture(out / 'post-boss-solo.png')
 L.cn_test_action(4, 0)
 L.cn_test_action(5, 43)
 check('A different new case does not inherit usage totals',
       L.cn_test_usage(0, 0) == L.cn_test_usage(0, 1) == L.cn_test_usage(1, 0) == 0)
finally:
 (out / 'results.json').write_text(json.dumps(rows, indent=2))
 h.close()
