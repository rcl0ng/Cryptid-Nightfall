"""Reproducible native boss pose editor and title exporter for v0.9.1."""
from native_codec import *
from convert_art import packed,encode
from PIL import ImageEnhance
import struct
R=A/'reference091';R.mkdir(exist_ok=True)
def original(n):
 p=R/n
 if not p.exists():p.write_bytes((A/n).read_bytes())
 return p.read_bytes()
def pack(a):return bytes(packed(a))
bounds=bytearray();sheet=Image.new('RGB',(128*5,7*96),(8,12,20))
for k in range(7):
 pal=(A/'bossPals.pal').read_bytes()[k*32:k*32+32];cols=[]
 for j in range(16):
  v=int.from_bytes(pal[j*2:j*2+2],'little');cols.append(np.array([v&31,v>>5&31,v>>10&31]))
 frames=[]
 for name in ['boss','bossB','bossDead','bossDeadB']:
  raw=original(f'{name}{k}.pic');frames += [Image.fromarray(unpack(raw[f:f+6144],128,96),'P') for f in range(0,len(raw),6144)]
 src=frames[0];ar=np.array(src);yy,xx=np.where(ar);body=src.crop((int(xx.min()),int(yy.min()),int(xx.max()+1),int(yy.max()+1)))
 ids=sorted([int(x) for x in np.unique(ar) if x],key=lambda j:float(cols[j]@np.array([.21,.72,.07])))
 dark=ids[0];shade=ids[len(ids)//4];skin=ids[len(ids)//2];light=ids[len(ids)*3//4];bright=ids[-1]
 glow=min(range(1,16),key=lambda j:float(((cols[j]-[31,22,8])**2).sum()))
 def pose(w,h,cast=False):
  # Artist-authored reference cells are cropped, cleaned and palette-indexed.
  col=3 if cast else 0 if w==88 else 1 if w==108 else 2
  atlas=Image.open(A/'boss-reference-v091.png').convert('RGBA')
  rows=[0,240,468,700,940,1160,1370,1648];sy=atlas.height/1648
  src=atlas.crop((round(col*atlas.width/4),round(rows[k]*sy),round((col+1)*atlas.width/4),round(rows[k+1]*sy)))
  ar=np.array(src);mask=ar[:,:,3]>=160;seen=np.zeros(mask.shape,bool);largest=[]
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
  ar[:,:,3]=np.where(clean,ar[:,:,3],0);src=Image.fromarray(ar,'RGBA');src=src.crop(src.getchannel('A').getbbox())
  ratio=min(w/src.width,h/src.height);src=src.resize((max(1,round(src.width*ratio)),max(1,round(src.height*ratio))),Image.Resampling.LANCZOS)
  ar=np.array(src);palette=np.array(cols)*255/31
  diff=ar[:,:,:3].astype(float)[:,:,None,:]-palette[None,None,1:,:];ix=1+np.argmin(np.sum(diff*diff,axis=3),axis=2);ix[ar[:,:,3]<160]=0
  im=Image.new('P',(128,96));im.paste(Image.fromarray(ix.astype('uint8'),'P'),((w-src.width)//2,96-src.height));return im
 frames[6]=pose(108,87);frames[7]=pose(128,96);frames[4]=pose(88,76);frames[5]=pose(96,82,True)
 for name,lo,hi in [('boss',0,4),('bossB',4,8),('bossDead',8,12),('bossDeadB',12,14)]:
  (A/f'{name}{k}.pic').write_bytes(b''.join(pack(f) for f in frames[lo:hi]))
 for f in frames:
  yy,xx=np.where(np.array(f));bounds.extend([int(xx.min()),int(yy.min()),int(xx.max()),int(yy.max())])
 for j,f in enumerate([0,4,6,7,5]):sheet.paste(rgb(np.array(frames[f]),pal),(j*128,k*96))
(A/'bossBounds.bin').write_bytes(bounds);sheet.save(A/'boss-poses-v091.png')
# Adapt the approved composition to native resolution and per-band SNES colours.
title=Image.open(A/'title-reference-v091.png').convert('RGB').resize((256,224),Image.Resampling.LANCZOS)
d=ImageDraw.Draw(title);d.rectangle((58,202,198,219),fill=(2,5,10));d.line((58,201,198,201),fill=(178,69,22));d.line((58,220,198,220),fill=(178,69,22));encode(38,title)
print('PASS v0.9.1 boss pose atlas, bounds, native title exported')
