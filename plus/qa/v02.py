"""v0.2 continuous motion, half-HP boss badges, health, scenes and OG sounds.
Fixtures select situations; all badge hits and weapon bursts use controller input.
"""
from harness import Host,ROOT
import ctypes as C,json
out=ROOT/'qa/run-v02';out.mkdir(exist_ok=True);rows=[]
def check(name,ok,detail=None):
 rows.append(dict(test=name,passed=bool(ok),detail=detail));print(rows[-1],flush=True)
 assert ok,(name,detail)
h=Host();L=h.lib;act=L.cn_test_action
L.cn_test_v02_texture.restype=C.c_char_p
L.cn_test_item.restype=C.c_int
body=lambda i:[L.cn_test_body(i,f) for f in (1,2,3,4)]
def quiet(ch=0,sec=0,fight=0,coop=1,diff=1):
 h.buttons=[0,0];h.start(ch,sec,fight,coop,diff);act(12,0);act(25,60000);act(23,0);act(16,0)
def shoot(x,y,p=0):
 h.aim(p,x,y);h.run(8);h.tap(p);h.run(8)
try:
 # Story choices are the exact original heroScene() references for all 21 beats.
 starts=[3,4,5,28,30,32,34];ends=[6,7,8,29,31,33,35]
 for ch in range(7):
  for beat,expected in enumerate([starts[ch],starts[ch],ends[ch]]):
   quiet(ch);actual=L.cn_test_scene_v02(beat)
   check(f'Chapter {ch+1} story {beat} uses original scene',actual==expected,[actual,expected])
   if beat==2:h.capture(out/f'post-boss-{ch+1}.png')
 for kind,expected in enumerate([41,42,43,35,40]):
  quiet(6);act(17,kind if kind!=3 else 2); # gate fixture below sets full badge mask
  if kind>=3:act(16,(1<<21)-1);act(17,4 if kind==4 else 2)
  check('Ending original reference '+str(kind),L.cn_test_scene_v02(3)==expected,L.cn_test_scene_v02(3))
 # No third field badge remains; final approaches have no supply/badge crates.
 for ch in range(7):
  quiet(ch,1);L.cn_test_badge(2);check('No third badge in Stage 2 '+str(ch+1),h.get(33)==99 and not L.cn_test_body(18,0))
 # Fully offscreen at initial spawn even after a panorama pan.
 for ch in (0,1,3,4,5,6):
  for cam in (0,128,252):
   quiet(ch);L.cn_test_camera(cam)
   for i in (0,1):
    L.cn_test_spawn(i);h.run(1);x,y,w,ht=body(i)
    check(f'Offscreen entry ch{ch+1} camera{cam} side{i}',x+w<=0 or x>=1920,[x,w])
 # Direction is measured from travel, including reversed source wolf art.
 for k in (0,4,8,16):
  for direction in (0,1):
   quiet(4);L.cn_test_v02_motion(direction,k);x0=L.cn_test_actor_v02(0,9)
   for _ in range(5):L.cn_test_v02_step()
   x1=L.cn_test_actor_v02(0,9);face=L.cn_test_actor_v02(0,0);flip=L.cn_test_actor_v02(0,1)
   check(f'Facing follows actual motion kind{k} dir{direction}',(x1>x0)==bool(direction) and face==(1 if direction else -1),[x0,x1,face])
   check(f'Artwork orientation kind{k} dir{direction}',flip==((not direction)^(k==4)),flip)
 # The actual water timer advances 0->60, then the actor walks clear of the pool.
 quiet(2);L.cn_test_water_start(2);seen=[];clips=[]
 for t in range(150):
  h.run();age=L.cn_test_actor_v02(0,2);clip=L.cn_test_actor_v02(0,4)
  if t in (43,49,59,75,120):h.capture(out/f'water-{t}.png')
  if age>=60:clips.append(clip)
  seen.append(age)
 check('Water naturally completes reveal at source timer 60',max(seen)>=60 and clips and not any(clips),[max(seen),clips[:4]])
 check('Water actor stays above lower HUD after reveal',sum(body(0)[1::2])<=952,body(0))
 for sec in (0,1):
  quiet(2,sec);check('Water allowed only in swamp Stage 1 '+str(sec),bool(L.cn_test_v02_info(7,2))==(sec==0))
 # Start lunges at actual sprite location at both extremes of the field camera.
 for cam in (0,200):
  quiet();L.cn_test_camera(cam);L.cn_test_lunge_start(0);x,y,w,ht=body(0);captured=L.cn_test_actor_v02(0,5)
  check('Lunge captures native anchor camera'+str(cam),abs(captured-(x+w//2))<=1,[captured,x,w])
  check('Lunge actually starts camera'+str(cam),L.cn_test_v02_info(3,0)==0)
  centers=[];bottoms=[]
  for t in range(28):
   h.run();x,y,w,ht=body(0);centers.append(x+w/2);bottoms.append(y+ht)
   if t in (0,10,20):h.capture(out/f'lunge-{cam}-{t}.png')
  check('Lunge advances its clock camera'+str(cam),L.cn_test_v02_info(4,0)>0,L.cn_test_v02_info(4,0))
  check('Lunge has no left teleport camera'+str(cam),max(abs(b-a) for a,b in zip(centers,centers[1:]))<80,centers)
  check('Lunge never sinks into lower HUD camera'+str(cam),max(bottoms)<=952,max(bottoms))
 # The approved baseball slide bank runs at fixed ground level and remains shootable.
 quiet(4);L.cn_test_single_enemy(8);L.cn_test_guard();floors=[];textures=[]
 for t in range(35):
  h.run();x,y,w,ht=body(0);floors.append(y+ht);textures.append(L.cn_test_v02_texture(0).decode())
  if t in (0,8,16,24,31):h.capture_path=str(out/f'guard-{t}.png')
 check('Guard plays approved baseball bank',textures.count('guard-slide')>=28,textures)
 check('Guard feet stay registered during slide',max(floors)-min(floors)<=2,[min(floors),max(floors)])
 check('Guard returns to human movement bank',textures[-1].startswith('enemy-08'),textures[-1])
 # Two pickup strengths share the same max-HP rule for both living players.
 for diff in range(3):
  for t,divisor in ((1,3),(3,2)):
   quiet(4,diff=diff);act(14,0);maximum=L.cn_test_v02_info(0,0);L.cn_test_bonus(t,0);expected=min(maximum,10+(maximum+divisor-1)//divisor)
   check(f'Shared HP strength {t} difficulty {diff}',h.get(4)==h.get(5)==expected,[maximum,expected,h.get(4),h.get(5)])
   L.cn_test_bonus(t,1);L.cn_test_bonus(t,0);check('Shared HP capped '+str((diff,t)),h.get(4)==h.get(5)==maximum)
 for ch in (0,1):
  for t in (1,3):
   quiet(ch);act(14,0);L.cn_test_bonus(t,0);check(f'No health in early chapter {ch+1} type{t}',h.get(4)==h.get(5)==10)
 # Actual crate opening and all three target hits, not direct badge-award fixtures.
 for ch in range(7):
  quiet(ch,1,2 if ch==6 else 1);L.cn_test_badge_half()
  check('Half HP badge crate appears '+str(ch+1),L.cn_test_badge_v02(0)==1 and L.cn_test_body(18,0))
  h.capture(out/f'badge-crate-{ch+1}.png');shoot(35,157)
  check('Crate shot starts three targets '+str(ch+1),h.get(33)==2 and h.get(65)==0 and h.get(17)==0)
  h.capture(out/f'badge-targets-{ch+1}.png');snap=h.snapshot();clock=h.get(63);h.run(4);h.restore(snap)
  check('Boss badge savestate restores countdown '+str(ch+1),h.get(63)==clock)
  for t in range(3):shoot(L.cn_test_item(3,t,0),L.cn_test_item(3,t,1))
  check('Last hit collects boss badge '+str(ch+1),h.get(33)==99 and L.cn_test_item(0,2,5) and h.get(34)==1,[h.get(33),h.get(34)])
 quiet(6,1,1);L.cn_test_badge_half();check('Human Vesper has no badge crate',L.cn_test_badge_v02(0)==0 and not L.cn_test_body(18,0))
 quiet(3,1,1);L.cn_test_badge_half();shoot(35,157);limit=h.get(64);h.run(limit+3)
 check('Boss badge times out without award',h.get(33)==99 and not L.cn_test_item(0,2,5),[h.get(33),h.get(64)])
 # Baseline matches every paired walking frame, independent of texture cell padding.
 for k in (3,4,6):
  quiet(k,1,1);bottoms=[]
  for f in range(8):
   for age in (0,4):
    L.cn_test_static_pose(f,age);x,y,w,ht=body(4);bottoms.append(y+ht)
  check('Boss visual baseline stable '+str(k),max(bottoms)-min(bottoms)<=2,[min(bottoms),max(bottoms)])
 # Correct saucer texture and source staggered triple-ring attack.
 quiet(5);L.cn_test_single_enemy(14);check('Highway small saucer uses craft artwork',L.cn_test_v02_texture(0)==b'highway-saucer')
 for flag in (1,2):
  quiet(5,1,1 if flag==1 else 0);L.cn_test_projectiles(flag)
  check('OG triple rings '+str(flag),sum(L.cn_test_detail(3,i) for i in range(6))==3 and [L.cn_test_detail(5,i) for i in range(3)]==[0,6,12])
  h.run(20);points=[(L.cn_test_v02_ring(i,0),L.cn_test_v02_ring(i,1),L.cn_test_v02_ring(i,2)) for i in range(3)]
  check('Compact triple ring spacing '+str(flag),all((a[0]-b[0])**2+(a[1]-b[1])**2<(a[2]+b[2])**2 for a,b in zip(points,points[1:])),points)
  h.capture(out/f'triple-rings-{flag}.png')
 # Original one-shot sounds, including five sound events for five MG bullets.
 for weapon,sound in ((0,0),(1,16),(2,5),(3,6),(4,4)):
  quiet(4);L.cn_test_weapon(0,weapon,5 if weapon==2 else 20);before=L.cn_test_v02_info(1,sound);shots=h.get(29);shoot(130,130);h.run(35)
  count=5 if weapon==2 else 1
  check('OG weapon sound event '+str(weapon),L.cn_test_v02_info(1,sound)-before==count,[L.cn_test_v02_info(1,sound)-before,count])
  check('Weapon shot count '+str(weapon),h.get(29)-shots==count,[h.get(29)-shots,count])
 check('No missing v0.2 art or audio',h.get(42)==0,h.get(42))
finally:
 (out/'results.json').write_text(json.dumps(rows,indent=2));h.close()
