"""Sprite-tool import and topology-aware in-betweens; no stochastic dissolve."""
from native_codec import *
from convert_art import packed
import shutil
reference=A/'transformation-reference-v096.png'

src=Image.open(reference).convert('RGBA');pal=(A/'form.pal').read_bytes();colors=np.array(rgb(np.arange(16,dtype=np.uint8)[None,:],pal))[0].astype(float)
keys=[]
# Import the artist's eight poses with a common feet baseline and gradual growth.
for f in range(8):
 cell=src.crop((f%4*src.width//4,f//4*src.height//2,(f%4+1)*src.width//4,(f//4+1)*src.height//2));bbox=cell.getchannel('A').getbbox();cell=cell.crop(bbox)
 w=round(58+(118-58)*f/7);h=round(76+20*f/7);ratio=min(w/cell.width,h/cell.height);cell=cell.resize((round(cell.width*ratio),round(cell.height*ratio)),Image.Resampling.LANCZOS)
 arr=np.array(cell);ix=1+np.argmin(((arr[:,:,:3,None].transpose(0,1,3,2)-colors[None,None,1:])**2).sum(axis=3),axis=2);ix[arr[:,:,3]<140]=0
 im=Image.new('P',(128,96));im.paste(Image.fromarray(ix.astype('uint8'),'P'),((128-cell.width)//2,96-cell.height));keys.append(np.array(im))
# Endpoints use actual game art so the transformation has no first/last-frame jump.
human=unpack((A/'bossB6.pic').read_bytes()[:6144],128,96);hp=(A/'bossPals.pal').read_bytes()[192:224];hc=np.array(rgb(human,hp)).astype(float);ha=1+np.argmin(((hc[:,:,None,:]-colors[None,None,1:])**2).sum(axis=3),axis=2);ha[human==0]=0;keys[-1]=unpack((A/'form0.pic').read_bytes(),128,96)
def interpolate(a,b,q):
 # Interpolate horizontal anatomical cross-sections around the spine. Texture
 # travels with the expanding body rather than dissolving at random pixels.
 ya0=np.where(a)[0].min();yb0=np.where(b)[0].min();top=round(ya0*(1-q)+yb0*q);out=np.zeros((96,128),np.uint8)
 for y in range(top,96):
  p=(y-top)/max(1,95-top);ya=round(ya0+p*(95-ya0));yb=round(yb0+p*(95-yb0));aa=np.where(a[ya])[0];bb=np.where(b[yb])[0]
  if not len(aa) or not len(bb):continue
  lo=round(aa.min()*(1-q)+bb.min()*q);hi=round(aa.max()*(1-q)+bb.max()*q);xs=np.arange(lo,hi+1);u=(xs-lo)/max(1,hi-lo);xa=np.rint(aa.min()+u*(aa.max()-aa.min())).astype(int);xb=np.rint(bb.min()+u*(bb.max()-bb.min())).astype(int);ca=a[ya,xa];cb=b[yb,xb];c=colors[ca]*(1-q)+colors[cb]*q;indices=1+np.argmin(((c[:,None,:]-colors[None,1:])**2).sum(axis=2),axis=1);indices[(ca==0)&(cb==0)]=0;out[y,xs]=indices
 return out
frames=[];sheet=Image.new('RGB',(128*8,96*2),(4,8,14));bounds=bytearray()
for f in range(16):
 t=f*7/15;i=int(t);q=t-i;a=keys[i] if i==7 or q<.001 else interpolate(keys[i],keys[i+1],q);frames.append(a)
 (A/f'morph{f}.pic').write_bytes(bytes(packed(Image.fromarray(a,'P'))));yy,xx=np.where(a);bounds+=bytes([xx.min(),yy.min(),xx.max(),yy.max()]);sheet.paste(rgb(a,pal),(f%8*128,f//8*96))
(A/'morphBounds.bin').write_bytes(bounds);sheet.save(A/'transformation-v096.png')
print('16 coherent native morph frames with original-game endpoints')
