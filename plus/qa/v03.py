"""v0.3 movement/pose coupling, planted bosses, breathing, published beams and badges."""
from harness import Host,ROOT
import ctypes as C,json,numpy as np
from PIL import Image
out=ROOT/'qa/run-v03';out.mkdir(exist_ok=True);results=[]
def check(name,ok,detail=None):
 results.append(dict(test=name,passed=bool(ok),detail=detail));print(results[-1],flush=True);assert ok,(name,detail)
h=Host();L=h.lib;act=L.cn_test_action
L.cn_test_version.restype=L.cn_test_credit_name.restype=L.cn_test_v02_texture.restype=C.c_char_p
L.cn_test_texture_pixel.restype=C.c_uint32;L.cn_test_pixels.restype=C.c_void_p
body=lambda i:[L.cn_test_body(i,f) for f in (1,2,3,4)]
def quiet(ch=0,sec=0,fight=0,coop=1,diff=1):
 h.buttons=[0,0];h.start(ch,sec,fight,coop,diff);act(12,0);act(25,60000);act(23,0);act(16,0);L.cn_test_camera(0)
def pixels():return np.frombuffer(C.string_at(L.cn_test_pixels(),1920*1080*4),np.uint32).reshape(1080,1920).copy()
def shoot(x,y):h.aim(0,x,y);h.run(8);h.tap();h.run(8)
try:
 check('Title/core version shares v0.3',L.cn_test_version()==b'0.3')
 check('Exact creator credit is RC Long',L.cn_test_credit_name()==b'RC Long')
 L.cn_test_scene(15);h.capture(out/'title-version.png');L.cn_test_scene(L.cn_test_credits_state());h.capture(out/'credits-name.png')
 # Runtime correction mirrors the wrong-facing cells in BOTH banks before bounds/hits.
 for extra in (0,1):
  a=np.array(Image.open(ROOT/'assets/art'/('enemy-04'+('-extra' if extra else '')+'.alpha.png')))
  for frame in range(8):
   cw,ch=a.shape[1]//4,a.shape[0]//4;ok=True
   for y in range(20,ch,32):
    for x in range(20,cw,32):
     sx=cw-1-x if frame>=4 else x;expected=int(a[frame//4*ch+y,frame%4*cw+sx]);actual=L.cn_test_texture_pixel(4,extra,frame,x,y)>>24;ok&=actual==expected
   check(f'Wolf normalized orientation bank{extra} frame{frame}',ok)
 # Walking cycles advance with distance; the expected full stride is 85% body height.
 for ch,kind in [(0,0),(2,2),(3,10),(4,10)]:
  for ground in (120,190):
   quiet(ch);L.cn_test_v02_motion(1,kind);L.cn_test_enemy_ground(ground);old=L.cn_test_actor_v02(0,9);dist=0;start=None;cycles=[];lastphase=L.cn_test_v03(0,0)
   for _ in range(260):
    h.run();wx=L.cn_test_actor_v02(0,9);dist+=abs(wx-old)*5;old=wx;phase=L.cn_test_v03(0,0)
    if phase<lastphase:
     cycles.append(dist);dist=0
    lastphase=phase
   stride=L.cn_test_v03(1,0)
   check(f'Distance-driven walk ch{ch+1} kind{kind} ground{ground}',bool(cycles) and all(abs(c-stride)<=12 for c in cycles),[stride,cycles])
   h.capture(out/f'walk-{ch}-{ground}.png')
 # Every mode retains chapter progression, player scaling, and a longer boss endurance bar.
 scales=[125,130,135,145,155,165,175];pressure=[85,90,100,115,135,150,165];wait=[120,112,105,95,82,72,62]
 for diff in range(3):
  for coop in (0,1):
   for ch in range(7):
    quiet(ch,coop=coop,diff=diff);base=(30*([120,175,225][diff] if coop else [75,100,125][diff])+99)//100;expected=(base*pressure[ch]+99)//100
    check(f'Chapter pacing mode{diff} coop{coop} ch{ch+1}',h.get(23)==expected and L.cn_test_v03(12,0)==wait[ch],[h.get(23),expected])
    check(f'Enemy cap mode{diff} coop{coop} ch{ch+1}',L.cn_test_v03(10,0)==(2 if ch<3 or ch==5 else 3))
    quiet(ch,1,1,coop,diff);base=L.cn_test_v03(9,0)
    check(f'Boss endurance mode{diff} coop{coop} ch{ch+1}',h.get(15)==(base*scales[ch]+99)//100,[base,h.get(15)])
    if coop:
     for tier in range(3):
      before=h.get(14);bonus=L.cn_test_boss_bonus(tier)
      check(f'Target damage uses pre-endurance base mode{diff} ch{ch+1} tier{tier}',bonus==(base*(tier+1)+15)//16 and before-h.get(14)==bonus,[base,bonus])
   quiet(6,1,2,coop,diff);base=L.cn_test_v03(9,0);check(f'Vesperoth endurance mode{diff} coop{coop}',h.get(15)==(base*175+99)//100)
 # Natural phases: no horizontal movement during cast/recovery/target/recoil.
 for k in range(8):
  quiet(min(k,6),1,2 if k==7 else 1);oldphase=h.get(40);oldtarget=h.get(17);oldx=L.cn_test_v03(4,0);slips=[];walkmoves=[];seen=set()
  for _ in range(1000):
   h.run();phase=h.get(40);target=h.get(17);x=L.cn_test_v03(4,0);seen.add(phase)
   if not h.get(19):
    if phase in (2,3,4) and oldphase==phase and not target and not oldtarget and x!=oldx:slips.append([phase,oldx,x])
    if phase==1==oldphase and not target and not oldtarget:walkmoves.append(abs(x-oldx))
   oldphase,oldtarget,oldx=phase,target,x
  check('Boss planted casts/recovery '+str(k),not slips and {2,3,4}.issubset(seen),[slips[:3],sorted(seen)])
  check('Boss walking moves smoothly '+str(k),walkmoves and max(walkmoves)<=3 and sum(walkmoves)>0,[max(walkmoves) if walkmoves else None])
  h.capture(out/f'boss-{k}.png')
 # Breathing changes the torso while feet/aim geometry remain byte-stable.
 quiet(4,1,1);L.cn_test_target(1)
 for _ in range(120):
  h.run()
  if h.get(17)==1:break
 h.run(10);x,y,w,ht=body(4);a=pixels();box0=body(4);h.capture(out/'breathing-a.png');h.run(30);b=pixels();box1=body(4);h.capture(out/'breathing-b.png')
 chest=(slice(y+ht//4,y+ht//2),slice(x+w//2-20,x+w//2+20));feet=(slice(y+ht-18,y+ht),slice(x,x+w))
 check('Target breathing changes torso artwork',np.any(a[chest]!=b[chest]),int(np.count_nonzero(a[chest]!=b[chest])))
 check('Target breathing anchors feet and hit geometry',box0==box1 and np.array_equal(a[feet],b[feet]),[box0,box1])
 # Ring and sweep damage are distinct. Beam damage is latched to a prior drawn pass.
 for diff in range(3):
  for coop in (0,1):
   quiet(5,1,1,coop,diff);act(32,0);L.cn_test_target(1)
   for _ in range(500):
    h.run()
    if h.get(19):break
   seen=[0,0];premature=[];before=[h.get(4),h.get(5)]
   for t in range(110):
    latch=L.cn_test_v03(6,0);tip=L.cn_test_v03(5,0);hp=[h.get(4),h.get(5)];h.run()
    for p in range(1+coop):
     if h.get(4+p)<hp[p]:
      seen[p]+=1
      if not latch or tip<(960 if not coop else 1440 if p else 480):premature.append([p,t,latch,tip])
      check(f'Beam damage classification mode{diff} coop{coop} p{p}',L.cn_test_v03(7,p)==2)
    if t in (10,40,65):h.capture_path=str(out/f'ufo-{diff}-{coop}-{t}.png')
   check(f'Visible beam reaches each lane once mode{diff} coop{coop}',not premature and seen[:1+coop]==[1]*(1+coop),[seen,premature])
   quiet(5,1,1,coop,diff);act(32,0);L.cn_test_projectiles(1);ringhit=False
   for _ in range(180):
    h.run()
    if L.cn_test_v03(7,0)==1 or L.cn_test_v03(7,1)==1:ringhit=True;break
   check(f'Triple ring damage is distinct mode{diff} coop{coop}',ringhit and not h.get(19))
 # Open a persistent badge crate DURING a boss challenge: queue, then count down.
 quiet(3,1,1);L.cn_test_half_v03();L.cn_test_target(1);h.run(2);check('Boss badge crate visible during target windup',L.cn_test_body(18,0))
 shoot(35,157);check('Opening crate queues badge challenge',L.cn_test_badge_v02(0)==4 and h.get(33)==99,[L.cn_test_badge_v02(0),h.get(33)])
 snap=h.snapshot();h.run(5);h.restore(snap);check('Queued badge survives savestate',L.cn_test_badge_v02(0)==4)
 visible=True;overlap=False
 for _ in range(650):
  h.run();visible&=bool(L.cn_test_body(18,0));overlap|=h.get(33)==2 and bool(h.get(17) or h.get(19))
  if h.get(33)==2:break
 check('Badge remains visible throughout boss challenge/sweep',visible)
 check('Queued badge countdown begins after boss task',h.get(33)==2 and not overlap,[h.get(33),h.get(17),h.get(19)])
 for target in range(3):shoot(L.cn_test_item(3,target,0),L.cn_test_item(3,target,1))
 check('Queued badge collects on final target',h.get(33)==99 and L.cn_test_item(0,2,5))
 check('No missing v0.3 artwork/audio',h.get(42)==0,h.get(42))
finally:
 (out/'results.json').write_text(json.dumps(results,indent=2));h.close()
