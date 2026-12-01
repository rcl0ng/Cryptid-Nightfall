"""Longer v0.2 animation traces; no timed pose jumps are forced during playback."""
from harness import Host,ROOT
import ctypes as C,json
out=ROOT/'qa/run-v02-continuity';out.mkdir(exist_ok=True);rows=[]
def check(name,ok,detail=None):
 rows.append(dict(test=name,passed=bool(ok),detail=detail));print(rows[-1],flush=True);assert ok,(name,detail)
h=Host();L=h.lib;act=L.cn_test_action
L.cn_test_v02_texture.restype=C.c_char_p
try:
 for cam in (0,200):
  h.start(0,coop=1);act(12,0);act(25,60000);act(23,0);L.cn_test_camera(cam);L.cn_test_lunge_start(0)
  centers=[];bottoms=[];ages=[]
  for t in range(110):
   if t in (0,18,36,54,72,90):h.capture_path=str(out/f'lunge-{cam}-{t}.png')
   h.run();ages.append(L.cn_test_v02_info(4,0))
   if not L.cn_test_enemy(0,0):break
   if L.cn_test_body(0,0):
    x,y,w,ht=[L.cn_test_body(0,f) for f in (1,2,3,4)];centers.append(x+w/2);bottoms.append(y+ht)
  check('Complete lunge reaches player camera'+str(cam),max(ages)>=52 and L.cn_test_enemy(0,0)==0 and min(abs(centers[-1]-p) for p in (480,1440))<30,[max(ages),L.cn_test_enemy(0,0)])
  check('Complete lunge has no teleport camera'+str(cam),max(abs(b-a) for a,b in zip(centers,centers[1:]))<80,max(abs(b-a) for a,b in zip(centers,centers[1:])))
  check('Complete lunge stays above HUD camera'+str(cam),max(bottoms)<=952,max(bottoms))
 # A natural emergence proceeds into normal attack preparation, not a perpetually clipped actor.
 h.start(2,coop=1);act(12,0);act(25,60000);act(23,0);L.cn_test_water_start(2);poses=set();ages=[]
 for t in range(400):
  h.run();poses.add(L.cn_test_enemy(0,5));ages.append(L.cn_test_v02_info(4,0))
  if L.cn_test_enemy(0,5)>=8 and t%12==0:h.capture_path=str(out/f'water-attack-{t}.png')
 check('Emerging enemy reaches an attack naturally',max(poses)>=11,sorted(poses))
 check('Emerging enemy fully unclipped before attack',not L.cn_test_actor_v02(0,4))
 # Highway flyers must face both their outward and return travel after the entrance.
 for kind in (1,3,16):
  h.start(5,coop=1);act(12,0);act(25,60000);act(23,0);L.cn_test_single_enemy(kind);seen=set();last=None;bad=[]
  for _ in range(220):
   h.run();x=L.cn_test_actor_v02(0,9)-h.get(21);face=L.cn_test_actor_v02(0,0)
   if last is not None and x!=last and L.cn_test_enemy(0,5)<8:
    expected=1 if x>last else -1;seen.add(expected)
    if face!=expected:bad.append([x,last,face])
   last=x
  check('Highway flyer faces both travel directions '+str(kind),seen=={-1,1} and not bad,[sorted(seen),bad[:3]])
 # Track actual rendered centers, not merely bx/by, through walking/casting/recovery.
 for k in (3,4,6):
  h.start(k,1,1,1);act(23,0);maximum=0;last=None;frames=0
  for t in range(720):
   h.run()
   if h.get(17) or h.get(19) or not L.cn_test_body(4,0):last=None;continue
   x,y,w,ht=[L.cn_test_body(4,f) for f in (1,2,3,4)];center=x+w/2
   if last is not None:maximum=max(maximum,abs(center-last))
   last=center;frames+=1
   if t in (0,120,240,360,480,600):h.capture_path=str(out/f'boss-{k}-{t}.png')
  check('Rendered boss center has no erratic snaps '+str(k),maximum<65 and frames>100,[maximum,frames])
 # All target tiers sit symmetrically over each rendered boss body after windup.
 for k in range(8):
  for tier in range(3):
   h.start(min(k,6),1,2 if k==7 else 1,1);act(23,0);L.cn_test_target(tier)
   for _ in range(140):
    h.run()
    if h.get(17)==1:break
   x,y,w,ht=[L.cn_test_body(4,f) for f in (1,2,3,4)];n=h.get(18);points=[(L.cn_test_item(2,i,0)*7.5,L.cn_test_item(2,i,1)*135/28) for i in range(n)]
   cx=sum(p[0] for p in points)/n
   check(f'Boss{k} tier{tier} targets centered on drawn body',h.get(17)==1 and abs(cx-(x+w/2))<=8 and all(150<yy<950 for xx,yy in points),[x,w,round(cx,1),points])
 check('No missing continuity assets',h.get(42)==0,h.get(42))
finally:
 (out/'results.json').write_text(json.dumps(rows,indent=2));h.close()
