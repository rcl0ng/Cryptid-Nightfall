"""Record uninterrupted diagnostic motion from the actual 1080p QA core.

The silent 960x540 recordings sample every simulation update at 60 Hz. They
are visual-review material, not frontend FPS measurements or a campaign run.
"""
from harness import Host, ROOT
import ctypes as C, json, subprocess
import numpy as np
from PIL import Image, ImageDraw

out=ROOT/'qa/run-v04/visual';out.mkdir(parents=True,exist_ok=True)
h=Host();L=h.lib;L.cn_test_pixels.restype=C.c_void_p
L.cn_test_v02_texture.restype=C.c_char_p
rows=[];tiles=[]
def rgb():
 a=np.frombuffer(C.string_at(L.cn_test_pixels(),1920*1080*4),np.uint32).reshape(1080,1920)[::2,::2]
 return np.stack([(a>>16)&255,(a>>8)&255,a&255],2).astype('uint8')
def setup(ch,sec=0,boss=0):
 h.buttons=[0,0];h.start(ch,sec,boss,1)
 L.cn_test_action(12,0);L.cn_test_action(25,60000);L.cn_test_action(23,0)
 L.cn_test_v04_clear_props();L.cn_test_camera(0)
def record(name,n,step=None):
 proc=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','960x540','-r','60','-i','-','-an','-c:v','libx264','-preset','ultrafast','-crf','24','-pix_fmt','yuv420p',str(out/(name+'.mp4'))],stdin=subprocess.PIPE)
 keys=set()
 for t in range(n):
  if step:step(t)
  h.run();a=rgb();proc.stdin.write(a.tobytes())
  keys.add((L.cn_test_body(0,5),L.cn_test_body(4,5)))
  if t in (0,n//4,n//2,n*3//4,n-1):
   im=Image.fromarray(a);im.save(out/f'{name}-{t}.png')
   tile=im.resize((384,216));d=ImageDraw.Draw(tile);d.rectangle((0,0,384,19),fill='#071019');d.text((5,3),f'{name} / update {t}',fill='white');tiles.append(tile)
 proc.stdin.close();assert proc.wait()==0,name
 probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=nb_frames,r_frame_rate','-of','json',str(out/(name+'.mp4'))]))['streams'][0]
 assert int(probe['nb_frames'])==n and probe['r_frame_rate']=='60/1',probe
 row=dict(clip=name,updates=n,video=probe,rendered_key_pairs=len(keys));rows.append(row);print(row,flush=True)
try:
 for ch,sec in [(1,1),(2,0),(2,1),(4,1)]:
  setup(ch,sec);L.cn_test_single_enemy(6)
  record(f'recovery-{ch+1}-{sec+1}',360,lambda t:L.cn_test_v04_attack() if t==30 else L.cn_test_v04_flash() if t==230 else None)
 for direction in (0,1):
  setup(0);L.cn_test_v02_motion(direction,4);record(f'wolf-direction-{direction}',144)
 for k in range(8):
  setup(min(k,6),1,2 if k==7 else 1);L.cn_test_v04_intro()
  record(f'boss-{k}-intro',180)
  setup(min(k,6),1,2 if k==7 else 1);L.cn_test_target(2)
  record(f'boss-{k}-breathing',120)
 setup(5,1,1);L.cn_test_action(16,0);L.cn_test_badge_half();L.cn_test_action(11,0)
 def badge(t):
  if t==3:
   x,y,w,ht=[L.cn_test_body(18,f) for f in (1,2,3,4)];h.aim(0,round((x+w/2)*2/15),round((y+ht/2)*28/135));h.buttons[0]=1
  if t==4:h.buttons[0]=0
 record('ufo-sweep-live-badge',120,badge)
 setup(5,1,1);L.cn_test_v04_entrance(0)
 record('entrance-continuous',600)
 sheet=Image.new('RGB',(384*5,216*((len(tiles)+4)//5)), '#071019')
 for i,tile in enumerate(tiles):sheet.paste(tile,((i%5)*384,(i//5)*216))
 sheet.save(out/'contact-sheet.jpg',quality=85)
 (out/'audit.json').write_text(json.dumps(dict(resolution=[960,540],capture_hz=60,silent=True,diagnostic_fixtures=True,scenarios=rows),indent=2))
finally:h.close()
