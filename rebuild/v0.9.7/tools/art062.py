"""Native sprite editor: articulated walk/wing cycles, fire and teardrop splatters."""
from native_codec import *
from convert_art import packed
import math,struct,json,shutil
R=A/'reference062';R.mkdir(exist_ok=True)
def original(n):
 p=R/n
 if not p.exists():shutil.copy2(A/n,p)
 return p.read_bytes()
def cell(raw,f):
 a=unpack(raw[f*2048:(f+1)*2048],128,32);return Image.fromarray(np.vstack([a[:,:64],a[:,64:]]),'P')
def pack(im):
 a=np.array(im);return bytes(packed(Image.fromarray(np.hstack([a[:32],a[32:]]),'P')))
bounds=bytearray(original('actorBounds.bin'));sheet=Image.new('RGB',(6*128,18*128))
for k in range(18):
 raw=original(f'actor{k}.pic');frames=[cell(raw,f) for f in range(16)]
 for size in range(2):
  base=frames[size*8];a=np.array(base);ys,xs=np.where(a);left,right,top,bottom=int(xs.min()),int(xs.max())+1,int(ys.min()),int(ys.max())+1;mid=(left+right)//2
  for f in range(6):
   phase=math.sin(f*math.pi/3);im=Image.new('P',(64,64))
   if k in [1,3,17]:
    # Wings flex around their attachment to the torso; the central body hovers.
    hinge=top+(bottom-top)//2;scale=.58+.42*(1+phase)/2
    for lo,hi in [(left,mid-4),(mid+4,right)]:
     wing=base.crop((lo,top,hi,bottom));hh=max(1,round(wing.height*scale));wing=wing.resize((wing.width,hh),Image.Resampling.NEAREST);im.paste(wing,(lo,hinge-round((hinge-top)*scale)))
    body=base.crop((mid-4,top,mid+4,bottom));im.paste(body,(mid-4,top-round((1-phase)/2)))
   elif k==16:
    im.paste(base,(0,-round((1+phase))));d=ImageDraw.Draw(im);d.line((mid-2,bottom-4,mid+round(phase*4),bottom-1),fill=int(a[max(top,bottom-5),mid]) or 4)
   else:
    hip=top+round((bottom-top)*.61);im.paste(base.crop((0,0,64,hip)),(round(phase),-int(f%3==1)))
    legs=4 if k in [4,6,7,10,12,14,15] else 2
    for leg in range(legs):
     lo=left+(right-left)*leg//legs;hi=left+(right-left)*(leg+1)//legs;step=math.sin(f*math.pi/3+leg*math.pi)
     patch=base.crop((lo,hip,hi,bottom));hh=max(1,patch.height-round((1+step)*1.5));patch=patch.resize((patch.width,hh),Image.Resampling.NEAREST);im.paste(patch,(lo+round(step),hip))
   frames[size*8+f]=im
 for f,im in enumerate(frames):
  a=np.array(im);ys,xs=np.where(a);bounds[(k*16+f)*4:(k*16+f+1)*4]=bytes([xs.min(),ys.min(),xs.max(),ys.max()])
 (A/f'actor{k}.pic').write_bytes(b''.join(pack(im) for im in frames));(A/f'mask{k}.bin').write_bytes(b''.join(np.packbits(np.array(im)!=0,axis=1).tobytes() for im in frames))
 for f in range(6):sheet.paste(rgb(np.array(frames[8+f]),(A/'actorPals.pal').read_bytes()[k*32:k*32+32]).resize((128,128),Image.Resampling.NEAREST),(f*128,k*128))
(A/'actorBounds.bin').write_bytes(bounds);sheet.save(A/'enemy-cycles-v062.png')
pal=bytearray(original('effects090.pal'))
for i,c in [(7,(12,62,22)),(8,(42,170,52)),(9,(175,250,145))]:pal[i*2:i*2+2]=struct.pack('<H',c[0]//8|((c[1]//8)<<5)|((c[2]//8)<<10))
(A/'effects090.pal').write_bytes(pal);colors=[]
for i in range(16):
 v=int.from_bytes(pal[2*i:2*i+2],'little');colors.append(np.array([v&31,v>>5&31,v>>10&31])*255/31)
def closest(rgb):return min(range(1,16),key=lambda n:float(((colors[n]-rgb)**2).sum()))
fire=Image.new('P',(16,16));d=ImageDraw.Draw(fire)
for points,c in [([(1,14),(0,9),(3,11),(2,5),(6,8),(7,0),(11,7),(14,4),(13,10),(15,11),(13,15)],(210,45,12)), ([(3,13),(4,7),(7,10),(8,4),(11,10),(13,8),(12,14)],(255,145,25)), ([(5,14),(6,10),(8,12),(9,8),(11,14)],(255,235,115))]:d.polygon(points,fill=closest(c))
drop=Image.new('P',(16,16));d=ImageDraw.Draw(drop);d.polygon([(7,0),(6,5),(2,10),(2,13),(5,15),(10,15),(13,12),(12,9),(9,5)],fill=7);d.ellipse((4,7,10,13),fill=8);d.line((5,8,4,11),fill=9,width=2)
red=bytearray(pal)
for i in set(np.array(drop).reshape(-1))-{0}:
 v=colors[i];light=max(v);rr=max(85,light);gg=min(110,light*.20);bb=min(90,light*.15);red[i*2:i*2+2]=struct.pack('<H',int(rr/255*31)|(int(gg/255*31)<<5)|(int(bb/255*31)<<10))
(A/'redBurst062.pal').write_bytes(red)
for name in ['fieldIcons.pic','bossIcons.pic','deathIcons096.pic']:
 im=Image.fromarray(unpack(original(name),128,32),'P');im.paste(fire,(64,0));im.paste(drop,(80,0));(A/name).write_bytes(bytes(packed(im)))
preview=Image.new('RGB',(48,16));preview.paste(rgb(np.array(fire),pal),(0,0));preview.paste(rgb(np.array(drop),red),(16,0));preview.paste(rgb(np.array(drop),pal),(32,0));preview.resize((576,192),Image.Resampling.NEAREST).save(A/'impact-effects-v062.png')
print('18 articulated cycles, matching hit masks, fire and red/green teardrop effects')
# Two spare weapon cells per section supply rotated droplets; keep that section's
# actual pickup weapon unchanged. No extra in-game graphics upload or sprite cost.
base=Image.fromarray(unpack((A/'fieldIcons.pic').read_bytes(),128,32),'P')
for active in range(3):
 im=base.copy();spare=[j for j in [8,9,10] if j!=8+active]
 for n,angle in zip(spare,[-45,-90]):
  rotated=drop.rotate(angle,resample=Image.Resampling.NEAREST,expand=False);im.paste(rotated,(n%8*16,n//8*16))
 (A/f'fieldIcons062_{active}.pic').write_bytes(bytes(packed(im)))
angles=Image.new('RGB',(8*32,64))
for j,angle in enumerate(range(0,360,45)):
 im=drop.rotate(-angle,resample=Image.Resampling.NEAREST,expand=False)
 angles.paste(rgb(np.array(im),red).resize((32,32),Image.Resampling.NEAREST),(j*32,0));angles.paste(rgb(np.array(im),pal).resize((32,32),Image.Resampling.NEAREST),(j*32,32))
angles.resize((768,192),Image.Resampling.NEAREST).save(A/'rotated-splatters-v062.png')
