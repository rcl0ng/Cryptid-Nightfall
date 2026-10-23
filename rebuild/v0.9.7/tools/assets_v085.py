"""Native tile layouts, coherent poses, buffered growth, HUD and reward art."""
from pathlib import Path
import sys,struct
import numpy as np
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from native_codec import unpack,rgb
from convert_art import packed
A=Path(__file__).resolve().parents[1]/'assets';BASE=A/'reference085'
def pack(a):return bytes(packed(Image.fromarray(np.asarray(a,dtype=np.uint8),'P')))
def drawsave(im,name): (A/name).write_bytes(bytes(packed(im)))
# Existing enemies have mismatched imported attack poses. Derive attacks from
# the SAME native design as their walking frames, retaining palette and anatomy.
wide=[];allbounds=bytearray()
for k in range(18):
 raw=(BASE/f'actor{k}.pic').read_bytes();out=[]
 for size in range(2):
  frames=[unpack(raw[(size*8+f)*2048:(size*8+f+1)*2048],64,64) for f in range(6)]
  base=frames[0];yy,xx=np.where(base>0);x0,x1,y0,y1=xx.min(),xx.max()+1,yy.min(),yy.max()+1
  # Anticipation crouch and committed forward attack are different poses.
  for f in range(2):
   canvas=Image.new('P',(64,64));body=Image.fromarray(base[y0:y1,x0:x1],'P')
   h=max(8,body.height-(3 if f==0 else -1));w=min(60,body.width+(2 if f else 0))
   body=body.resize((w,h),Image.Resampling.NEAREST);canvas.paste(body,(max(0,min(64-w,x0+(2 if f else 0))),max(0,60-h)))
   frames.append(np.array(canvas))
  for a in frames:
   flat=np.concatenate([a[:32],a[32:]],axis=1);out.append(pack(flat));yy,xx=np.where(a>0);allbounds.extend([int(xx.min()),int(yy.min()),int(xx.max()),int(yy.max())])
 (A/f'actor{k}.pic').write_bytes(b''.join(out))
 (A/f'mask{k}.bin').write_bytes(b''.join(np.packbits(np.concatenate([unpack(b,128,32)[:,:64],unpack(b,128,32)[:,64:]],axis=0)>0,axis=1).tobytes() for b in out))
 flat=unpack(out[15],128,32);body=np.concatenate([flat[:,:64],flat[:,64:]],axis=0);yy,xx=np.where(body>0);body=Image.fromarray(body[yy.min():yy.max()+1,xx.min():xx.max()+1],'P')
 iswide=body.width>body.height*1.1;wide.append(int(iswide));cw,ch=(96,64) if iswide else (64,96)
 pics=[];masks=[]
 for f,scale in enumerate([.43,.54,.65,.77,.89,1.]):
  ratio=min(cw/body.width,ch/body.height)*scale;w=max(1,int(body.width*ratio));h=max(1,int(body.height*ratio));canvas=Image.new('P',(cw,ch));canvas.paste(body.resize((w,h),Image.Resampling.NEAREST),((cw-w)//2,ch-h))
  a=np.array(canvas);masks.append(np.packbits(a>0,axis=1).tobytes());native=Image.new('P',(128,64) if iswide else (64,128));native.paste(canvas,(0,0));pics.append(bytes(packed(native)))
  rgb(a,(A/'actorPals.pal').read_bytes()[k*32:(k+1)*32]).resize((cw*2,ch*2)).save(A/f'growth{k}_{f}.png')
 (A/f'grow{k}.pic').write_bytes(b''.join(pics));(A/f'growmask{k}.bin').write_bytes(b''.join(masks))
(A/'actorBounds.bin').write_bytes(allbounds);(A/'growWide.bin').write_bytes(bytes(wide))
# Transparent HUD framing, nine fractional health tiles, and five border tiles.
health=Image.new('P',(128,8));d=ImageDraw.Draw(health)
for n in range(9):
 x=n*8;d.rectangle((x,1,x+7,6),fill=5);d.line((x,0,x+7,0),fill=9);d.line((x,7,x+7,7),fill=7)
 if n:d.rectangle((x,2,x+n-1,5),fill=6);d.line((x,2,x+n-1,2),fill=1)
for n in range(9,16):
 x=n*8
 if n in [9,10]:d.line((x,1,x+7,1),fill=10);d.line((x,2,x+7,2),fill=7)
 elif n==11:d.line((x,6,x+7,6),fill=10);d.line((x,7,x+7,7),fill=7)
 elif n==12:d.line((x,0,x,7),fill=10)
 elif n==13:d.line((x+7,0,x+7,7),fill=10)
 else:d.point((x+3,3),fill=10)
raw=bytearray(packed(health));raw[9*32:11*32]=(BASE/'healthbars.pic').read_bytes()[9*32:11*32];raw[14*32:15*32]=raw[9*32:10*32] if False else bytes(packed(Image.new('P',(8,8))))
# Dedicated top border tile158 preserves chapter badge icons153/154.
top=Image.new('P',(8,8));td=ImageDraw.Draw(top);td.line((0,1,7,1),fill=10);td.line((0,2,7,2),fill=7);raw[14*32:15*32]=bytes(packed(top));(A/'healthbars.pic').write_bytes(raw)
# Compact comic feedback: 18 cloud tiles + eight reload tiles, padded to32.
feedback=Image.new('P',(64,32));d=ImageDraw.Draw(feedback);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',8)
poly=[(0,7),(7,8),(4,1),(16,4),(23,0),(29,5),(43,1),(40,8),(47,7),(43,14),(47,21),(35,20),(31,23),(24,20),(14,23),(13,18),(1,21),(5,13)]
d.polygon(poly,fill=3,outline=1);wordfont=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',7);d.text(((48-wordfont.getlength('DAMAGED'))//2,8),'DAMAGED',font=wordfont,fill=1);d.rounded_rectangle((0,24,63,31),2,fill=5,outline=4);d.text((13,23),'RELOAD!',font=font,fill=4);drawsave(feedback,'feedback.pic')
# Four 16x16 weapons, also used verbatim as reward graphics.
weapons=Image.new('P',(64,16));d=ImageDraw.Draw(weapons)
for n in range(4):
 x=n*16;length=[9,14,14,14][n];d.rounded_rectangle((x+1,4,x+length,8),1,fill=8,outline=1);d.line((x+2,5,x+length-1,5),fill=15);d.polygon([(x+4,8),(x+8,8),(x+7,14),(x+3,14)],fill=11,outline=7)
 if n==1:d.rectangle((x+8,7,x+14,10),fill=12);d.line((x+9,8,x+13,8),fill=10)
 if n==2:d.rectangle((x+8,9,x+11,14),fill=8);d.line((x+2,3,x+8,3),fill=7)
 if n==3:d.rectangle((x+1,3,x+14,10),fill=7,outline=14);d.ellipse((x+10,4,x+15,9),fill=5,outline=1);d.line((x+3,4,x+9,4),fill=13)
(A/'hudWeapons.pic').write_bytes(b''.join(bytes(packed(weapons.crop((n*16,0,(n+1)*16,16)))) for n in range(4)))
# Futuristic laser occupies BG tiles249..252, and the road's shotgun slot.
laser=Image.new('P',(16,16));ld=ImageDraw.Draw(laser)
ld.polygon([(1,4),(11,4),(14,6),(14,10),(6,10),(5,14),(2,14),(3,9),(1,8)],fill=7,outline=1)
ld.rectangle((4,5,10,8),fill=14);ld.line((5,5,9,5),fill=1);ld.rectangle((11,6,15,8),fill=13);ld.point((15,7),fill=1);ld.line((3,11,4,12),fill=10)
# 24px badge + health and extra-credit icons (232..248).
reward=Image.new('P',(136,8));badge=Image.new('P',(24,24));d=ImageDraw.Draw(badge)
d.polygon([(12,0),(15,5),(21,3),(20,10),(24,13),(18,16),(19,22),(12,20),(6,23),(5,17),(0,13),(5,9),(3,3),(9,5)],fill=4,outline=1);d.ellipse((5,5,18,18),fill=12,outline=10);d.ellipse((7,7,16,16),fill=5,outline=1);d.line((12,8,12,15),fill=14,width=2);d.line((9,11,15,11),fill=14,width=2)
healthim=Image.new('P',(16,16));d=ImageDraw.Draw(healthim);d.rounded_rectangle((1,2,14,14),2,fill=15,outline=7);d.rectangle((6,4,9,12),fill=3);d.rectangle((3,7,12,9),fill=3)
credit=Image.new('P',(16,16));d=ImageDraw.Draw(credit);d.ellipse((1,1,14,14),fill=4,outline=1);d.ellipse((3,3,12,12),fill=12,outline=10);d.line((8,4,8,11),fill=1,width=2);d.line((5,8,11,8),fill=1,width=2)
(A/'rewardTiles.pic').write_bytes(bytes(packed(badge))+bytes(packed(healthim))+bytes(packed(credit))+bytes(packed(laser)))
for k in range(7):
 a=unpack((BASE/f'cover{k}.pic').read_bytes(),192,32);im=Image.fromarray(a,'P').resize((192,24),Image.Resampling.NEAREST);drawsave(im,f'cover{k}.pic')
# Four 32px road reward graphics occupy the road-only third actor slot.
for w in range(3):
 canvas=Image.new('P',(128,32));canvas.paste(badge.resize((32,32),Image.Resampling.NEAREST),(0,0));canvas.paste((laser if w==0 else weapons.crop(((w+1)*16,0,(w+2)*16,16))).resize((32,32),Image.Resampling.NEAREST),(32,0));canvas.paste(healthim.resize((32,32),Image.Resampling.NEAREST),(64,0));canvas.paste(credit.resize((32,32),Image.Resampling.NEAREST),(96,0));drawsave(canvas,f'roadRewards{w}.pic')
# Field icon atlas retains reticles/effects and adds coherent projectile growth.
icons=unpack((BASE/'fieldIcons.pic').read_bytes(),64,64);im=Image.fromarray(icons,'P')
for n,size in enumerate([6,10,16]):
 cell=Image.new('P',(16,16));d=ImageDraw.Draw(cell);m=(16-size)//2;d.ellipse((m,m,m+size-1,m+size-1),fill=3,outline=4);d.ellipse((m+2,m+1,max(m+2,m+size-3),max(m+1,m+size-4)),fill=1);im.paste(cell,(n*16,0))
drawsave(im,'fieldIcons.pic')
bossicons=Image.new('P',(128,32))
for n in range(16):bossicons.paste(im.crop((n%4*16,n//4*16,n%4*16+16,n//4*16+16)),(n%8*16,n//8*16))
drawsave(bossicons,'bossIcons.pic')
# Richer splash sprite reuses field effect cell3 (no new OAM memory needed).
splash=Image.new('P',(16,16));d=ImageDraw.Draw(splash);d.arc((0,7,15,14),0,360,fill=14,width=1);d.line((3,10,1,4),fill=1);d.line((7,9,8,1),fill=14);d.line((12,10,14,3),fill=1);im.paste(splash,(48,0));drawsave(im,'fieldIcons.pic')
# Actual background pools at authored water entrance coordinates.
for sec,n,k in [(0,2,2),(1,14,5)]:
 raw=(BASE/f'scene{n}.pic').read_bytes()+(BASE/f'route{k}.pic').read_bytes();a=np.zeros((224,512),np.uint8)
 for x in range(64):a[:,x*8:x*8+8]=unpack(raw[x*896:(x+1)*896],8,224)
 for wx,wy in zip(([88,272,440] if sec==0 else [112,300,456]),[148,164,148]):
  for yy in range(wy-7,wy+8):
   pal=(BASE/f'scene{n}.pal').read_bytes()[(yy//32)*32:(yy//32+1)*32];cols=[]
   for j in range(16):
    v=int.from_bytes(pal[j*2:j*2+2],'little');cols.append(((v&31)*8,((v>>5)&31)*8,((v>>10)&31)*8))
   water=sorted(range(1,16),key=lambda j:sum((cols[j][i]-[35,74,80][i])**2 for i in range(3)))[:3]
   for xx in range(wx-28,wx+29):
    radius=((xx-wx)/28)**2+((yy-wy)/8)**2
    if radius<1:
     index=1 if radius>.78 else 0
     if (yy==wy-2 and abs(xx-wx)<18) or (yy==wy+3 and -14<xx-wx<9):index=2
     a[yy,xx]=water[index]
 cols=[pack(a[:,x*8:x*8+8]) for x in range(64)];(A/f'scene{n}.pic').write_bytes(b''.join(cols[:32]));(A/f'route{k}.pic').write_bytes(b''.join(cols[32:]))
# Highway split: 96px Mode1 sky/HUD, 96px Mode7 road, 32px Mode1.
(A/'roadMode.bin').write_bytes(bytes([96,1,96,7,1,1,0]))
for label,factor,step in [('roadPX',512,.025),('roadPY',4096,.05)]:
 data=bytearray([96,0,1,0x80|96]);
 for j in range(96):data+=struct.pack('<H',int(factor/(1+j*step)))
 data+=bytes([0]);(A/(label+'.bin')).write_bytes(data)
sky=Image.new('P',(64,96));d=ImageDraw.Draw(sky)
for y in range(96):d.line((0,y,63,y),fill=1 if y<40 else 2 if y<72 else 3)
for x,y in [(9,50),(40,54),(57,63),(29,61)]:d.point((x,y),fill=5)
d.polygon([(0,95),(17,77),(33,92),(48,74),(63,93),(63,95)],fill=4)
(A/'roadsky.pic').write_bytes(bytes(packed(sky))+bytes(32));grid=np.full((32,32),224|0x400,dtype='<u2')
for y in range(12):
 for x in range(32):grid[y,x]=128+y*8+x%8|0x400
(A/'roadsky.map').write_bytes(grid.tobytes())
print('v0.8.6 native assets compiled; tall/wide layouts:',wide)

# A complete ordinary actor frame now occupies one contiguous 128x32 strip.
# All sixteen field icons occupy the last32px row of OBJ page1.
ui=(A/'ui.pal').read_bytes();obj=(A/'sprites.pal').read_bytes()[96:128]
def colors(raw):
 return np.array([[(v&31)*8,((v>>5)&31)*8,((v>>10)&31)*8] for v in [int.from_bytes(raw[i*2:i*2+2],'little') for i in range(16)]])
uc,oc=colors(ui),colors(obj);remap=np.array([0]+[min(range(1,16),key=lambda j:int(((uc[i]-oc[j])**2).sum())) for i in range(1,16)],np.uint8)
for n,cell in [(7,badge.resize((16,16),Image.Resampling.NEAREST)),(8,laser),(9,weapons.crop((32,0,48,16))),(10,weapons.crop((48,0,64,16))),(15,healthim),(13,credit)]:im.paste(Image.fromarray(remap[np.array(cell)],'P'),(n%4*16,n//4*16))
strip=Image.new('P',(128,32))
for n in range(16):strip.paste(im.crop((n%4*16,n//4*16,n%4*16+16,n//4*16+16)),(n%8*16,n//8*16))
drawsave(strip,'fieldIcons.pic');drawsave(strip,'bossIcons.pic')
