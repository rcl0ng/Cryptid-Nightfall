"""v0.4 locomotion/recovery, earned drops, concurrent badge shots and entrance."""
from harness import Host,ROOT
import ctypes as C,json,os,numpy as np
from PIL import Image,ImageDraw
out=ROOT/'qa/run-v04';out.mkdir(exist_ok=True);results=[]
def check(name,ok,detail=None):
 r=dict(test=name,passed=bool(ok),detail=detail);results.append(r);print(r,flush=True);assert ok,(name,detail)
groups=os.environ.get('CN_V04_GROUPS','').split(',');enabled=lambda name:groups==[''] or name in groups
h=Host();L=h.lib;act=L.cn_test_action
L.cn_test_version.restype=L.cn_test_v02_texture.restype=C.c_char_p
L.cn_test_pixels.restype=C.c_void_p
def quiet(ch=0,sec=0,boss=0,coop=1,diff=1):
 h.buttons=[0,0];h.start(ch,sec,boss,coop,diff);act(12,0);act(25,60000);act(23,0);L.cn_test_camera(0)
def shot(x,y,p=0):h.aim(p,x,y);h.run(4);h.tap(p);h.run(4)
def drops():return [(i,L.cn_test_v04(6,i)) for i in range(4) if L.cn_test_v04(5,i)]
def kill():L.cn_test_single_enemy(0);act(1,0);h.run()
def pixels():return np.frombuffer(C.string_at(L.cn_test_pixels(),1920*1080*4),np.uint32).reshape(1080,1920).copy()
try:
 check('Opening/core build version is 0.4',L.cn_test_version()==b'0.4')
 L.cn_test_scene(15);h.capture(out/'title-v04.png')
 if enabled('movement'):
  # A clock must advance actual rendered art, including low-distance steps.
  for kind in range(18):
   for direction in (0,1):
    quiet();L.cn_test_v04_clear_props();L.cn_test_v02_motion(direction,kind);seen=set()
    for t in range(88):
     h.run()
     if L.cn_test_v04(0,0):seen.add((L.cn_test_body(0,5),L.cn_test_v02_texture(0).decode().endswith('-extra')))
    check(f'Kind {kind:02d} direction {direction} renders cycling movement',len(seen)>=12,sorted(seen))
   quiet();L.cn_test_v04_clear_props();L.cn_test_single_enemy(kind);h.run(16);L.cn_test_v04_flash();seen=set()
   for _ in range(70):h.run();seen.add(L.cn_test_body(0,5))
   check(f'Kind {kind:02d} movement continues after hit flash',len(seen)>=7,sorted(seen))
  sequences=[]
  for depth in (120,190):
   quiet(2);L.cn_test_v04_clear_props();L.cn_test_v02_motion(0,5);L.cn_test_enemy_ground(depth);seq=[]
   for _ in range(64):h.run();seq.append((L.cn_test_body(0,5),L.cn_test_v02_texture(0).decode().endswith('-extra')))
   sequences.append(seq)
  check('Animation cadence is independent of depth-scaled travel',sequences[0]==sequences[1])
  # Real ranged attack returns to animated movement without a pause/reset.
  for chapter,section in [(1,1),(2,0),(2,1),(4,1)]:
   quiet(chapter,section);L.cn_test_v04_clear_props();L.cn_test_single_enemy(6);h.run(10);L.cn_test_v04_attack();attacked=False;returned=False;keys=set()
   for _ in range(260):
    h.run();a=L.cn_test_v02_info(5,0)
    attacked|=a==2
    if attacked and not a and L.cn_test_v04(0,0):returned=True;keys.add(L.cn_test_body(0,5))
   check(f'{chapter+1}-{section+1} ranged attack returns to cycling movement',attacked and returned and len(keys)>=4,[attacked,returned,sorted(keys)])
   h.capture(out/f'movement-{chapter+1}-{section+1}.png')
 if enabled('pacing'):
  # All three modes keep a progressive encounter/endurance curve.
  for diff in range(3):
   for coop in (0,1):
    quota=[];wait=[];hp=[]
    for ch in range(7):
     quiet(ch,coop=coop,diff=diff);quota.append(h.get(23));wait.append(L.cn_test_v03(12,0))
     quiet(ch,1,1,coop,diff);hp.append(h.get(15));check(f'Boss HP increased mode{diff} coop{coop} chapter{ch+1}',h.get(15)>L.cn_test_v03(9,0))
    check(f'Encounter progression mode{diff} coop{coop}',all(a<b for a,b in zip(quota,quota[1:])),quota)
    check(f'Attack spacing ramps mode{diff} coop{coop}',all(a>b for a,b in zip(wait,wait[1:])),wait)
   quiet(5,diff=diff);L.cn_test_single_enemy(14);check(f'Small saucer requires extra pistol hits mode{diff}',L.cn_test_enemy(0,4)==2+diff)
 if enabled('bosses'):
  # Intro uses a calm 16-key cycle rather than the combat/publication cadence.
  for boss in range(8):
   quiet(min(boss,6),1,2 if boss==7 else 1);L.cn_test_v04_intro()
   runs=[];last=None;n=0;seen=set()
   for _ in range(180):
    h.run();key=(L.cn_test_body(4,5),L.cn_test_v02_texture(4).decode());seen.add(key)
    if key!=last:
     if n:runs.append(n)
     n=1;last=key
    else:n+=1
   check(f'Boss {boss} dialogue animation has calm holds',len(seen)>=8 and min(runs[1:] or [0])>=9,[len(seen),runs[:8]])
   h.capture(out/f'intro-{boss}.png')
  quiet(4,1,1);L.cn_test_target(1)
  for _ in range(120):
   h.run()
   if h.get(17)==1:break
  h.run(10);a=pixels();box=[L.cn_test_body(4,f) for f in (1,2,3,4)];h.capture(out/'breath-a.png');h.run(45);b=pixels();h.capture(out/'breath-b.png');x,y,w,ht=box
  chest=(slice(y+ht//5,y+ht*3//5),slice(x,x+w));feet=(slice(y+ht-15,y+ht),slice(x,x+w))
  check('Breathing visibly changes chest/shoulder pixels',np.count_nonzero(a[chest]!=b[chest])>400,int(np.count_nonzero(a[chest]!=b[chest])))
  check('Breathing preserves feet and body registration',np.array_equal(a[feet],b[feet]) and box==[L.cn_test_body(4,f) for f in (1,2,3,4)])
 if enabled('supplies'):
  # Supplies are scores; weapons and low-health recovery are earned from kills.
  for ch in range(7):
   for sec in (0,1):
    quiet(ch,sec)
    check(f'{ch+1}-{sec+1} crates contain no weapons or health',all(L.cn_test_item(1,i,4)==2 for i in range(8)))
    check(f'{ch+1}-{sec+1} at most three ordinary crates',sum(L.cn_test_item(1,i,3)<2 for i in range(8))<=3)
    starts=[L.cn_test_v04(10,i) for i in range(6)]
    check(f'{ch+1}-{sec+1} barrel appearances span stage progress',len(set(starts))==6 and max(starts)>=50,starts)
    act(15,0);check(f'{ch+1}-{sec+1} final field approach has no crates',all(L.cn_test_item(1,i,3)==2 for i in range(8)))
  for ch in range(7):
   quiet(ch);L.cn_test_v04_clear_props();kill();kill();check(f'Chapter {ch+1} no premature weapon drop',not drops());kill()
   check(f'Chapter {ch+1} enemy kill earns weapon drop',len(drops())==1 and drops()[0][1]==0,drops())
   for _ in range(8):kill()
   check(f'Chapter {ch+1} pending weapon prevents another',len([t for _,t in drops() if t==0])==1,drops())
   L.cn_test_v04_clear_drops();L.cn_test_weapon(0,4,20);kill();check(f'Chapter {ch+1} loaded special prevents weapon drop',not drops(),drops())
   L.cn_test_weapon(0,0,0);L.cn_test_v04_hp(0,2);kill()
   check(f'Chapter {ch+1} healing requires eligible low HP',any(t in (1,3,4) for _,t in drops())==(ch>=2),drops())
  # Collect the actual loose weapon with trigger input; use chapter allowances.
  for ch in range(7):
   quiet(ch);L.cn_test_v04_clear_props();kill();kill();kill();h.run(25)
   slot=drops()[0][0];x,y,w,ht=[L.cn_test_body(20+slot,f) for f in (1,2,3,4)]
   h.aim(0,round((x+w/2)*2/15),round((y+ht/2)*28/135));h.tap();h.run(2)
   allowed=([1,2,3] if ch<3 else [1,3,4] if ch==5 else [1,2,3,4])
   check(f'Chapter {ch+1} actual weapon drop pickup obeys roster',h.get(8) in allowed,[h.get(8),drops()])
  quiet(6);L.cn_test_v04_clear_props();L.cn_test_v04_trainer(1);kill();kill();kill();h.run(25)
  slot=drops()[0][0];x,y,w,ht=[L.cn_test_body(20+slot,f) for f in (1,2,3,4)];h.aim(0,round((x+w/2)*2/15),round((y+ht/2)*28/135));h.tap()
  check('Trainer enemy weapon drop gives rockets',h.get(8)==3,h.get(8))
  for diff in range(3):
   for typ,den in [(4,4),(1,3),(3,2)]:
    quiet(2,diff=diff);L.cn_test_v04_hp(0,2);L.cn_test_v04_hp(1,3);maximum=L.cn_test_v02_info(0,0);L.cn_test_bonus(typ,0)
    check(f'Healing {den}th shared correctly mode{diff}',[h.get(4),h.get(5)]==[min(maximum,2+(maximum+den-1)//den),min(maximum,3+(maximum+den-1)//den)])
  quiet(2);L.cn_test_v04_clear_props();L.cn_test_v04_hp(0,7);kill();check('Low HP can earn health immediately',any(t in (1,3,4) for _,t in drops()))
  L.cn_test_v04_clear_drops();kill();check('Health drop cooldown prevents immediate refill',not drops(),drops())
  act(20,700);kill();check('Health drop becomes available after cooldown',any(t in (1,3,4) for _,t in drops()))
  L.cn_test_v04_clear_drops();act(20,1400);kill();check('At most two health drops per stage',not any(t in (1,3,4) for _,t in drops()),drops())
 if enabled('badges'):
  # Badge crate/targets remain usable during BOTH boss targets and sweeps.
  for mode in range(3):
   for boss in range(8):
    for sweep in (0,1):
     act(16,0);quiet(min(boss,6),1,2 if boss==7 else 1,diff=mode);L.cn_test_badge_half()
     if sweep:act(11,0)
     else:L.cn_test_target(1)
     h.run(3)
     if boss==6:
      check(f'Human Vesper reserves Badge 3 for Vesperoth mode{mode} sweep{sweep}',not L.cn_test_body(18,0));continue
     check(f'Badge visible boss{boss} mode{mode} sweep{sweep}',L.cn_test_body(18,0))
     shot(35,157);check(f'Badge opens immediately boss{boss} mode{mode} sweep{sweep}',h.get(33)==2,[h.get(33),L.cn_test_badge_v02(0)])
     clock=h.get(63);h.run(5);check(f'Badge timer live during attack boss{boss} mode{mode} sweep{sweep}',h.get(63)>clock)
     if boss==5 and mode==1:h.capture(out/f'ufo-badge-active-{sweep}.png')
     for target in range(3):shot(L.cn_test_item(3,target,0),L.cn_test_item(3,target,1),target%2)
     check(f'Last badge target collects during attack boss{boss} mode{mode} sweep{sweep}',L.cn_test_item(0,2,5) and h.get(33)==99,[h.get(33),h.get(65)])
     if boss==5 and mode==1:
      h.capture(out/f'ufo-badge-during-{sweep}.png')
 if enabled('ufo'):
  for diff in range(3):
   for coop in (0,1):
    quiet(5,1,1,coop,diff);act(32,0);L.cn_test_target(1);act(11,0);seen=[0,0];premature=[]
    for t in range(105):
     latch=L.cn_test_v03(6,0);tip=L.cn_test_v03(5,0);hp=[h.get(4),h.get(5)];h.run()
     for player in range(1+coop):
      if h.get(4+player)<hp[player]:
       seen[player]+=1
       if not latch or tip<(960 if not coop else 1440 if player else 480):premature.append([player,t,latch,tip])
       check(f'UFO beam damage classification mode{diff} coop{coop} p{player}',L.cn_test_v03(7,player)==2)
    check(f'UFO visible pass hits each lane once mode{diff} coop{coop}',not premature and seen[:1+coop]==[1]*(1+coop),[seen,premature])
    quiet(5,1,1,coop,diff);L.cn_test_badge_half();act(32,0);L.cn_test_projectiles(1);ringhit=False
    for _ in range(180):
     h.run()
     if L.cn_test_v03(7,0)==1 or L.cn_test_v03(7,1)==1:ringhit=True;break
    check(f'UFO triple ring remains a separate attack mode{diff} coop{coop}',ringhit and not h.get(19))
  # Input stays live during sweeps, but pause must freeze it and both clocks.
  act(16,0);quiet(5,1,1);L.cn_test_badge_half();h.run(2)
  x,y,w,ht=[L.cn_test_body(18,f) for f in (1,2,3,4)];shot(round((x+w/2)*2/15),round((y+ht/2)*28/135))
  act(11,0);h.run(12);h.tap(key=3)
  clocks=[h.get(f) for f in (13,60,63)];ammo=h.get(6);h.tap();h.run(15)
  check('Pause freezes sweep and badge countdowns',h.get(39) and clocks==[h.get(f) for f in (13,60,63)],clocks)
  check('Paused sweep does not fire or spend ammo',h.get(6)==ammo,[ammo,h.get(6)])
  h.capture(out/'ufo-paused.png');h.tap(key=3);h.run(3)
  check('Sweep resumes with badge countdown live',not h.get(39) and h.get(60)>clocks[1] and h.get(63)>clocks[2])
 if enabled('entrance'):
  # Crest reveals the roof, follows the road and stops above HUD at road width.
  quiet(5,1,1);lastw=0
  for t in [90,120,180,240,300,390,480,600]:
   L.cn_test_v04_entrance(t);g=[L.cn_test_v04(12,i) for i in range(6)]
   check(f'Entrance growth remains centered t{t}',abs(g[0]+g[2]/2-960)<=1 and g[2]>=lastw,g);lastw=g[2]
   h.capture(out/f'entrance-{t}.png')
   if t>=480:check(f'Entrance base matches road above HUD t{t}',abs(g[2]-L.cn_test_v04(13,0))<=1 and g[4]<950 and g[1]>=150,g)
 check('No missing v0.4 graphics or audio',h.get(42)==0,h.get(42))
finally:
 (out/('results'+('-'+','.join(groups) if groups!=[''] else '')+'.json')).write_text(json.dumps(results,indent=2));h.close()
