import ctypes as C,sys,struct,json,os
from pathlib import Path
from PIL import Image
root=Path(__file__).resolve().parents[1]
lib=C.CDLL(os.environ.get('CORE_PATH',str(root.parent/'customcore/snes9x-gun-source/libretro/snes9x_ir_gun_libretro.so')))
ENV=C.CFUNCTYPE(C.c_bool,C.c_uint,C.c_void_p);VID=C.CFUNCTYPE(None,C.c_void_p,C.c_uint,C.c_uint,C.c_size_t);AUD=C.CFUNCTYPE(None,C.c_int16,C.c_int16);BATCH=C.CFUNCTYPE(C.c_size_t,C.c_void_p,C.c_size_t);POLL=C.CFUNCTYPE(None);INPUT=C.CFUNCTYPE(C.c_int16,C.c_uint,C.c_uint,C.c_uint,C.c_uint)
class Var(C.Structure):_fields_=[('key',C.c_char_p),('value',C.c_char_p)]
class Game(C.Structure):_fields_=[('path',C.c_char_p),('data',C.c_void_p),('size',C.c_size_t),('meta',C.c_char_p)]
LOG=C.CFUNCTYPE(None,C.c_int,C.c_char_p)
@LOG
def log(level,fmt):pass
pixel=2;frame=None;audio=[];buttons={};gunpos={1:(128,112),2:(160,112)};guntrig={};gunoff={};gunstart={}
@ENV
def env(cmd,ptr):
 global pixel
 if cmd==10:pixel=C.cast(ptr,C.POINTER(C.c_int))[0];return True
 if cmd in (9,31):C.cast(ptr,C.POINTER(C.c_char_p))[0]=str(root/'qa').encode();return True
 if cmd==15:
  v=C.cast(ptr,C.POINTER(Var));v[0].value=None;return False
 if cmd==17:C.cast(ptr,C.POINTER(C.c_bool))[0]=False;return True
 if cmd==27:C.cast(ptr,C.POINTER(C.c_void_p))[0]=C.cast(log,C.c_void_p);return True
 if cmd==18:return True
 if cmd==3:C.cast(ptr,C.POINTER(C.c_bool))[0]=True;return True
 return False
@VID
def video(data,w,h,pitch):
 global frame
 if data:
  buf=C.string_at(data,pitch*h);frame=(w,h,pitch,buf)
@AUD
def aud(l,r):pass
@BATCH
def batch(data,n):
 
 if os.environ.get('CAPTURE_AUDIO'):audio.append(C.string_at(data,n*4))
 return n
@POLL
def poll():pass
@INPUT
def inp(port,device,index,id):
 if device==1:
  if os.environ.get('HYBRID'):
   if id==0:return int(guntrig.get(port+1,False))
   if id==8:return int(gunoff.get(port+1,False))
   if id==3:return int(gunstart.get(port+1,False))
  return int(id in buttons.get(port,set()))
 if device==5 and os.environ.get('HYBRID'):return int(gunpos.get(port+1,(128,112))[id]/(255 if id==0 else 223)*65535-32768)
 if device==4:
  if id==15:return int(gunoff.get(port,False))
  if id==6:return int(gunstart.get(port,False))
  if id==2:return int(guntrig.get(port,False))
  if id in (13,14):return int((gunpos.get(port,(128,112))[id-13]/(255 if id==13 else 223))*65534-32767)
 return 0
lib.retro_set_environment(env);lib.retro_set_video_refresh(video);lib.retro_set_audio_sample(aud);lib.retro_set_audio_sample_batch(batch);lib.retro_set_input_poll(poll);lib.retro_set_input_state(inp)
lib.retro_init();data=Path(sys.argv[1]).read_bytes() if len(sys.argv)>1 else (root/'Cryptid_Nightfall_v0.9.7.sfc').read_bytes();rom=C.create_string_buffer(data);game=Game(b'Cryptid_Nightfall_v0.9.7.sfc',C.cast(rom,C.c_void_p),len(data),None);lib.retro_load_game.argtypes=[C.POINTER(Game)];assert lib.retro_load_game(C.byref(game))
lib.retro_get_memory_data.restype=C.c_void_p;lib.retro_get_memory_size.restype=C.c_size_t
ram=(C.c_ubyte*lib.retro_get_memory_size(2)).from_address(lib.retro_get_memory_data(2));sram=(C.c_ubyte*lib.retro_get_memory_size(0)).from_address(lib.retro_get_memory_data(0))
def run(n=1):
 for _ in range(n):lib.retro_run()
def snap(name):
 w,h,p,b=frame;im=Image.new('RGB',(w,h));pix=[]
 for y in range(h):
  for x in range(w):
   v=int.from_bytes(b[y*p+x*2:y*p+x*2+2],'little');pix.append((((v>>11)&31)*255//31,((v>>5)&63)*255//63,(v&31)*255//31))
 im.putdata(pix);im.save(root/'qa'/f'{os.environ.get("RUN_NAME","")+"_" if os.environ.get("RUN_NAME") else ""}{name}.png')
def tap(id,port=0):buttons[port]={id};run(2);buttons[port]=set();run(3)
if __name__=='__main__':
 run(180);snap('01_menu');tap(3);run(60);snap('02_story');tap(3);run(220);snap('03_combat');print('frames rendered',frame[:2], 'audio bytes',sum(map(len,audio)),'sram',len(sram));
 import wave
 with wave.open(str(root/'qa/audio.wav'),'wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(32040);w.writeframes(b''.join(audio))
