"""Diagnostic playback of v0.3 candidate; production mechanics/art are unchanged.
Fixture API selects chapters/bosses and protects HP for uninterrupted observation.
Each video contains every simulated frame at 60 fps, downsampled to 960x540.
"""
from harness import Host,ROOT,VIDEO
import ctypes as C,json,subprocess,argparse
from pathlib import Path
import numpy as np
parser=argparse.ArgumentParser();parser.add_argument('--only',nargs='*');args=parser.parse_args()
out=ROOT/'qa/run-animation-audit-v03';out.mkdir(exist_ok=True)
h=Host(ROOT/'build/animation_audit_v03.so');L=h.lib
L.cn_audit_boss_texture.restype=C.c_char_p;L.cn_test_v02_texture.restype=C.c_char_p
rec=None;counter=0;rows=[]
@VIDEO
def video(data,w,height,pitch):
 global counter
 h.keep[1](data,w,height,pitch)
 if rec:
  a=np.frombuffer(C.string_at(data,height*pitch),np.uint8).reshape(height,w,4)
  rec.stdin.write(a[::2,::2].tobytes())
 counter+=1
L.retro_set_video_refresh(video);h.keep.append(video)
def start_record(name):
 global rec
 rec=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s','960x540','-r','60','-i','pipe:0','-an','-c:v','libx264','-preset','ultrafast','-crf','22','-pix_fmt','yuv420p','-movflags','+faststart',str(out/(name+'.mp4'))],stdin=subprocess.PIPE)
def stop_record():
 global rec
 rec.stdin.close();assert rec.wait()==0;rec=None

def row(t):
 enemies=[]
 for i in range(4):
  if not L.cn_test_enemy(i,0):continue
  enemies.append(dict(slot=i,kind=L.cn_test_enemy(i,1),active=L.cn_test_enemy(i,0),pose=L.cn_test_enemy(i,5),age=L.cn_test_enemy(i,7),wx=L.cn_test_actor_v02(i,9),face=L.cn_audit_enemy(i,9),size=L.cn_audit_enemy(i,7),walk=L.cn_audit_enemy(i,0),loops=L.cn_audit_enemy(i,1),since=L.cn_audit_enemy(i,2),attack=L.cn_audit_enemy(i,6),texture=L.cn_test_v02_texture(i).decode(),box=[L.cn_test_body(i,f) for f in range(6)]))
 return dict(t=t,state=h.get(0),camera=h.get(21),hp=[h.get(4),h.get(5)],phase=h.get(40),target=h.get(17),sweep=h.get(19),sweep_elapsed=h.get(60),boss_pose=h.get(37)%64,boss_since=L.cn_audit_boss(0),boss_center=L.cn_test_v03(4,0),ufo_tip=L.cn_test_v03(5,0),damage_kind=[L.cn_test_v03(7,i) for i in range(2)],boss_x=L.cn_test_boss_position(0),boss_texture=L.cn_audit_boss_texture().decode(),boss_frame=L.cn_audit_boss(9),boss_box=[L.cn_test_body(4,f) for f in range(6)],badgestate=L.cn_test_badge_v02(0),badgebox=L.cn_test_body(18,0),enemies=enemies)
def scenario(name,ch,frames,boss=0,coop=1,diff=1,protect=True):
 if args.only and name not in args.only:return None
 h.buttons=[0,0];h.start(ch,1 if boss else 0,boss,coop,diff)
 if protect:L.cn_test_action(23,0)
 trace=[];start_record(name)
 for t in range(frames):
  if name=='badge-interruption' and t==30:L.cn_test_target(1)
  h.run();r=row(t);trace.append(r)
  if name.startswith('ufo') and t and r['hp']!=trace[-2]['hp']:
   h.capture_path=str(out/f'{name}-damage-{t}.png')
  if name=='badge-interruption' and t in (0,31,100,520):h.capture_path=str(out/f'badge-{t}.png')
 stop_record();assert h.get(42)==0,(name,h.get(42))
 (out/(name+'.json')).write_text(json.dumps(trace,separators=(',',':')))
 print('RECORDED',name,frames,'frames',flush=True)
 return trace
try:
 for ch in [0,2,3,4]:scenario(f'chapter-{ch+1}-natural',ch,1200)
 for k in [0,1,2,3,4,6,7]:scenario(f'boss-{k}-natural',min(k,6),960,2 if k==7 else 1)
 for coop,diff in [(0,1),(1,1),(1,2)]:scenario(f'ufo-{coop+1}p-diff{diff}',5,1000,1,coop,diff,False)
 h.start(3,1,1,1);L.cn_test_action(23,0);L.cn_test_badge_half();trace=[];start_record('badge-interruption')
 for t in range(700):
  if t==30:L.cn_test_target(1)
  h.run();trace.append(row(t))
  if t in (0,31,100,520):h.capture_path=str(out/f'badge-{t}.png')
 stop_record();(out/'badge-interruption.json').write_text(json.dumps(trace,separators=(',',':')));print('RECORDED badge interruption',flush=True)
 (out/'RUN.json').write_text(json.dumps(dict(version='0.3',baseline_commit='6b1e70e119579345396d0d625a34c339a5611e72',candidate_working_tree=True,video_fps=60,simulation_hz=60,resolution=[960,540],source_resolution=[1920,1080],mutations='Observation-only exports in separate QA build; fixture scene selection and invulnerability for observation, UFO damage tests use actual HP.',windows_runtime_tested=False),indent=2))
finally:
 if rec:stop_record()
 h.close()
