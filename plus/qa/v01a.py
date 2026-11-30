"""Input/UI, visual registration, highway and gameplay corrections for v0.1a."""
from harness import Host,ROOT
from pathlib import Path
import json,ctypes as C
out=ROOT/'qa/run-v01a';out.mkdir(exist_ok=True);rows=[]
def check(name,ok,detail=None):
 rows.append(dict(test=name,passed=bool(ok),detail=detail));print(rows[-1],flush=True)
 if not ok:raise AssertionError(name)
h=Host();L=h.lib;act=L.cn_test_action
try:
 check('Title has menu music',h.get(59)==12,h.get(59))
 # IR position cannot choose initials: all selections use active player's D-pad.
 h.start(coop=1);L.cn_test_initials(3,1);h.run(20)
 for p in (0,1):
  h.aim(p,240,180);h.run(2);h.tap(p);h.tap(p,7);h.tap(p);h.tap(p,7);h.tap(p)
  h.capture(out/f'initials-p{p+1}.png');h.tap(p,3);h.run(20)
 check('Both initials spell ABC',all(L.cn_test_detail(16,i)==ord('ABC'[i%3]) for i in range(6)))
 check('Both agents enter initials without IR',L.cn_test_detail(1,0)==3 and h.get(0)==1,[L.cn_test_detail(1,0),h.get(0)])
 h.capture(out/'file-menu.png')
 # The two retry actions are distinct from saved chapter-menu selection.
 for coop in (0,1):
  h.start(2,coop=coop);act(3,1);h.run(1)
  # Use exact source constant through a fixture below rather than assuming enum.
  L.cn_test_loss_menu();h.run(25);h.tap(key=5);h.tap();L.cn_test_begin()
  check('Retry Chapter is full continue '+str(coop),h.get(12)==L.cn_test_credit_allowance(),h.get(12))
  h.start(2,coop=coop);act(3,0);L.cn_test_loss_menu();h.run(25);h.tap();L.cn_test_begin()
  check('Retry Checkpoint allowance '+str(coop),h.get(12)==(4 if coop else 2),h.get(12))
 h.start(2,coop=1);act(3,0);L.cn_test_unlock();L.cn_test_chapters();h.run(25);h.tap(key=5);h.tap();L.cn_test_begin()
 check('Chapter menu preserves saved zero credits across chapters',h.get(12)==0,h.get(12))
 # Every ending flows into credits automatically, then controller returns to title.
 for kind in range(5):
  h.start(6);L.cn_test_win_result(kind);h.run(2);check('Ending '+str(kind)+' goes to credits',h.get(0)==L.cn_test_credits_state());h.capture(out/f'credits-{kind}.png');h.run(25);h.tap();check('Credits returns to title',h.get(0)==15,h.get(0))
 # Crates already travel out of view before the final field viewport.
 for ch in (0,1,2,3,4,6):
  visible=[]
  for diff in range(3):
   h.start(ch,1,coop=1,diff=diff);L.cn_test_camera(252);h.run(2)
   for i in list(range(8,16))+list(range(16,19)):
    if L.cn_test_body(i,0):
     x=L.cn_test_body(i,1);w=L.cn_test_body(i,3)
     if x+w>0 and x<1920:visible.append([diff,i])
  check('Final approach already crate-free '+str(ch+1),not visible,visible)
 # Static scenery shifts by exactly the painted panorama camera displacement.
 h.start(0);L.cn_test_camera(0);h.run();x=L.cn_test_body(8,1);L.cn_test_camera(20);h.run();x2=L.cn_test_body(8,1)
 check('Crate follows 2D background pan',x-x2==50,[x,x2])
 h.start(0);L.cn_test_finish();h.run();check('Stage clear uses dark music',h.get(59)==13,h.get(59))
 # Frozen walking poses: no old SNES pose-height scaling or anchor jumps.
 for k in range(8):
  h.start(min(k,6),1,2 if k==7 else 1,1);boxes=[]
  for f in range(8):
   for age in (0,4):
    L.cn_test_static_pose(f,age);boxes.append([L.cn_test_body(4,j) for j in (1,2,3,4)])
  bottoms=[b[1]+b[3] for b in boxes];check('Boss '+str(k)+' fixed walking baseline',max(bottoms)-min(bottoms)<16,[min(bottoms),max(bottoms)])
  h.capture(out/f'boss-{k}.png')
 # Walking resumes from its held position after target/sweep pauses.
 for k in range(8):
  h.start(min(k,6),1,2 if k==7 else 1,1);act(23,0);old=L.cn_test_boss_position(0);maximum=0;vertical=set()
  for _ in range(720):
   h.run();x=L.cn_test_boss_position(0);maximum=max(maximum,abs(x-old));old=x;vertical.add(L.cn_test_boss_position(1))
  check('Boss '+str(k)+' has no position snaps across attacks',maximum<=3,maximum)
  check('Boss '+str(k)+' fixed simulation floor',len(vertical)==1,sorted(vertical))
 # Exact source chapter rosters; co-op pair arrivals use opposite directions.
 roster=[{0,3,4,5,6,7},{1,3,4,5,6,7},{2,3,5,6,7},{5,7,10,12,14},{8,9,10,11,13,14},{1,3,14,16},{8,9,10,11,13,16}]
 for ch in range(7):
  h.start(ch,coop=1);seen=set()
  for i in range(12):L.cn_test_spawn(i%4);seen.add(L.cn_test_enemy(i%4,1))
  check('Original chapter roster '+str(ch+1),seen==roster[ch],[sorted(seen),sorted(roster[ch])])
  if ch!=2:check('Opposing co-op pair '+str(ch+1),L.cn_test_detail(12,2)!=L.cn_test_detail(12,3))
 h.start(4);L.cn_test_single_enemy(8);L.cn_test_guard();check('Guard slide activates',L.cn_test_detail(2,0)>0);h.capture(out/'guard-slide.png')
 for flag in (1,2):
  h.start(5,1,1 if flag==1 else 0,1);L.cn_test_projectiles(flag)
  check('Saucer triple rings '+str(flag),sum(L.cn_test_detail(4,i) for i in range(6))==3 and sum(L.cn_test_detail(3,i) for i in range(6))==3)
  h.run(36);h.capture(out/f'rings-{flag}.png')
 h.start(5);L.cn_test_camera(90);h.run(12);h.capture(out/'highway.png')
 check('First highway sign drawn',any(L.cn_test_detail(8,i)>=8 for i in range(L.cn_test_detail(7,0))))
 L.cn_test_camera(210);h.run(12);check('Second highway sign drawn',sum(L.cn_test_detail(8,i)>=8 for i in range(L.cn_test_detail(7,0)))>=1)
 h.start(4,coop=1);L.cn_test_damage(1);h.capture(out/'p2-damage.png');L.cn_test_lost_credit(1);h.capture(out/'p2-credit.png')
 h.start(0);L.cn_test_single_enemy(0);found=False
 for j in range(8):
  h.run();valid=L.cn_test_barrel(j,0)
  if not valid:continue
  x,y,w,ht=[L.cn_test_barrel(j,f) for f in (1,2,3,4)];L.cn_test_drop_near_barrel(j);before=L.cn_test_enemy(0,4)
  for yy in range((y+ht//3)*28//135,(y+ht)*28//135,2):
   for xx in range((x+w//3)*2//15,(x+w)*2//15,2):
    if L.cn_test_barrel_shot(xx,yy):found=True;break
   if found:break
  if found:
   check('Exploding barrel hurts nearby enemy',L.cn_test_enemy(0,4)<before or L.cn_test_enemy(0,0)!=1)
   h.capture(out/'barrel.png');break
 check('Barrel detonated once',found)
 h.start(2);L.cn_test_water(65);h.capture(out/'water-65.png');L.cn_test_water(90);h.capture(out/'water-90.png')
 h.start(0);L.cn_test_story();h.run(95);h.capture(out/'dialogue.png')
 check('No missing correction assets',h.get(42)==0,h.get(42))
finally:
 (out/'results.json').write_text(json.dumps(rows,indent=2));h.close()
