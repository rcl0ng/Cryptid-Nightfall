"""Native indexed-art repair: full-height ground and legible outlined rewards."""
from native_codec import *
from convert_art import packed
from PIL import ImageFilter
import struct
R=A/'reference086';R.mkdir(exist_ok=True)
def original(n):
 p=R/n
 if not p.exists():p.write_bytes((A/n).read_bytes())
 return p.read_bytes()
def pack(im):return bytes(packed(im))
def outline(im):
 a=np.asarray(im);mask=Image.fromarray((a>0).astype('uint8')*255).filter(ImageFilter.MaxFilter(3));b=np.where(np.asarray(mask)>0,1,0).astype('uint8');b[a>0]=a[a>0];return Image.fromarray(b,'P')
weapons=[]
for n in range(5):
 im=Image.new('P',(16,16));d=ImageDraw.Draw(im)
 if n==0:
  d.rectangle((3,5,12,7),fill=8);d.line((3,5,12,5),fill=10);d.polygon([(4,8),(8,8),(7,12),(3,12)],fill=11);d.rectangle((10,7,12,8),fill=5)
 if n==1:
  d.line((2,6,13,6),fill=8,width=2);d.polygon([(2,6),(5,7),(4,10),(1,10)],fill=11);d.rectangle((8,8,12,9),fill=12);d.line((6,5,12,5),fill=10)
 if n==2:
  d.polygon([(1,5),(4,6),(4,9),(1,9)],fill=11);d.rectangle((4,5,10,8),fill=8);d.line((9,6,14,6),fill=10);d.rectangle((7,3,9,4),fill=5);d.polygon([(8,8),(11,8),(10,13),(7,12)],fill=11);d.line((9,9,9,11),fill=10);d.line((5,9,5,11),fill=8)
 if n==3:
  d.rectangle((2,4,12,9),fill=7);d.ellipse((11,4,14,9),fill=14);d.rectangle((5,10,7,12),fill=11);d.line((3,5,10,5),fill=10);d.rectangle((2,6,4,8),fill=3)
 if n==4:
  d.rectangle((2,5,11,9),fill=7);d.rectangle((5,6,10,8),fill=15);d.line((6,6,9,6),fill=1);d.rectangle((11,6,14,8),fill=14);d.polygon([(4,9),(7,9),(6,12),(3,12)],fill=11)
 weapons.append(outline(im))
(A/'hudWeapons.pic').write_bytes(b''.join(pack(im) for im in weapons[:4]))
badge=Image.new('P',(24,24));d=ImageDraw.Draw(badge)
d.polygon([(4,1),(19,1),(22,6),(21,15),(17,20),(12,23),(6,20),(2,15),(1,6)],fill=1)
d.polygon([(5,3),(18,3),(20,7),(19,14),(16,18),(12,21),(7,18),(4,14),(3,7)],fill=4)
d.polygon([(7,5),(16,5),(18,8),(17,14),(12,18),(6,14),(5,8)],fill=5)
d.polygon([(12,6),(14,10),(18,10),(15,13),(16,17),(12,15),(8,17),(9,13),(6,10),(10,10)],fill=4);d.point((12,11),fill=1)
health=Image.new('P',(16,16));d=ImageDraw.Draw(health);d.rectangle((3,4,12,12),fill=7);d.rectangle((6,2,9,3),fill=8);d.rectangle((7,6,8,11),fill=3);d.rectangle((5,8,10,9),fill=3);health=outline(health)
credit=Image.new('P',(16,16));d=ImageDraw.Draw(credit);d.ellipse((3,2,12,13),fill=4);d.ellipse((5,4,10,11),fill=12);d.line((8,5,8,10),fill=1);d.line((6,8,10,8),fill=1);credit=outline(credit)
(A/'rewardTiles.pic').write_bytes(pack(badge)+pack(health)+pack(credit)+pack(weapons[4]))
for w in range(3):
 im=Image.new('P',(128,32))
 for j,img in enumerate([badge,weapons[4 if w==0 else w+1],health,credit]):im.paste(img.resize((32,32),Image.Resampling.NEAREST),(j*32,0))
 (A/f'roadRewards{w}.pic').write_bytes(pack(im))
pal=bytearray(original('ui.pal'));pal[2:4]=struct.pack('<H',32767);(A/'ui.pal').write_bytes(pal)
raw=original('fieldIcons.pic');icons=Image.fromarray(unpack(raw,128,32),'P')
def colors(p):return np.array([[(v&31)*8,((v>>5)&31)*8,((v>>10)&31)*8] for v in [int.from_bytes(p[i*2:i*2+2],'little') for i in range(16)]])
uc,oc=colors(pal),colors((A/'sprites.pal').read_bytes()[96:128]);remap=np.array([0]+[min(range(1,16),key=lambda j:int(((uc[i]-oc[j])**2).sum())) for i in range(1,16)],np.uint8)
for n,img in [(7,badge.resize((16,16),Image.Resampling.NEAREST)),(8,weapons[4]),(9,weapons[2]),(10,weapons[3]),(13,credit),(15,health)]:icons.paste(Image.fromarray(remap[np.array(img)],'P'),(n%8*16,n//8*16))
for n,size in enumerate([4,10,16]):
 im=Image.new('P',(16,16));d=ImageDraw.Draw(im);m=(16-size)//2;d.ellipse((m,m,m+size-1,m+size-1),fill=3,outline=1)
 if size>5:d.ellipse((m+2,m+2,m+size-3,m+size-3),fill=4);d.point((7,6),fill=1)
 icons.paste(im,(n*16,0))
(A/'fieldIcons.pic').write_bytes(pack(icons));(A/'bossIcons.pic').write_bytes(pack(icons))
# Replace the baked-in 32px black bottom-HUD band with matching ground.
for ch in range(7):
 for sec in range(2):
  n=(ch if not sec else 12+ch) if ch<3 else 20+(ch-3)*2+sec;k=ch+sec*3 if ch<3 else 6+(ch-3)*2+sec
  for filename in [f'scene{n}.pic',f'route{k}.pic']:
   b=bytearray(original(filename))
   for x in range(32):b[x*896+768:x*896+896]=b[x*896+640:x*896+768]
   (A/filename).write_bytes(b)
  p=bytearray(original(f'scene{n}.pal'));p[192:224]=p[160:192];(A/f'scene{n}.pal').write_bytes(p)
# Extend the highway road to the bottom scanline, retaining the 96px sky split.
(A/'roadMode.bin').write_bytes(bytes([96,1,127,7,1,7,0]))
for label,factor,step in [('roadPX',512,.025),('roadPY',4096,.05)]:
 vals=[int(factor/(1+j*step)) for j in range(128)];data=bytearray([96,0,1,255])
 for v in vals[:127]:data+=struct.pack('<H',v)
 data+=bytes([1])+struct.pack('<H',vals[-1])+bytes([0]);(A/(label+'.bin')).write_bytes(data)
# Twelve smoothly spaced scales, split into two LoROM-safe six-frame banks.
for k in range(18):
 raw=(A/f'actor{k}.pic').read_bytes()[15*2048:16*2048];strip=unpack(raw,128,32);a=np.concatenate([strip[:,:64],strip[:,64:]],axis=0);ys,xs=np.where(a>0);body=Image.fromarray(a[ys.min():ys.max()+1,xs.min():xs.max()+1],'P');wide=(A/'growWide.bin').read_bytes()[k];cw,ch=(96,64) if wide else (64,96);pics=[];masks=[]
 for f in range(12):
  scale=.43+.57*f/11;ratio=min(cw/body.width,ch/body.height)*scale;w=max(1,int(body.width*ratio));h=max(1,int(body.height*ratio));im=Image.new('P',(cw,ch));im.paste(body.resize((w,h),Image.Resampling.NEAREST),((cw-w)//2,ch-h));a=np.array(im);masks.append(np.packbits(a>0,axis=1).tobytes());native=Image.new('P',(128,64) if wide else (64,128));native.paste(im,(0,0));pics.append(pack(native))
 (A/f'grow{k}.pic').write_bytes(b''.join(pics[:6]));(A/f'growB{k}.pic').write_bytes(b''.join(pics[6:]));(A/f'growmask{k}.bin').write_bytes(b''.join(masks[:6]));(A/f'growmaskB{k}.bin').write_bytes(b''.join(masks[6:]))
# Bounds of visible ink for centering the six growth poses on a target.
bounds=bytearray()
for k in range(18):
 raw=(A/f'growmask{k}.bin').read_bytes()+(A/f'growmaskB{k}.bin').read_bytes();wide=(A/'growWide.bin').read_bytes()[k];w,h=(96,64) if wide else (64,96)
 for f in range(12):
  a=np.unpackbits(np.frombuffer(raw[f*768:(f+1)*768],np.uint8)).reshape(h,w);ys,xs=np.where(a);bounds.extend([int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())])
(A/'growBounds.bin').write_bytes(bounds)
# Small inspection sheet for the native pickup silhouettes.
sheet=Image.new('RGB',(192,64),(16,24,28));imgs=weapons+[badge,health,credit]
for i,im in enumerate(imgs):sheet.paste(rgb(np.array(im),pal).resize((im.width*2,im.height*2),Image.Resampling.NEAREST),((i%4)*48,(i//4)*32))
sheet.save(A/'pickups-v086.png');print('Full-height backgrounds and outlined native pickup art prepared')

raw=(A/"grow0.pic").read_bytes()
for i,n in enumerate("abc"):(A/f"grow0{n}.pic").write_bytes(raw[i*8192:(i+1)*8192])
