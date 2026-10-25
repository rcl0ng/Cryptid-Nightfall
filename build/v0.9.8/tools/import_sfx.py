"""Prepare user-supplied effects; IT conversion performs final BRR encoding.
Usage: python tools/import_sfx.py /path/to/extracted/SFX_raw
The original archives are not required to rebuild the supplied sound bank.
"""
from pathlib import Path
import sys,subprocess,json,wave
import numpy as np
A=Path(__file__).resolve().parents[1]/'assets/audio';A.mkdir(exist_ok=True)
S=Path(sys.argv[1]);SR=8363;report=[]
def decode(filename):
 b=subprocess.check_output(['ffmpeg','-v','error','-i',str(S/filename),'-ac','1','-ar',str(SR),'-f','f32le','-'])
 a=np.frombuffer(b,'<f4').copy();a-=a.mean();peak=np.max(abs(a));nz=np.where(abs(a)>max(.001,peak*.025))[0]
 if len(nz):a=a[max(0,int(nz[0])-12):]
 return a
# Final caps retain the attack and short audible decay, instead of long reverb.
spec=[('pistol','pistol shot.mp3',.23),('hurt','Pain Grunt.flac',.27),('reload','empty gun click.wav',.2),('growl','Angry Wolf.wav',.45),('shotgun','shotgun blast.wav',.3),('machinegun','machine gun burst.wav',.075),('rocket','rocket launcher.wav',.4),('pickup','pickup.wav',.14),('empty','empty gun click.wav',.08),('impact','pickup.wav',.12),('bat','Bat Screech.wav',.32),('spit','Energy Shot.flac',.28),('explosion','Explosion Med.wav',.65),('huge','Alt Explosion.wav',.95),('deathroar','New Monster Death Roar.wav',.75),('splash','Water Splash.flac',.55),('wolf','Angry Wolf.wav',.48),('hiss','Reptile Hiss.wav',.45),('alien','alien voice.wav',.4),('ufo','UFO Hum- Engine Level 6.flac',.35),('laser','laser shot.wav',.25)]
for name,filename,cap in spec:
 a=decode(filename);original=len(a)/SR
 if name=='growl':a=np.interp(np.arange(int(len(a)*1.4))/1.4,np.arange(len(a)),a)
 if name=='reload':
  b=decode('pickup.wav');a=np.concatenate([a[:int(.05*SR)],np.zeros(int(.045*SR)),b[:int(.1*SR)]])
 if name=='huge':a=np.interp(np.arange(int(len(a)*1.35))/1.35,np.arange(len(a)),a)
 a=a[:int(cap*SR)]
 # Drop inaudible tail after the last active 10ms window, keeping 20ms decay.
 block=84;levels=np.array([np.sqrt(np.mean(a[i:i+block]**2)) for i in range(0,len(a),block)])
 nz=np.where(levels>max(.001,float(levels.max())*.035))[0]
 if len(nz):a=a[:min(len(a),(int(nz[-1])+3)*block)]
 a=a/(max(float(np.max(abs(a))),.001))*.83
 fade=min(int(.025*SR),len(a)//4);a[-fade:]*=np.linspace(1,0,fade);a[:min(8,len(a))]*=np.linspace(0,1,min(8,len(a)))
 pcm=np.clip(np.rint(a*127),-127,127).astype(np.int8)
 with wave.open(str(A/(name+'.wav')),'wb') as w:w.setnchannels(1);w.setsampwidth(1);w.setframerate(SR);w.writeframes((pcm.astype(np.int16)+128).astype(np.uint8).tobytes())
 report.append(dict(effect=name,source=filename,seconds=round(len(a)/SR,3),trimmed_from=round(original,3),samples=len(a)))
(A/'sfx-edits.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
