from native_codec import *
from convert_art import packed
import struct
R=A/'reference096';R.mkdir(exist_ok=True)
def orig(n):
 p=R/n
 if not p.exists():p.write_bytes((A/n).read_bytes())
 return p.read_bytes()
bounds=bytearray((A/'bossBounds.bin').read_bytes());sheet=Image.new('RGB',(128*5,96*8),(4,8,12))
def walk(im,f):
 # Articulated opposite-foot motion with a stable upper silhouette.
 ar=np.array(im);yy,xx=np.where(ar);low=round(yy.min()+(yy.max()-yy.min())*.64);split=(xx.min()+xx.max())//2
 out=Image.new('P',(128,96));upper=im.crop((0,0,128,low));out.paste(upper,(0,[0,1,0,1][f]));
 for side in range(2):
  left=0 if side==0 else split;right=split if side==0 else 128;leg=im.crop((left,low,right,96));dx=([0,-2,0,2][f])*(1 if side else -1);dy=([0,-1,0,1][f])*(1 if side else -1);out.paste(leg,(left+dx,low+dy))
 return out
for k in range(7):
 frames=[]
 for prefix in ['boss','bossB','bossDead','bossDeadB']:
  raw=orig(f'{prefix}{k}.pic');frames.extend(Image.fromarray(unpack(raw[f:f+6144],128,96),'P') for f in range(0,len(raw),6144))
 pal=(R/'bossPals.pal').read_bytes()[k*32:k*32+32]
 if k!=5:
  for f in range(4):frames[f]=walk(frames[0],f)
 if k==3:
  raw=(R/'sandAttack091.pic').read_bytes();attack=[Image.fromarray(unpack(raw[f*6144:(f+1)*6144],128,96),'P') for f in range(4)]
  for f in range(4):frames[4+f]=attack[f]
  # One warm sand/ochre material palette for every pose, never a sea-crab palette.
  pp=bytearray(pal)
  for j in range(1,16):
   z=int.from_bytes(pp[j*2:j*2+2],'little');r,g,b=z&31,z>>5&31,z>>10&31;lum=round(.45*r+.4*g+.15*b);nr=min(31,round(lum*1.16));ng=min(31,round(lum*.89));nb=min(31,round(lum*.57));pp[j*2:j*2+2]=struct.pack('<H',nr|ng<<5|nb<<10)
  allp=bytearray((A/'bossPals.pal').read_bytes());allp[k*32:k*32+32]=pp;(A/'bossPals.pal').write_bytes(allp);pal=bytes(pp)
 if k==5:
  src=frames[0];ar=np.array(src);yy,xx=np.where(ar);body=src.crop((xx.min(),yy.min(),xx.max()+1,yy.max()+1))
  for f in range(6):
   im=Image.new('P',(128,96));q=body.resize((84-f*7,max(16,44-f*4)),Image.Resampling.NEAREST).rotate(-f*5,resample=Image.Resampling.NEAREST,expand=True);d=ImageDraw.Draw(q);d.polygon([(q.width//2,4),(q.width//2+9,7),(q.width//2-1,q.height//2),(q.width//2+8,q.height-3)],fill=1);im.paste(q,(max(0,(96-q.width)//2),96-q.height));frames[8+f]=im
 for prefix,lo,hi in [('boss',0,4),('bossB',4,8),('bossDead',8,12),('bossDeadB',12,14)]:(A/f'{prefix}{k}.pic').write_bytes(b''.join(bytes(packed(im)) for im in frames[lo:hi]))
 for f,im in enumerate(frames):
  yy,xx=np.where(np.array(im));bounds[(k*14+f)*4:(k*14+f+1)*4]=bytes([xx.min(),yy.min(),xx.max(),yy.max()])
 for j,f in enumerate([0,1,4,5,7]):sheet.paste(rgb(np.array(frames[f]),pal),(j*128,k*96))
fp=(A/'form.pal').read_bytes();fb=bytearray((A/'formBounds.bin').read_bytes());base=Image.fromarray(unpack(orig('form0.pic'),128,96),'P')
for f in range(4):
 im=walk(base,f);(A/f'form{f}.pic').write_bytes(bytes(packed(im)));yy,xx=np.where(np.array(im));fb[f*4:f*4+4]=bytes([xx.min(),yy.min(),xx.max(),yy.max()]);sheet.paste(rgb(np.array(im),fp),(f*128,7*96))
(A/'formBounds.bin').write_bytes(fb);(A/'bossBounds.bin').write_bytes(bounds);sheet.save(A/'boss-motion-v096.png');print('articulated strafes, consistent ochre sand crab attack poses, damaged UFO crash poses')
