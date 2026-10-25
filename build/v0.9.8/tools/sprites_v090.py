"""Native indexed sprite editor/exporter for v0.9.0; no external art required.
Preserves walking designs and palettes, authors front attack silhouettes, and
exports SNES 4bpp frames, growth masks/bounds, effects and editable PNG sheets.
"""
from native_codec import *
from convert_art import packed
from PIL import ImageFilter
import struct,math,random
R=A/'reference090';R.mkdir(exist_ok=True)
def original(n):
 p=R/n
 if not p.exists():p.write_bytes((A/n).read_bytes())
 return p.read_bytes()
def pack(im):return bytes(packed(im))
def frame(raw,f):
 s=unpack(raw[f*2048:(f+1)*2048],128,32);return Image.fromarray(np.vstack([s[:,:64],s[:,64:]]),'P')
def strip(im):
 a=np.array(im);return Image.fromarray(np.hstack([a[:32],a[32:]]),'P')
def front(k):
 atlas=A/'attack-reference-v090.png'
 if atlas.exists():
  src=Image.open(atlas).convert('RGBA');w,h=src.size;x0=round((k%6)*w/6);x1=round((k%6+1)*w/6);y0=round((k//6)*h/3);y1=round((k//6+1)*h/3);src=src.crop((x0,y0,x1,y1))
  # Discard neighboring sprites' disconnected edge fragments from atlas cells.
  ar0=np.array(src);mask=ar0[:,:,3]>=160;seen=np.zeros(mask.shape,bool);largest=[]
  for yy,xx in zip(*np.where(mask)):
   if seen[yy,xx]:continue
   stack=[(int(yy),int(xx))];seen[yy,xx]=True;part=[]
   while stack:
    y,x=stack.pop();part.append((y,x))
    for ny,nx in [(y-1,x),(y+1,x),(y,x-1),(y,x+1)]:
     if 0<=ny<mask.shape[0] and 0<=nx<mask.shape[1] and mask[ny,nx] and not seen[ny,nx]:seen[ny,nx]=True;stack.append((ny,nx))
   if len(part)>len(largest):largest=part
  clean=np.zeros(mask.shape,bool)
  for y,x in largest:clean[y,x]=True
  ar0[:,:,3]=np.where(clean,ar0[:,:,3],0);src=Image.fromarray(ar0,'RGBA');box=src.getchannel('A').getbbox()
  if box:src=src.crop(box)
  scale=min(60/src.width,60/src.height);src=src.resize((max(1,round(src.width*scale)),max(1,round(src.height*scale))),Image.Resampling.LANCZOS);ar=np.asarray(src);pal=original('actorPals.pal')[k*32:k*32+32];cols=[]
  for j in range(16):
   v=int.from_bytes(pal[j*2:j*2+2],'little');cols.append([(v&31)*255/31,(v>>5&31)*255/31,(v>>10&31)*255/31])
  diff=ar[:,:,:3].astype(float)[:,:,None,:]-np.array(cols)[None,None,1:,:];ix=1+np.argmin(np.sum(diff*diff,axis=3),axis=2);ix[ar[:,:,3]<160]=0
  im=Image.new('P',(64,64));im.paste(Image.fromarray(ix.astype('uint8'),'P'),((64-src.width)//2,62-src.height));return im
 im=Image.new('P',(64,64));d=ImageDraw.Draw(im)
 pal=original('actorPals.pal')[k*32:k*32+32];cols=[]
 for j in range(16):
  v=int.from_bytes(pal[j*2:j*2+2],'little');cols.append(np.array([v&31,v>>5&31,v>>10&31])*8)
 used=np.array(frame(original(f'actor{k}.pic'),8));ids=[int(x) for x in np.unique(used) if x]
 ids=sorted(ids,key=lambda j:float(cols[j]@np.array([.21,.72,.07])))
 dark=ids[0];shade=ids[max(0,len(ids)//4)];skin=ids[len(ids)//2];light=ids[min(len(ids)-1,len(ids)*3//4)];bright=ids[-1]
 eye=min(range(1,16),key=lambda j:float(((cols[j]-[248,120,32])**2).sum()))
 def poly(points,c=skin):d.polygon(points,fill=c,outline=dark)
 def oval(box,c=skin):d.ellipse(box,fill=c,outline=dark)
 if k in [14,16]:
  # Existing hovering saucer / jellyfish design already faces the camera.
  return frame(original(f'actor{k}.pic'),15)
 if k in [1,3,17]:
  poly([(29,29),(18,14),(2,7),(7,34),(16,30),(22,42),(29,40)],shade)
  poly([(35,29),(46,14),(61,7),(56,34),(47,30),(41,42),(35,40)],shade)
  for x in [10,17,46,53]:d.line((x,20,31 if x<32 else 33,36),fill=light)
  oval((25,22,38,49));oval((25,14,38,29),light)
  if k==1:d.line((27,17,24,7),fill=light,width=2);d.line((36,17,39,7),fill=light,width=2)
  if k==17:
   poly([(26,37),(37,37),(47,61),(36,55),(30,62),(23,54),(14,59)],light)
  else:
   d.line((29,46,24,57),fill=skin,width=3);d.line((34,46,39,57),fill=skin,width=3)
 elif k in [4,6,7,10,12,15]:
  if k==12:
   d.arc((23,1,45,31),180,440,fill=skin,width=5);poly([(25,4),(34,1),(32,9)],light)
  if k==15:
   d.arc((10,28,53,60),0,330,fill=skin,width=7);d.arc((21,36,45,57),0,330,fill=light,width=3)
  oval((17,27,46,49));
  for x,sgn in [(19,-1),(44,1)]:
   poly([(x,34),(x+sgn*8,37),(x+sgn*12,54),(x+sgn*5,49),(x+sgn*2,39)],shade)
   d.line((x,45,x+sgn*8,58),fill=light,width=3)
  if k in [10,12]:
   for y in [28,36,44]:
    d.line((21,y,10,y+5,5,y+15),fill=light,width=2);d.line((42,y,53,y+5,58,y+15),fill=light,width=2)
  oval((20,16,43,37),light)
  if k==7:oval((18,14,29,26),skin);oval((34,14,45,26),skin)
  if k in [4,6]:poly([(21,22),(18,8),(29,17)],shade);poly([(42,22),(45,8),(34,17)],shade)
  if k==12:oval((1,23,14,38),light);oval((49,23,62,38),light)
 else:
  # Bilateral foreshortened arms, separated legs and a front-facing head.
  poly([(22,24),(41,24),(46,43),(38,48),(25,48),(17,43)])
  oval((12,26,25,43),shade);oval((38,26,51,43),shade)
  oval((8,34,23,48),light);oval((40,34,55,48),light)
  poly([(24,44),(31,45),(29,60),(18,60),(20,52)],shade)
  poly([(33,45),(40,44),(44,60),(34,60),(34,52)],shade)
  oval((23,7,40,29),light)
  if k in [0,5,11]:
   for x in range(21,44,4):d.line((x,26,x-2,40),fill=light)
   poly([(23,11),(27,4),(32,7),(37,4),(41,12)],skin)
  if k==2:poly([(24,9),(27,2),(32,7),(36,2),(40,12)],shade)
  if k in [8,13]:
   d.rectangle((24,10,39,22),fill=shade,outline=dark);d.rectangle((25,15,38,18),fill=eye)
   d.rectangle((25,29,38,39),fill=shade,outline=light);oval((27,30,36,39),dark);oval((29,32,34,37),bright)
  if k==9:
   oval((18,5,45,24),light)
   for x in range(22,44,5):d.arc((x-3,7,x+3,18),50,290,fill=skin)
   d.line((32,7,32,19),fill=shade)
 # Paired forward eyes and a dark mouth with visible fangs.
 ey=24 if k in [4,6,7,10,12,15] else 19
 d.rectangle((25,ey,29,ey+2),fill=dark);d.rectangle((34,ey,38,ey+2),fill=dark)
 d.point((27,ey),fill=eye);d.point((36,ey),fill=eye)
 d.rectangle((28,ey+6,35,ey+9),fill=dark);d.point((29,ey+6),fill=bright);d.point((34,ey+6),fill=bright)
 # Texture stays in the original species palette, with asymmetric lighting.
 rng=random.Random(900+k)
 for _ in range(85):
  x,y=rng.randrange(8,56),rng.randrange(5,60)
  if im.getpixel((x,y))==skin:d.point((x,y),fill=light if x<32 else shade)
 return im
bounds=bytearray();gbounds=bytearray();sheet=Image.new('RGB',(6*144,3*144),(18,24,28))
for k in range(18):
 raw=original(f'actor{k}.pic');body=front(k);allframes=[]
 for sz in range(2):
  for f in range(8):
   im=frame(raw,sz*8+f)
   if f>=6:
    height=37 if sz==0 else 54; width=height if f==7 else height-3
    im=Image.new('P',(64,64));im.paste(body.resize((width,height),Image.Resampling.NEAREST),((64-width)//2,60-height+(2 if f==6 else 0)))
   ar=np.array(im);ys,xs=np.where(ar);bounds.extend([int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())]);allframes.append(im)
 (A/f'actor{k}.pic').write_bytes(b''.join(pack(strip(im)) for im in allframes))
 (A/f'mask{k}.bin').write_bytes(b''.join(np.packbits(np.array(im)>0,axis=1).tobytes() for im in allframes))
 wide=original('growWide.bin')[k];cw,ch=(96,64) if wide else (64,96);pics=[];masks=[]
 ar=np.array(body);ys,xs=np.where(ar);body=body.crop((int(xs.min()),int(ys.min()),int(xs.max()+1),int(ys.max()+1)))
 for f in range(12):
  scale=.85+.15*f/11;w=max(1,int(cw*scale));h=max(1,int(ch*scale));im=Image.new('P',(cw,ch));im.paste(body.resize((w,h),Image.Resampling.NEAREST),((cw-w)//2,ch-h));ar=np.array(im);ys,xs=np.where(ar);gbounds.extend([int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())]);masks.append(np.packbits(ar>0,axis=1).tobytes());native=Image.new('P',(128,64) if wide else (64,128));native.paste(im,(0,0));pics.append(pack(native))
 for name,lo,hi in [('grow',0,6),('growB',6,12)]: (A/f'{name}{k}.pic').write_bytes(b''.join(pics[lo:hi]))
 for name,lo,hi in [('growmask',0,6),('growmaskB',6,12)]: (A/f'{name}{k}.bin').write_bytes(b''.join(masks[lo:hi]))
 pal=original('actorPals.pal')[k*32:k*32+32];sheet.paste(rgb(np.array(allframes[15]),pal).resize((128,128),Image.Resampling.NEAREST),((k%6)*144,(k//6)*144));ImageDraw.Draw(sheet).text(((k%6)*144,(k//6)*144+128),str(k),fill='white')
(A/'actorBounds.bin').write_bytes(bounds);(A/'growBounds.bin').write_bytes(gbounds)
raw=(A/'grow0.pic').read_bytes()
for i,n in enumerate('abc'):(A/f'grow0{n}.pic').write_bytes(raw[i*8192:(i+1)*8192])
sheet.save(A/'attacks-v090.png')
# Dedicated OBJ palette 7: fire, blood, green gunk; no shared icon recolouring.
colors=[(0,0,0),(255,255,224),(255,232,112),(255,180,48),(248,96,16),(208,32,16),(96,8,16),(208,248,104),(104,200,48),(48,112,24),(16,56,24),(184,24,48),(248,72,80),(88,16,32),(255,255,255),(48,24,16)]
(A/'effects090.pal').write_bytes(b''.join(struct.pack('<H',(r>>3)|((g>>3)<<5)|((b>>3)<<10)) for r,g,b in colors))
for filename in ['fieldIcons.pic','bossIcons.pic']:
 icons=Image.fromarray(unpack(original(filename),128,32),'P')
 for n,size in enumerate([6,11,16]):
  im=Image.new('P',(16,16));d=ImageDraw.Draw(im);m=(16-size)//2
  d.polygon([(8,m),(10,m+size//3),(m+size-1,m+size//2),(12,14-m),(4,15-m),(m,9),(4,7),(5,m+1)],fill=5)
  d.ellipse((m+1,m+3,min(15,m+size-2),min(15,m+size)),fill=4);d.ellipse((m+2,m+4,min(14,m+size-3),min(14,m+size-1)),fill=3)
  d.ellipse((7,8,9,10),fill=1)
  icons.paste(im,(n*16,0))
 for n,base in [(4,11),(5,7)]:
  im=Image.new('P',(16,16));d=ImageDraw.Draw(im)
  d.polygon([(8,0),(10,4),(14,2),(12,7),(15,10),(10,11),(9,15),(6,11),(1,14),(3,9),(0,6),(5,5)],fill=base+2)
  d.ellipse((4,4,11,11),fill=base);d.ellipse((5,4,9,8),fill=base+1);d.point((2,2),fill=base);d.point((13,14),fill=base)
  icons.paste(im,(n*16,0))
 (A/filename).write_bytes(pack(icons))
# White outlined weapon silhouettes; preserve the pistol/rocket and laser.
pal=original('ui.pal');raw=original('hudWeapons.pic');weapon=[Image.fromarray(unpack(raw[n*128:(n+1)*128],16,16),'P') for n in range(4)]
im=Image.new('P',(16,16));d=ImageDraw.Draw(im);d.rectangle((2,5,14,6),fill=8);d.line((4,4,14,4),fill=10);d.rectangle((8,7,12,8),fill=12);d.polygon([(2,6),(6,7),(4,10),(0,10),(0,8)],fill=11);weapon[1]=im
im=Image.new('P',(16,16));d=ImageDraw.Draw(im);d.polygon([(0,4),(4,5),(4,9),(0,9)],fill=11);d.rectangle((4,5,10,8),fill=8);d.rectangle((10,5,14,6),fill=10);d.rectangle((10,7,13,9),fill=11);d.rectangle((7,3,10,4),fill=8);d.polygon([(7,9),(10,9),(10,13),(7,12)],fill=11);d.line((5,9,5,11),fill=8);weapon[2]=im
for n in [1,2]:
 ar=np.array(weapon[n]);mask=np.array(Image.fromarray((ar>0).astype('uint8')*255).filter(ImageFilter.MaxFilter(3)))>0;out=np.where(mask,1,0).astype('uint8');out[ar>0]=ar[ar>0];weapon[n]=Image.fromarray(out,'P')
(A/'hudWeapons.pic').write_bytes(b''.join(pack(im) for im in weapon))
# Update machine-gun field/road rewards with matching native silhouettes.
def colors16(raw):
 return np.array([[(v&31)*8,(v>>5&31)*8,(v>>10&31)*8] for v in [int.from_bytes(raw[i*2:i*2+2],'little') for i in range(16)]])
uc,oc=colors16(pal),colors16(original('sprites.pal')[96:128]);remap=np.array([0]+[min(range(1,16),key=lambda j:int(((uc[i]-oc[j])**2).sum())) for i in range(1,16)],np.uint8)
for filename in ['fieldIcons.pic','bossIcons.pic']:
 icons=Image.fromarray(unpack((A/filename).read_bytes(),128,32),'P');icons.paste(Image.fromarray(remap[np.array(weapon[2])],'P'),(16,16));(A/filename).write_bytes(pack(icons))
im=Image.fromarray(unpack(original('roadRewards1.pic'),128,32),'P');im.paste(weapon[2].resize((32,32),Image.Resampling.NEAREST),(32,0));(A/'roadRewards1.pic').write_bytes(pack(im))
preview=Image.new('RGB',(320,96),(20,24,28))
for i,im in enumerate(weapon):preview.paste(rgb(np.array(im),pal).resize((64,64),Image.Resampling.NEAREST),(i*80,0))
preview.save(A/'weapons-v090.png')
print('v0.9.0 fronts, monotonic growth, masks, fire/gunk palette and weapon silhouettes exported')
