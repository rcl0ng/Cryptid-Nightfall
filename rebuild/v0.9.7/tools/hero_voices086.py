"""Prepare the supplied CC0 hero hurt clips for native BRR conversion."""
from pathlib import Path
import subprocess,numpy as np,wave,json,hashlib
A=Path(__file__).resolve().parents[1]/'assets/audio';S=Path(__file__).resolve().parents[2]/'upload';report=[]
for name,filename,cap in [('hurt','male oof.flac',.28),('hurt_female','female oof.wav',.46)]:
 source=S/filename;b=subprocess.check_output(['ffmpeg','-v','error','-i',str(source),'-ac','1','-ar','8363','-f','f32le','-']);a=np.frombuffer(b,'<f4').copy();duration=len(a)/8363;a-=a.mean();peak=float(np.max(abs(a)));nz=np.where(abs(a)>max(.001,peak*.025))[0]
 if len(nz):a=a[max(0,int(nz[0])-16):min(len(a),int(nz[-1])+84)]
 a=a[:int(cap*8363)];a*=.83/max(.001,float(np.max(abs(a))));fade=min(100,len(a)//8);a[-fade:]*=np.linspace(1,0,fade);a[:8]*=np.linspace(0,1,8);pcm=np.clip(np.rint(a*127),-127,127).astype(np.int16)+128
 with wave.open(str(A/(name+'.wav')),'wb') as w:w.setnchannels(1);w.setsampwidth(1);w.setframerate(8363);w.writeframes(pcm.astype(np.uint8).tobytes())
 report.append(dict(effect=name,source=filename,source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),seconds=len(a)/8363,source_seconds=duration))
(A/'hero-voice-edits086.json').write_text(json.dumps(report,indent=2));print(json.dumps(report))
