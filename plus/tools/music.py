"""Re-orchestrate the original Nightfall themes with full-resolution samples.

FluidR3 GM is used offline, through FluidSynth. Runtime music is ordinary
48 kHz stereo Vorbis, so neither synthesizer nor soundfont is shipped/needed.
Original roots, melodic intervals, tempo, row timing and phrase order are kept.
"""
from pathlib import Path
import ctypes as C,math,json,wave,subprocess,hashlib,argparse
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/music';OUT.mkdir(exist_ok=True)
THEMES=[
 ('forest',[35,31,33,30],5,98,[0,7,10,14,12,7,3,2],3,2),
 ('bridge',[40,36,38,35],4,128,[0,0,7,10,12,10,7,3],4,1),
 ('swamp',[28,29,34,31],6,90,[0,1,7,6,12,10,6,1],2,3),
 ('desert',[31,32,35,30],5,114,[0,1,4,7,8,7,4,1],2,4),
 ('conspiracy',[34,30,33,29],4,120,[0,7,3,10,1,8,5,7],4,3),
 ('chase',[35,38,33,30],3,148,[0,12,7,15,12,19,10,7],4,2),
 ('lab',[28,29,25,27],5,102,[0,1,6,7,12,13,6,3],2,3),
 ('boss',[35,36,32,33],3,138,[0,7,0,10,1,8,3,11],4,3),
 ('clear',[40,43,47,52],5,112,[0,4,7,12,7,4,0,7],3,2),
 ('gameover',[40,37,34,28],5,95,[0,3,7,0,0,0,0,0],2,3),
 ('finalboss',[28,29,25,27],3,168,[0,0,12,1,0,7,6,3],4,3)]
SR=48000

def setup():
 libroot=Path('/workspace/toolchains/audio/usr/lib/x86_64-linux-gnu')
 C.CDLL(str(libroot/'libinstpatch-1.0.so.2'),mode=C.RTLD_GLOBAL)
 lib=C.CDLL(str(libroot/'libfluidsynth.so.3'))
 declarations={
 'new_fluid_settings':(C.c_void_p,[]),'delete_fluid_settings':(None,[C.c_void_p]),
 'fluid_settings_setnum':(C.c_int,[C.c_void_p,C.c_char_p,C.c_double]),'fluid_settings_setint':(C.c_int,[C.c_void_p,C.c_char_p,C.c_int]),
 'new_fluid_synth':(C.c_void_p,[C.c_void_p]),'delete_fluid_synth':(None,[C.c_void_p]),
 'fluid_synth_sfload':(C.c_int,[C.c_void_p,C.c_char_p,C.c_int]),
 'fluid_synth_program_change':(C.c_int,[C.c_void_p,C.c_int,C.c_int]),'fluid_synth_cc':(C.c_int,[C.c_void_p,C.c_int,C.c_int,C.c_int]),
 'fluid_synth_noteon':(C.c_int,[C.c_void_p,C.c_int,C.c_int,C.c_int]),'fluid_synth_noteoff':(C.c_int,[C.c_void_p,C.c_int,C.c_int]),
 'fluid_synth_write_float':(C.c_int,[C.c_void_p,C.c_int,C.c_void_p,C.c_int,C.c_int,C.c_void_p,C.c_int,C.c_int]),
 }
 for n,(r,a) in declarations.items():f=getattr(lib,n);f.restype=r;f.argtypes=a
 return lib

def write_ogg(name,pcm):
 data=np.clip(pcm,-1,1);wav=ROOT/'build'/f'{name}.wav'
 with wave.open(str(wav),'wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((data*32767).astype('<i2').tobytes())
 subprocess.run(['ffmpeg','-v','error','-y','-i',str(wav),'-c:a','libvorbis','-q:a','6',str(OUT/f'{name}.ogg')],check=True)
 return wav

def render(lib,theme):
 name,roots,speed,tempo,motif,_,_=theme
 settings=lib.new_fluid_settings();lib.fluid_settings_setnum(settings,b'synth.sample-rate',SR);lib.fluid_settings_setnum(settings,b'synth.gain',.62)
 lib.fluid_settings_setint(settings,b'synth.chorus.active',0);lib.fluid_settings_setint(settings,b'synth.reverb.active',1);lib.fluid_settings_setnum(settings,b'synth.reverb.room-size',.68);lib.fluid_settings_setnum(settings,b'synth.reverb.level',.22)
 synth=lib.new_fluid_synth(settings);sf=Path('/workspace/toolchains/audio/usr/share/sounds/sf2/FluidR3_GM.sf2');assert lib.fluid_synth_sfload(synth,str(sf).encode(),1)>=0
 lead={'forest':8,'bridge':11,'swamp':71,'desert':12,'conspiracy':8,'chase':30,'lab':8,'boss':48,'finalboss':30,'clear':0,'gameover':0}[name]
 programs=[33,48,lead,14,52,0,89,48]
 for ch,prog in enumerate(programs):
  lib.fluid_synth_program_change(synth,ch,prog);lib.fluid_synth_cc(synth,ch,10,[46,88,64,27,96,38,83,64][ch]);lib.fluid_synth_cc(synth,ch,7,[90,56,85,38,34,40,25,48][ch])
 lib.fluid_synth_cc(synth,9,7,65)
 row_sec=2.5/tempo*speed;length=round(256*row_sec*SR);events=[]
 def note(row,ch,n,velocity,duration):
  t=round(row*row_sec*SR);nn=max(0,min(127,n+12));events.append((t,1,ch,nn,velocity));events.append((round(t+duration*row_sec*SR),0,ch,nn,0))
 for cycle in range(2):
  for pat in range(4):
   root=roots[pat]
   for r in range(64):
    row=cycle*256+pat*64+r;bar=r//16;low=root+(0 if bar<2 else (-5 if pat%2 else 2))
    bs=4 if name in ['bridge','chase','boss','finalboss'] else 8
    if r%bs==0:note(row,0,low-12+(7 if r%16==12 else 0),79 if name=='chase' else 71,bs*.88)
    if r%16==0:
     note(row,1,low+7+(12 if bar%2 else 0),54,13.8)
     note(row,4,low+10,32,15)
     if name not in ['chase','finalboss']:note(row,5,low+12,36,9)
    step=2 if name in ['chase','finalboss'] else 4 if name in ['bridge','boss','conspiracy'] else 8
    if r%step==0:
     m=motif[(r//step+pat*2)%8];nn=low+12+m+(12 if pat==3 and r>=48 else 0);note(row,2,nn,70 if name!='swamp' else 60,step*.78)
    if name in ['forest','swamp','lab'] and r%16==10:note(row,3,low+24+(1 if name=='lab' else 7),38,3.2)
    elif name not in ['forest','swamp','lab'] and r%8==4:note(row,3,low+19+motif[(bar+pat)%8]%5,39,3)
    # Additional quiet voicing and live-kit accents enrich the same phrases.
    if r%32==0:note(row,6,low+19,28,26)
    if r%8==0 or (name in ['chase','boss','finalboss'] and r%16==12):note(row,9,36-12,83,.6)
    if name not in ['swamp','lab','gameover'] and r%8==4:note(row,9,38-12,60,.6)
    if r%4==2 and name not in ['swamp','lab','gameover']:note(row,9,42-12,37,.3)
    if name=='swamp' and r%16==12:note(row,9,43-12,48,1)
    if name in ['chase','finalboss'] and r%2==1:note(row,9,42-12,24,.25)
 events.sort();result=np.zeros((length*2,2),np.float32);left=np.empty(4096,np.float32);right=np.empty(4096,np.float32);position=0
 def samples(end):
  nonlocal position
  while position<end:
   n=min(4096,end-position);lib.fluid_synth_write_float(synth,n,left.ctypes.data,0,1,right.ctypes.data,0,1);result[position:position+n,0]=left[:n];result[position:position+n,1]=right[:n];position+=n
 for at,on,ch,nn,v in events:
  if at>=len(result):break
  samples(at)
  if on:lib.fluid_synth_noteon(synth,ch,nn,v)
  else:lib.fluid_synth_noteoff(synth,ch,nn)
 samples(len(result));pcm=result[length:];peak=float(np.max(abs(pcm)));pcm*=.78/max(peak,.01)
 if name=='gameover':pcm*=np.linspace(1,0,len(pcm),dtype=np.float32)[:,None]
 wav=write_ogg(name,pcm);lib.delete_fluid_synth(synth);lib.delete_fluid_settings(settings)
 return dict(track=name,sample_rate=SR,channels=2,seconds=len(pcm)/SR,roots=roots,melody=motif,tempo=tempo,speed=speed,instruments=programs,loop=name!='gameover',source='Original Nightfall themes; new FluidR3 GM orchestration',sha256=hashlib.sha256((OUT/f'{name}.ogg').read_bytes()).hexdigest())

def effects():
 rng=np.random.default_rng(10001)
 names=['pistol','hurt','reload','growl','shotgun','machinegun','rocket','pickup','empty','hurt-female','bat','spit','explosion','huge','deathroar','splash','laser','ufo']
 for i,name in enumerate(names):
  duration=[.30,.55,.42,.85,.50,.17,.85,.45,.08,.52,.35,.35,1.15,1.4,1.0,.75,.28,.38][i];t=np.arange(round(duration*SR))/SR;noise=rng.normal(0,1,len(t));low=np.convolve(noise,np.ones(32)/32,'same');v=np.zeros(len(t))
  if name in ['pistol','shotgun','machinegun','explosion','huge','rocket']:
   decay={'pistol':24,'shotgun':12,'machinegun':50,'explosion':4,'huge':3,'rocket':5}[name];f={'pistol':102,'shotgun':70,'machinegun':165,'explosion':45,'huge':32,'rocket':58}[name]
   v=(.5*noise+.8*low+np.sin(2*np.pi*f*t*np.exp(-t*.6))*.6)*np.exp(-t*decay)
   v+=np.sin(2*np.pi*(2400*t-800*t*t))*.18*np.exp(-t*130)
  elif name=='reload':
   for at,amp,f in [(0,.8,1800),(.16,.6,980),(.31,1,2600)]:
    dt=np.maximum(t-at,0);v+=(noise*.35+np.sin(2*np.pi*f*dt)*.3)*np.exp(-dt*120)*(t>=at)*amp
  elif name=='pickup':v=(np.sin(2*np.pi*660*t)+.5*np.sin(2*np.pi*990*t)+.2*np.sin(2*np.pi*1320*t))*np.exp(-t*9)
  elif name=='empty':v=(noise*.8+np.sin(2*np.pi*2300*t)*.5)*np.exp(-t*160)
  elif name=='laser':v=(np.sin(2*np.pi*(1600*t-1900*t*t))+.25*np.sin(2*np.pi*3200*t))*np.exp(-t*18)
  elif name=='ufo':v=(np.sin(2*np.pi*(340*t+140*t*t))+.6*np.sin(2*np.pi*(680*t+300*t*t))+.4*low)*np.exp(-t*10)
  elif name in ['hurt','hurt-female','growl','deathroar']:
   f=200 if name=='hurt-female' else 125 if name=='hurt' else 65;phase=2*np.pi*(f*t-f*.24*t*t);v=np.tanh(2.3*np.sin(phase))*.5+.25*np.sin(phase*3)+low*.5;v*=np.sin(np.pi*np.minimum(t/duration,1))**.4*(1-t/duration)
  elif name=='bat':v=np.sin(2*np.pi*(2100*t-2400*t*t))*(1-t/duration)+noise*.12*np.exp(-t*6)
  elif name=='spit':v=(noise*.5+low)*(1-t/duration)*(.4+.6*np.sin(2*np.pi*42*t)**2)
  elif name=='splash':v=(low*2+noise*.12)*np.exp(-t*5)*(1+.3*np.sin(2*np.pi*25*t))
  v=np.tanh(v*1.4);v*=.80/max(float(np.max(abs(v))),.001);v[:min(96,len(v))]*=np.linspace(0,1,min(96,len(v)));v[-min(192,len(v)):]*=np.linspace(1,0,min(192,len(v)))
  stereo=np.stack([v,np.roll(v,8)*.95],1).astype(np.float32);write_ogg('sfx-'+name,stereo)
 return names

if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--only',nargs='*');a=ap.parse_args();lib=setup();report=[]
 for theme in THEMES:
  if not a.only or theme[0] in a.only:
   item=render(lib,theme);report.append(item);print('Orchestrated',item['track'],round(item['seconds'],2),'seconds',flush=True)
 names=effects();original=__import__('original_weapon_sfx').restore();names=[r['effect'].replace('_','-') for r in original];(OUT/'manifest.json').write_text(json.dumps(dict(themes=report,effects=names,soundfont='FluidR3 GM',sample_rate=48000,channels=2),indent=2))
