"""Headless libretro host; full frames can be captured without a frontend."""
import ctypes as C
from pathlib import Path
import tempfile,time,json,os
import numpy as np
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
ENV=C.CFUNCTYPE(C.c_bool,C.c_uint,C.c_void_p)
VIDEO=C.CFUNCTYPE(None,C.c_void_p,C.c_uint,C.c_uint,C.c_size_t)
AUD=C.CFUNCTYPE(None,C.c_int16,C.c_int16)
BATCH=C.CFUNCTYPE(C.c_size_t,C.c_void_p,C.c_size_t)
POLL=C.CFUNCTYPE(None)
INPUT=C.CFUNCTYPE(C.c_int16,C.c_uint,C.c_uint,C.c_uint,C.c_uint)
class GameInfo(C.Structure):_fields_=[('path',C.c_char_p),('data',C.c_void_p),('size',C.c_size_t),('meta',C.c_char_p)]

class Host:
 def __init__(self,path=None,content=None):
  self.lib=C.CDLL(str(path or os.environ.get('CN_QA_CORE') or ROOT/'build/cryptid_nightfall_plus_libretro.so'))
  self.axes=[[0,0],[0,0]];self.buttons=[0,0];self.video_count=0;self.audio_frames=0;self.capture_path=None
  self.tmp=tempfile.TemporaryDirectory(prefix='cryptid-plus-qa-',dir='/tmp');self.tmp_b=self.tmp.name.encode();self.keep=[]
  @ENV
  def env(cmd,p):
   if cmd in (9,30,31):C.cast(p,C.POINTER(C.c_char_p))[0]=self.tmp_b;return True
   if cmd==10:return C.cast(p,C.POINTER(C.c_int))[0]==1
   return cmd in (11,18,35)
  @VIDEO
  def video(data,w,h,pitch):
   assert (w,h,pitch)==(1920,1080,7680),(w,h,pitch)
   self.video_count+=1
   if self.capture_path:
    a=np.frombuffer(C.string_at(data,h*pitch),np.uint32).reshape(h,w)
    rgb=np.stack([(a>>16)&255,(a>>8)&255,a&255],2).astype('uint8');Image.fromarray(rgb).save(self.capture_path,compress_level=1);self.capture_path=None
  @AUD
  def audio(a,b):pass
  @BATCH
  def batch(data,n):self.audio_frames+=n;return n
  @POLL
  def poll():pass
  @INPUT
  def inp(port,device,index,key):
   if port>1:return 0
   if device==5 and index==0 and key<2:return self.axes[port][key]
   if device==1:return int(bool(self.buttons[port]&(1<<key)))
   return 0
  for name,cb in [('environment',env),('video_refresh',video),('audio_sample',audio),('audio_sample_batch',batch),('input_poll',poll),('input_state',inp)]:getattr(self.lib,'retro_set_'+name)(cb);self.keep.append(cb)
  self.lib.retro_load_game.argtypes=[C.POINTER(GameInfo)];self.lib.retro_load_game.restype=C.c_bool
  self.lib.cn_test_value.restype=C.c_uint32;self.lib.cn_test_enemy.restype=C.c_int
  self.lib.retro_serialize_size.restype=C.c_size_t
  self.lib.retro_serialize.argtypes=self.lib.retro_unserialize.argtypes=[C.c_void_p,C.c_size_t]
  self.lib.retro_serialize.restype=self.lib.retro_unserialize.restype=C.c_bool
  self.lib.retro_init();self.path_b=str(content or ROOT/'CryptidNightfallPlus.game').encode();info=GameInfo(self.path_b,None,0,None)
  assert self.lib.retro_load_game(C.byref(info)),'load_game failed'
  self.run(1)
 def run(self,n=1):
  for _ in range(n):self.lib.retro_run()
 def get(self,i):return self.lib.cn_test_value(i)
 def aim(self,p,x,y):self.axes[p]=[round(x/255*65535-32768),round(y/223*65535-32768)]
 def tap(self,p=0,key=0):self.buttons[p]|=1<<key;self.run();self.buttons[p]&=~(1<<key);self.run()
 def capture(self,path):self.capture_path=str(path);self.run()
 def start(self,chapter=0,section=0,boss=0,coop=0,diff=1):self.lib.cn_test_start(chapter,section,boss,coop,diff);self.run(2)
 def snapshot(self):
  n=self.lib.retro_serialize_size();b=C.create_string_buffer(n);assert self.lib.retro_serialize(b,n);return b
 def restore(self,b):assert self.lib.retro_unserialize(b,len(b))
 def close(self):self.lib.retro_unload_game();self.lib.retro_deinit();self.tmp.cleanup()

if __name__=='__main__':
 h=Host();print('title',h.get(0),flush=True);h.start();print('field',h.get(0),h.get(1),h.get(4),h.get(23),flush=True)
 h.run(600);print('600 frames',[(h.lib.cn_test_enemy(i,0),h.lib.cn_test_enemy(i,1),h.lib.cn_test_enemy(i,2),h.lib.cn_test_enemy(i,3)) for i in range(4)],flush=True)
 b=h.snapshot();v=h.get(20);h.run(8);h.restore(b);assert h.get(20)==v;print('state roundtrip',len(b),flush=True)
 h.close()
