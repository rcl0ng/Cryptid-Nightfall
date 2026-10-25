import struct,math,random,wave
from pathlib import Path
P=Path(__file__).resolve().parents[1]/'assets'
P.joinpath('audio').mkdir(exist_ok=True)
def sample(data,name,loop):
 h=bytearray(b'IMPS'+bytes(12)+bytes([0,64,17 if loop else 1,48])+name.encode().ljust(26,b'\0')+bytes([1,32]))
 h+=struct.pack('<7I',len(data),0,len(data) if loop else 0,8363,0,0,0)+bytes(4)
 return h,data
r=random.Random(517);SR=8363
tone=bytes(int(75*math.sin(2*math.pi*i/64)+26*math.sin(4*math.pi*i/64)+12*math.sin(6*math.pi*i/64))&255 for i in range(64))
def synth(name,length):
 out=[]
 for i in range(length):
  t=i/SR;u=i/length;n=r.uniform(-1,1);v=0
  if name=='pistol':v=90*n*math.exp(-t*35)+55*math.sin(2*math.pi*110*t)*math.exp(-t*24)
  elif name=='hurt':v=65*math.sin(2*math.pi*(160*t-80*t*t))*(1-u)+25*n*(1-u)
  elif name=='reload':
   for at,amp,f in [(0,70,1700),(.12,80,850),(.30,95,2100)]:
    dt=t-at
    if dt>=0:v+=amp*(.6*n+.4*math.sin(2*math.pi*f*dt))*math.exp(-dt*90)
  elif name=='growl':v=(65*math.sin(2*math.pi*(90*t-35*t*t))+25*math.sin(2*math.pi*310*t)+n*16)*(1-u)**.7
  elif name=='shotgun':v=100*n*math.exp(-t*15)+55*math.sin(2*math.pi*65*t)*math.exp(-t*12)
  elif name=='machinegun':v=95*n*math.exp(-t*65)+42*math.sin(2*math.pi*230*t)*math.exp(-t*60)
  elif name=='rocket':v=50*n*(1-u)+45*math.sin(2*math.pi*(70*t-35*t*t))*(1-u)+45*n*math.exp(-abs(t-.19)*35)
  elif name=='pickup':v=60*math.sin(2*math.pi*(660 if u<.5 else 990)*t)*(1-u)
  elif name=='empty':v=(75*n+30*math.sin(2*math.pi*2200*t))*math.exp(-t*160)
  elif name=='impact':v=(65*n+30*math.sin(2*math.pi*1500*t))*math.exp(-t*60)
  elif name=='bat':v=65*math.sin(2*math.pi*(1700*t-2300*t*t))*(1-u)+15*n*(1-u)
  elif name=='spit':v=75*n*(1-u)*( .5+.5*math.sin(2*math.pi*45*t))+25*math.sin(2*math.pi*180*t)*(1-u)
  out.append(max(-127,min(127,int(v))))
 data=bytes(v&255 for v in out)
 with wave.open(str(P/'audio'/f'{name}.wav'),'wb') as w:w.setnchannels(1);w.setsampwidth(1);w.setframerate(SR);w.writeframes(bytes(v+128 for v in out))
 return data
fxnames=['pistol','hurt','reload','growl','shotgun','machinegun','rocket','pickup','empty','hurt_female','bat','spit']
fxnames += ['explosion','huge','deathroar','splash']
def readfx(name):
 with wave.open(str(P/'audio'/f'{name}.wav'),'rb') as w:return bytes((v-128)&255 for v in w.readframes(w.getnframes()))
fx=[readfx(n) for n in fxnames]
mods=[('forest',[35,35,38,35,31,33,35,30],5,92,8),('bridge',[40,37,40,43,38,35,37,34],4,124,4),('swamp',[28,31,29,28,34,31,26,29],7,86,8),('desert',[31,35,38,33,31,30,35,28],6,104,8),('conspiracy',[34,35,39,34,30,33,35,29],5,112,4),('chase',[35,38,42,40,35,33,38,42],3,150,4),('lab',[28,29,35,31,28,34,30,27],6,94,8),('boss',[35,36,35,41,35,38,34,33],4,136,4),('clear',[40,43,47,52,47,43,40,40],5,112,8),('gameover',[40,37,34,28,28,28,28,28],2,150,4)]
for name,roots,speed,tempo,pulse in mods:
 localfx=list(fx)
 if name in ['desert','conspiracy','chase','lab']:localfx[4]=readfx('laser')
 voice='wolf' if name=='forest' else 'hiss' if name in ['swamp','desert'] else 'ufo' if name=='chase' else 'alien' if name in ['conspiracy','lab'] else 'growl'
 localfx[3]=readfx(voice)
 samples=[sample(tone,'Nightfall pulse',True)]+[sample(d,n,False) for n,d in zip(fxnames,localfx)]
 pat=bytearray()
 for row in range(64):
  root=roots[row//8]
  if row%8==0:
   for ch,n in enumerate([root,root+7,root+12]):pat+=bytes([0x81+ch,3,n,1])
  if row%pulse==2:pat+=bytes([0x84,3,root+19+(3 if row%8==6 else 0),1])
  if name in ['bridge','boss'] and row%4==0:pat+=bytes([0x85,3,root-12,1])
  if name=='swamp' and row%8==6:pat+=bytes([0x84,3,root+13,1])
  pat.append(0)
 if name=='gameover':
  pat=bytearray()
  for row in range(64):
   if row in [0,4,8,12]:
    note=[40,37,34,28][row//4]
    for ch,interval in enumerate([0,3,7]):pat+=bytes([0x81+ch,3,note+interval,1])
   if row==16:
    for ch in range(3):pat+=bytes([0x81+ch,1,254])
   pat.append(0)
 h=bytearray(b'IMPM'+('Nightfall '+name).encode().ljust(26,b'\0')+bytes([4,16]))
 h+=struct.pack('<8H',2,1,len(samples),1,0x214,0x200,5,0)
 h+=bytes([128,48,speed,tempo,128,0])+struct.pack('<HII',0,0,0)+bytes([16,48,32,40,24]+[32]*59)+bytes([30,21,17,14,24,12]+[0]*58)
 ins=bytearray(554);ins[:4]=b'IMPI';ins[24]=128;ins[25]=32;ins[30]=1;ins[32:58]=name.encode().ljust(26,b'\0')
 for i in range(120):ins[64+i*2]=i;ins[65+i*2]=1
 base=192+2+(len(samples)+2)*4;sp=[base+554+i*80 for i in range(len(samples))];pp=sp[-1]+80;dp=pp+8+len(pat)
 for sh,d in samples:struct.pack_into('<I',sh,72,dp);dp+=len(d)
 out=h+bytes([0,255])+struct.pack('<'+str(len(samples)+2)+'I',base,*sp,pp)+ins+b''.join(sh for sh,d in samples)+struct.pack('<HHI',len(pat),64,0)+pat+b''.join(d for sh,d in samples)
 P.joinpath(name+'.it').write_bytes(out)
