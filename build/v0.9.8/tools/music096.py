"""Original chapter-specific SNES arrangements. Five music channels leave FX headroom."""
from pathlib import Path
import math,random,struct,json
P=Path(__file__).resolve().parents[1]/'assets'
# Keep the already approved effect samples and module-local FX order intact.
ns=dict(__file__=__file__);exec((Path(__file__).with_name('music.py')).read_text().split('mods=')[0],ns,ns)
sample=ns['sample'];fx=ns['fx'];fxnames=ns['fxnames'];readfx=ns['readfx']
def signed(vals):return bytes(max(-127,min(127,round(v)))&255 for v in vals)
rng=random.Random(9606)
waveforms=[
 ('Hollow bass',signed(70*math.sin(2*math.pi*i/128)+18*math.sin(6*math.pi*i/128) for i in range(128)),True),
 ('Glass beacon',signed(54*math.sin(2*math.pi*i/256)+24*math.sin(8*math.pi*i/256)+10*math.sin(14*math.pi*i/256) for i in range(256)),True),
 ('Dusk strings',signed(45*(2*i/128-1)+18*math.sin(2*math.pi*i/128) for i in range(128)),True),
 ('Circuit pulse',signed((50 if i<20 else -22)+12*math.sin(2*math.pi*i/64) for i in range(64)),True),
 ('Low tom',signed(110*math.sin(2*math.pi*(72*i/8363-100*(i/8363)**2))*math.exp(-i/180) for i in range(900)),False),
 ('Dry hat',signed(rng.uniform(-70,70)*math.exp(-i/65) for i in range(350)),False)]
themes=[
 ('forest',[35,31,33,30],5,98,[0,7,10,14,12,7,3,2],3,2),
 ('bridge',[40,36,38,35],4,128,[0,0,7,10,12,10,7,3],4,1),
 ('swamp',[28,29,34,31],6,90,[0,1,7,6,12,10,6,1],2,3),
 ('desert',[31,32,35,30],5,114,[0,1,4,7,8,7,4,1],2,4),
 ('conspiracy',[34,30,33,29],4,120,[0,7,3,10,1,8,5,7],4,3),
 ('chase',[35,38,33,30],3,148,[0,12,7,15,12,19,10,7],4,2),
 ('lab',[28,29,25,27],5,102,[0,1,6,7,12,13,6,3],2,3),
 ('boss',[35,36,32,33],3,138,[0,7,0,10,1,8,3,11],4,3),
 ('finalboss',[28,29,25,27],3,168,[0,0,12,1,0,7,6,3],4,3)]
manifest=[]
for name,roots,speed,tempo,motif,leadinst,padinst in themes:
 localfx=list(fx)
 if name in ['desert','conspiracy','chase','lab']:localfx[4]=readfx('laser')
 voice='wolf' if name=='forest' else 'hiss' if name in ['swamp','desert'] else 'ufo' if name=='chase' else 'alien' if name in ['conspiracy','lab'] else 'growl'
 localfx[3]=readfx(voice)
 current=list(waveforms)
 if name=='finalboss':current[3]=('Overdrive riff',signed(78*math.tanh(3.4*(math.sin(2*math.pi*i/128)+.4*math.sin(6*math.pi*i/128))) for i in range(128)),True)
 # Reduce glass waveform to64 samples so its highest notes stay below DSP pitch cap.
 current[1]=(current[1][0],current[1][1][::4],True)
 samples=[sample(waveforms[0][1],waveforms[0][0],True)]+[sample(d,n,False) for n,d in zip(fxnames,localfx)]+[sample(d,n,loop) for n,d,loop in current[1:]]
 for sm,(sh,sd) in enumerate(samples):
  if sm==0 or sm>=17:struct.pack_into('<I',sh,60,round(len(sd)*523.2511306))
 instruments=[]
 # instrument1 bass sample1; instruments2..6 correspond to extra samples18..22.
 for i,sm in enumerate([1,18,19,20,21,22]):
  ins=bytearray(554);ins[:4]=b'IMPI';ins[24]=128;ins[25]=32;ins[30]=1;ins[32:58]=f'{name} voice {i}'.encode().ljust(26,b'\0')
  for k in range(120):ins[64+k*2]=k;ins[65+k*2]=sm
  instruments.append(ins)
 patterns=[];events=[]
 for patno in range(4):
  pat=bytearray();root=roots[patno]
  def note(ch,n,ins,vol):pat.extend(bytes([0x81+ch,7,max(0,min(119,n)),ins,vol]));events.append((patno,row,ch,n,ins,vol))
  def cut(ch):pat.extend(bytes([0x81+ch,1,254]))
  for row in range(64):
   bar=row//16;sub=row%16;low=root+(0 if bar<2 else (-5 if patno%2 else 2))
   bassstep=4 if name in ['bridge','chase','boss','finalboss'] else 8
   if row%bassstep==0:note(0,low-12+(7 if row%16==12 else 0),1,36 if name=='chase' else 32)
   if row%16==0:note(1,low+7+(12 if bar%2 else 0),padinst,18)
   if row%16==12 and name in ['swamp','lab','forest']:cut(1)
   step=2 if name in ['chase','finalboss'] else 4 if name in ['bridge','boss','conspiracy'] else 8
   if row%step==0:
    m=motif[(row//step+patno*2)%8];note(2,low+12+m+(12 if patno==3 and row>=48 else 0),leadinst,24 if name=='chase' else 22)
   if row%step==step-1:cut(2)
   if name in ['forest','swamp','lab']:
    if row%16==10:note(3,low+24+(1 if name=='lab' else 7),2,12)
    if row%16==14:cut(3)
   elif row%8==4:note(3,low+19+motif[(bar+patno)%8]%5,2,16)
   # One percussion lane alternates tom and hat, preserving two FX voices.
   if row%8==0 or (name in ['chase','boss','finalboss'] and row%16==12):note(4,48 if name!='swamp' else 40,5,30)
   elif row%4==2 and name not in ['swamp','lab']:note(4,60,6,18)
   elif name=='swamp' and row%16==12:note(4,42,5,16)
   pat.append(0)
  patterns.append(bytes(pat))
 orders=bytes([0,1,2,3,255]);h=bytearray(b'IMPM'+('Nightfall '+name+' 096').encode()[:26].ljust(26,b'\0')+bytes([4,16]))
 h+=struct.pack('<8H',len(orders),len(instruments),len(samples),len(patterns),0x214,0x200,5,0)
 h+=bytes([128,48,speed,tempo,128,0])+struct.pack('<HII',0,0,0)+bytes([24,44,32,40,24]+[32]*59)+bytes([32,22,24,18,26]+[0]*59)
 base=192+len(orders)+4*(len(instruments)+len(samples)+len(patterns));ip=[base+i*554 for i in range(len(instruments))];base+=len(instruments)*554
 sp=[base+i*80 for i in range(len(samples))];base+=len(samples)*80;pp=[]
 for pat in patterns:pp.append(base);base+=8+len(pat)
 for sh,d in samples:struct.pack_into('<I',sh,72,base);base+=len(d)
 out=h+orders+struct.pack('<'+str(len(ip)+len(sp)+len(pp))+'I',*ip,*sp,*pp)+b''.join(instruments)+b''.join(sh for sh,d in samples)+b''.join(struct.pack('<HHI',len(pat),64,0)+pat for pat in patterns)+b''.join(d for sh,d in samples)
 (P/(name+'.it')).write_bytes(out);manifest.append(dict(track=name,tempo=tempo,speed=speed,patterns=4,rows=256,instruments=6,sample_bytes=sum(len(d) for sh,d in samples),event_count=len(events),melody=motif))
(P/'music096.json').write_text(json.dumps(manifest,indent=2));print(json.dumps(manifest,indent=2))
