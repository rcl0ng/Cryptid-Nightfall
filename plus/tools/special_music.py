"""Requested Blackwood ambience and dedicated Vesperoth metal arrangement."""
from pathlib import Path
import ctypes as C,json,math,hashlib
import numpy as np
import music
ROOT=Path(__file__).resolve().parents[1];SR=48000

def render(name,tempo,bars,programs,compose,reverb):
 lib=music.setup();settings=lib.new_fluid_settings();lib.fluid_settings_setnum(settings,b'synth.sample-rate',SR);lib.fluid_settings_setnum(settings,b'synth.gain',.7);lib.fluid_settings_setnum(settings,b'synth.reverb.level',reverb);lib.fluid_settings_setnum(settings,b'synth.reverb.room-size',.82);lib.fluid_settings_setint(settings,b'synth.chorus.active',0)
 synth=lib.new_fluid_synth(settings);assert lib.fluid_synth_sfload(synth,b'/workspace/toolchains/audio/usr/share/sounds/sf2/FluidR3_GM.sf2',1)>=0
 for ch,(program,pan,volume) in enumerate(programs):lib.fluid_synth_program_change(synth,ch,program);lib.fluid_synth_cc(synth,ch,10,pan);lib.fluid_synth_cc(synth,ch,7,volume)
 lib.fluid_synth_cc(synth,9,7,92)
 rowsec=60/tempo/4;rows=bars*16;length=round(rows*rowsec*SR);events=[]
 def note(row,ch,pitch,velocity,duration):
  start=round(row*rowsec*SR);end=round((row+duration)*rowsec*SR);events.extend([(start,1,ch,pitch,velocity),(end,0,ch,pitch,0)])
 for cycle in range(2):compose(note,cycle*rows,rows)
 events.sort();pcm=np.zeros((length*2,2),np.float32);left=np.empty(4096,np.float32);right=np.empty(4096,np.float32);position=0
 def advance(end):
  nonlocal position
  while position<end:
   n=min(4096,end-position);lib.fluid_synth_write_float(synth,n,left.ctypes.data,0,1,right.ctypes.data,0,1);pcm[position:position+n,0]=left[:n];pcm[position:position+n,1]=right[:n];position+=n
 for at,on,ch,n,v in events:
  if at>=len(pcm):break
  advance(at)
  if on:lib.fluid_synth_noteon(synth,ch,n,v)
  else:lib.fluid_synth_noteoff(synth,ch,n)
 advance(len(pcm));pcm=pcm[length:];pcm*=.8/max(float(abs(pcm).max()),.001);music.write_ogg(name,pcm);lib.delete_fluid_synth(synth);lib.delete_fluid_settings(settings)
 return dict(track=name,tempo=tempo,seconds=len(pcm)/SR,channels=2,sample_rate=SR,programs=programs,sha256=hashlib.sha256((ROOT/'assets/music'/f'{name}.ogg').read_bytes()).hexdigest())

def forest(note,offset,rows):
 roots=[47,43,45,42];motif=[0,7,10,14,12,7,3,2]
 for bar in range(rows//16):
  row=offset+bar*16;root=roots[(bar//4)%4]
  if bar%2==0:
   note(row,0,root-12,40,31);note(row,1,root+7,35,29);note(row,4,root+3,24,27)
  if bar%4==0:note(row+3,2,root+19,22,35)
  # Spacious quotes of the original forest melody, allowed to decay in air.
  if bar%2==1:
   for i in range(2):note(row+2+i*7,3,root+12+motif[((bar//2)*2+i)%8],42 if i==0 else 30,7)
  if bar%4==3:note(row+11,5,root+31,27,5)
  if bar%8==6:note(row+8,9,43,24,2)
  if bar%8==7:note(row+13,1,root+13,20,10)

def vesperoth(note,offset,rows):
 roots=[35,36,32,34];riff=[0,0,0,1,0,7,6,0,0,0,12,1,0,7,6,3]
 for row in range(rows):
  bar=row//16;beat=row%16;root=roots[(bar//4)%4];at=offset+row
  if beat in [0,2,3,6,8,10,11,14] or (bar%4==3 and beat in [12,13,15]):
   pitch=root+riff[beat];note(at,0,pitch,92 if beat%4==0 else 77,.62);note(at+.06,1,pitch+7,75,.63);note(at,2,root-12+(12 if beat==14 else 0),91,.78)
  if beat in [0,1,6,8,9,14,15]:note(at,9,36,104 if beat%8==0 else 88,.6)
  if beat in [4,12]:note(at,9,38,102,.7)
  if beat%2==0:note(at,9,42 if beat!=14 else 46,53,.4)
  if beat==0 and bar%4==0:note(at,9,49,66,3)
  if beat==0:
   note(at,3,root+24+(6 if bar%4==3 else 7),37,13)
   note(at,4,root+15,25,14)
  if bar%4==2 and beat in [2,6,10,14]:note(at,5,root+36+[0,1,6,7][beat//4],49,1.7)
  if bar%8==7 and beat in [12,13,14,15]:note(at,9,[45,43,41,36][beat-12],90,.5)

if __name__=='__main__':
 result=[]
 result.append(render('forest',72,16,[(43,64,57),(48,94,48),(89,30,34),(8,70,66),(52,98,31),(14,25,36)],forest,.45));print('Rendered eerie open Blackwood theme',flush=True)
 result.append(render('vesperoth',184,32,[(30,19,100),(30,108,92),(34,64,95),(44,88,45),(52,34,32),(29,76,60)],vesperoth,.18));print('Rendered dedicated Vesperoth metal arrangement',flush=True)
 (ROOT/'assets/music/special-arrangements.json').write_text(json.dumps(result,indent=2))
