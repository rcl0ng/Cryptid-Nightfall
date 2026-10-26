"""Native v0.9.8 animation authoring, approved crab import and stable morph."""
from native_codec import *
from convert_art import packed
from PIL import ImageFilter
import shutil,struct,json,math
R=A/'reference098';R.mkdir(exist_ok=True)
def orig(n):
 p=R/n
 if not p.exists():shutil.copy2(A/n,p)
 return p.read_bytes()
def paste(im,q,xy):im.paste(q,xy,Image.fromarray(((np.array(q)!=0)*255).astype('uint8'),'L'))
def fi(b):
 q=unpack(b,128,32);return Image.fromarray(np.vstack([q[:,:64],q[:,64:]]),'P')
def fb(im):
 a=np.asarray(im);return bytes(packed(Image.fromarray(np.hstack([a[:32],a[32:]]),'P')))
def bound(im):
 yy,xx=np.where(np.asarray(im));assert len(xx);return bytes([xx.min(),yy.min(),xx.max(),yy.max()])
def limb(q,angle):return q.rotate(angle,Image.Resampling.NEAREST,expand=True)
def gait(im,f,air=False,metal=False):
 a=np.asarray(im);yy,xx=np.where(a);x0,x1,y0,y1=int(xx.min()),int(xx.max()+1),int(yy.min()),int(yy.max()+1);cx=(x0+x1)//2;w=x1-x0;h=y1-y0
 out=Image.new('P',im.size);phase=[-1,-.35,.7,1,.35,-.7][f];bob=[0,-1,0,1,0,-1][f]
 if metal:
  paste(out,im,(0,bob));d=ImageDraw.Draw(out);d.line((cx-8+f*3,y0+h//2,cx-5+f*3,y0+h//2),fill=14);return out
 if air:
  core=max(5,w//6);paste(out,im.crop((cx-core,y0,cx+core,y1)),(cx-core,y0+bob))
  for side,(l,r) in enumerate([(x0,cx-core),(cx+core,x1)]):
   if r<=l:continue
   q=im.crop((l,y0,r,y1));stroke=[0,4,9,5,-3,-6][f];hh=max(5,round(q.height*[.85,.62,.42,.7,1,1.05][f]));q=q.resize((q.width,hh),Image.Resampling.NEAREST);q=limb(q,phase*(18 if side else -18));paste(out,q,(l-(q.width-(r-l))//2,y0+stroke+bob))
  return out
 # Draw central torso/head, then articulate separate arms and legs around joints.
 top=y0+h*3//10;hip=y0+h*3//5;half=max(4,w//5)
 paste(out,im.crop((x0,y0,x1,top)),(x0,y0+bob));paste(out,im.crop((cx-half,top,cx+half,hip+3)),(cx-half,top+bob))
 for side,(l,r) in enumerate([(x0,cx-half),(cx+half,x1)]):
  if r<=l:continue
  q=im.crop((l,top,r,min(y1,hip+4)));q=limb(q,phase*(24 if side else -24));paste(out,q,(l-(q.width-(r-l))//2+(round(phase*2) if side else -round(phase*2)),top+bob))
 for side,(l,r) in enumerate([(x0,cx),(cx,x1)]):
  q=im.crop((l,hip,r,y1));angle=phase*(27 if side else -27);q=limb(q,angle);lift=round(max(0,phase if side else -phase)*4);paste(out,q,(l-(q.width-(r-l))//2+(round(phase*3) if side else -round(phase*3)),hip-lift))
 return out
ab=bytearray(orig('actorBounds.bin'));sheet=Image.new('RGB',(384,18*64),(5,9,12))
for k in range(18):
 raw=orig(f'actor{k}.pic');fs=[fi(raw[i*2048:(i+1)*2048]) for i in range(16)]
 for bank in [0,8]:
  for f in range(6):fs[bank+f]=gait(fi(raw[bank*2048:(bank+1)*2048]),f,k in [1,3,15,16,17],k==14)
 (A/f'actor{k}.pic').write_bytes(b''.join(map(fb,fs)));(A/f'mask{k}.bin').write_bytes(b''.join(np.packbits(np.asarray(q)!=0,axis=1).tobytes() for q in fs))
 for f,q in enumerate(fs):ab[(k*16+f)*4:(k*16+f+1)*4]=bound(q)
 for f,q in enumerate(fs[8:14]):sheet.paste(rgb(np.asarray(q),orig('actorPals.pal')[k*32:(k+1)*32]),(f*64,k*64))
(A/'actorBounds.bin').write_bytes(ab);sheet.save(A/'movement-v098.png')
for name in ['highwayMoth','highwaySaucer']:
 old=orig(name+'.pic');fs=[]
 for bank in [0,4]:
  base=fi(old[bank*2048:(bank+1)*2048]);fs.extend(gait(base,f,air=name=='highwayMoth',metal=name=='highwaySaucer') for f in range(6));fs.extend([fi(old[(bank+2)*2048:(bank+3)*2048]),fi(old[(bank+3)*2048:(bank+4)*2048])])
 (A/(name+'.pic')).write_bytes(b''.join(map(fb,fs)));(A/(name+'Mask.bin')).write_bytes(b''.join(np.packbits(np.asarray(q)!=0,axis=1).tobytes() for q in fs));(A/(name+'Bounds.bin')).write_bytes(b''.join(map(bound,fs)))
# Eight actual horizon-growth drawings for each highway species.
for k in [1,3,14,16]:
 raw=(A/'highwayMoth.pic').read_bytes() if k==1 else (A/'highwaySaucer.pic').read_bytes() if k==14 else (A/f'actor{k}.pic').read_bytes();frames=[]
 for f,size in enumerate([8,14,20,26,32,40,48,56]):
  im=fi(raw[8*2048:9*2048]);b=bound(im);q=im.crop((b[0],b[1],b[2]+1,b[3]+1));extent=8+round((max(q.size)-8)*f/7);ratio=extent/max(q.size);q=q.resize((max(1,round(q.width*ratio)),max(1,round(q.height*ratio))),Image.Resampling.NEAREST);out=Image.new('P',(64,64));paste(out,q,((b[0]+b[2]+1)//2-q.width//2,b[3]+1-q.height));frames.append(im.copy() if f==7 else out)
 (A/f'entry098_{k}.pic').write_bytes(b''.join(map(fb,frames)));(A/f'entry098_{k}.bin').write_bytes(b''.join(np.packbits(np.asarray(q)!=0,axis=1).tobytes() for q in frames));(A/f'entryBounds098_{k}.bin').write_bytes(b''.join(map(bound,frames)))

def native_rgb(im,pal):return rgb(np.asarray(im),pal)
def nearest(image,pal,opaque=None):
 a=np.asarray(image.convert('RGB')).astype(float);cs=np.array(rgb(np.arange(16,dtype='uint8')[None,:],pal))[0].astype(float);ix=1+np.argmin(((a[:,:,None,:]-cs[None,None,1:])**2).sum(3),axis=2)
 if opaque is not None:ix[~opaque]=0
 return Image.fromarray(ix.astype('uint8'),'P')
def morph(a,b,q):
 aa=np.asarray(a);bb=np.asarray(b);ya0=np.where(aa)[0].min();yb0=np.where(bb)[0].min();ya1=np.where(aa)[0].max();yb1=np.where(bb)[0].max();top=round(ya0*(1-q)+yb0*q);bottom=round(ya1*(1-q)+yb1*q);out=np.zeros_like(aa)
 for y in range(top,bottom+1):
  t=(y-top)/max(1,bottom-top);ya=round(ya0+t*(ya1-ya0));yb=round(yb0+t*(yb1-yb0));ax=np.where(aa[ya])[0];bx=np.where(bb[yb])[0]
  if not len(ax) or not len(bx):continue
  left=round(ax.min()*(1-q)+bx.min()*q);right=round(ax.max()*(1-q)+bx.max()*q);xx=np.arange(left,right+1);u=(xx-left)/max(1,right-left);xa=np.rint(ax.min()+u*(ax.max()-ax.min())).astype(int);xb=np.rint(bx.min()+u*(bx.max()-bx.min())).astype(int);ca=aa[ya,xa];cb=bb[yb,xb];v=np.where(q<.5,ca,cb);v=np.where((v==0)&(ca!=0)&(cb!=0),ca,v);out[y,xx]=v
 return Image.fromarray(out,'P')
families=[];bp=bytearray(orig('bossPals.pal'))
for k in range(7):
 fs=[]
 for prefix in ['boss','bossB','bossDead','bossDeadB']:
  raw=orig(f'{prefix}{k}.pic');fs.extend(Image.fromarray(unpack(raw[i:i+6144],128,96),'P') for i in range(0,len(raw),6144))
 for f in range(14):
  if f not in [6,7]:
   out=Image.new('P',(128,96));paste(out,fs[f],(16,0));fs[f]=out
 families.append(fs)
families.append([Image.fromarray(unpack(orig(f'form{f}.pic'),128,96),'P') for f in range(14)])
# Import the approved claw-free sand crab, removing its separate blue projectile.
src=Image.open(A/'sand-crab-approved-v098.png').convert('RGB');cells=[]
for x0,y0,x1,y1 in [(12,125,365,399),(397,125,748,399),(781,125,1130,399),(1164,125,1520,400),(15,490,367,820),(397,525,640,820),(778,487,1150,836),(1160,520,1524,825)]:
 q=src.crop((x0,y0,x1,y1));a=np.array(q);warm=(a[:,:,0]>48)&(a[:,:,0]>a[:,:,2]*1.18)&(a[:,:,1]>a[:,:,2]*1.05);ys,xs=np.where(warm);q=q.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1));a=np.array(q);mask=(a[:,:,0]>48)&(a[:,:,0]>a[:,:,2]*1.18)&(a[:,:,1]>a[:,:,2]*1.05);a[~mask]=0;cells.append(Image.fromarray(a))
colors=np.vstack([np.array(q).reshape(-1,3) for q in cells]);colors=colors[colors.sum(1)>0];q=Image.fromarray(colors[None,:,:]).quantize(colors=15,method=Image.Quantize.MEDIANCUT);cs=np.array(q.getpalette()[:45],np.uint8).reshape(15,3);cs=cs[np.argsort(cs@np.array([.21,.72,.07]))];pal=b'\0\0'+b''.join(struct.pack('<H',(int(r)>>3)|((int(g)>>3)<<5)|((int(b)>>3)<<10)) for r,g,b in cs);bp[96:128]=pal
crab=[]
for f,(idx,size) in enumerate([(0,(88,72)),(1,(90,72)),(2,(90,72)),(0,(88,72)),(3,(108,80)),(4,(100,84)),(3,(114,84)),(6,(124,92))]):
 im=Image.new('RGB',(128,96));q=cells[idx].copy();q.thumbnail(size,Image.Resampling.NEAREST);im.paste(q,((128-q.width)//2,94-q.height));crab.append(nearest(im,pal,np.array(im).sum(2)>0))
families[3][:8]=crab
release=Image.new('RGB',(128,96));part=cells[5].copy();part.thumbnail((108,80),Image.Resampling.NEAREST);release.paste(part,((128-part.width)//2,94-part.height));release=nearest(release,pal,np.asarray(release).sum(2)>0)
families[3].extend([release,morph(crab[5],release,.5)])
# Shared palette and common pixel endpoint prevent a first-frame Vesper jump.
vp=orig('bossPals.pal')[192:224];fp=orig('form.pal');a=native_rgb(families[6][0],vp);b=native_rgb(families[7][0],fp);mix=Image.new('RGB',(256,96));mix.paste(a,(0,0));mix.paste(b,(128,0));q=mix.quantize(colors=15,method=Image.Quantize.MEDIANCUT);cc=np.array(q.getpalette()[:45],np.uint8).reshape(15,3);cc=cc[np.argsort(cc@np.array([.21,.72,.07]))];shared=b'\0\0'+b''.join(struct.pack('<H',(int(r)>>3)|((int(g)>>3)<<5)|((int(b)>>3)<<10)) for r,g,b in cc)
for k,old in [(6,vp),(7,fp)]:families[k]=[nearest(native_rgb(im,old),shared,np.asarray(im)!=0) for im in families[k]]
bp[192:224]=shared;(A/'form.pal').write_bytes(shared)
# First-form Vesper attacks retain his exact human head/coat, rather than the
# legacy alternate head/limb renderings. Articulate arms around the same torso.
base=families[6][0];bb=bound(base);xx0,yy0,xx1,yy1=bb;cx=(xx0+xx1)//2;head=yy0+(yy1-yy0)*3//10;hip=yy0+(yy1-yy0)*3//5;half=max(8,(xx1-xx0)//5)
for f,angle in [(4,45),(5,80)]:
 out=Image.new('P',(128,96));paste(out,base.crop((xx0,yy0,xx1+1,head)),(xx0,yy0));paste(out,base.crop((cx-half,head,cx+half,yy1+1)),(cx-half,head))
 for side,(left,right) in enumerate([(xx0,cx-half),(cx+half,xx1+1)]):
  arm=base.crop((left,head,right,hip+8));arm=arm.rotate(angle if side else -angle,Image.Resampling.NEAREST,expand=True);paste(out,arm,(left-(arm.width-(right-left))//2+(-3 if not side else 3),max(2,head-10)))
 families[6][f]=out
part=base.crop((xx0,yy0,xx1+1,yy1+1))
for f,w,h in [(6,min(112,part.width+14),min(88,part.height)),(7,min(124,part.width+28),92)]:
 out=Image.new('P',(128,96));q=part.resize((w,h),Image.Resampling.NEAREST);paste(out,q,((128-w)//2,94-h));families[6][f]=out

for k,fs in enumerate(families):
 if k!=3 and k!=5:
  base=fs[0]
  for f in range(4):
   a=np.asarray(base);yy,xx=np.where(a);cut=int(yy.min()+(yy.max()-yy.min())*.65);mid=int((xx.min()+xx.max())//2);out=Image.new('P',(128,96));paste(out,base.crop((0,0,128,cut)),(0,[0,-1,0,1][f]))
   for side,(l,r) in enumerate([(0,mid),(mid,128)]):
    q=base.crop((l,cut,r,96));q=q.rotate([0,-12,0,12][f]*(1 if side else -1),Image.Resampling.NEAREST,expand=False);paste(out,q,(l+[0,-3,0,3][f]*(1 if side else -1),cut))
   fs[f]=out
 if k!=5 and k!=6:
  base=fs[0];bb=bound(base);q=base.crop((bb[0],bb[1],bb[2]+1,bb[3]+1))
  for i in range(6):
   out=Image.new('P',(128,96));part=q.resize((max(16,q.width-i*max(1,q.width//9)),max(14,q.height-i*max(1,q.height//9))),Image.Resampling.NEAREST);paste(out,part,((128-part.width)//2,94-part.height));fs[8+i]=out
 if k==6:
  base=fs[0];bb=bound(base);q=base.crop((bb[0],bb[1],bb[2]+1,bb[3]+1));fs[8]=base.copy()
  for f,angle in enumerate([18,36,54,72,90],9):
   part=q.rotate(angle,Image.Resampling.NEAREST,expand=True);out=Image.new('P',(128,96));paste(out,part,((128-part.width)//2,min(96-part.height,round((bb[1]+bb[3])/2)+(f-8)*2-part.height//2)));fs[f]=out
 # Two anatomically warped in-betweens for each major transition.
 bridges=[morph(fs[a],fs[b],q) for a,b in [(0,4),(0,5),(6,7)] for q in [1/3,2/3]]
 (A/f'bossBridge{k}.pic').write_bytes(b''.join(bytes(packed(q)) for q in bridges))
 allfs=fs[:14]+(fs[14:16] if len(fs)>14 else [fs[0],fs[0]])+bridges+[fs[0]]*10
 (A/f'poseBounds098_{k}.bin').write_bytes(b''.join(map(bound,allfs)))
 if k<7:
  for name,lo,hi in [('boss',0,4),('bossB',4,8),('bossDead',8,12),('bossDeadB',12,16 if k==3 else 14)]:(A/f'{name}{k}.pic').write_bytes(b''.join(bytes(packed(q)) for q in fs[lo:hi]))
 else:
  for f,q in enumerate(fs):(A/f'form{f}.pic').write_bytes(bytes(packed(q)))
(A/'bossPals.pal').write_bytes(bp)
frames=[morph(families[6][13],families[7][0],f/15) for f in range(16)];frames[0]=families[6][13].copy();frames[-1]=families[7][0].copy()
for f,q in enumerate(frames):(A/f'morph{f}.pic').write_bytes(bytes(packed(q)))
(A/'morphBounds.bin').write_bytes(b''.join(map(bound,frames)))
(A/'bossBounds.bin').write_bytes(b''.join((A/f'poseBounds098_{k}.bin').read_bytes() for k in range(7)));(A/'formBounds.bin').write_bytes((A/'poseBounds098_7.bin').read_bytes())
anchors=bytearray()
for k in range(8):
 fs=families[k];allfs=fs[:14]+(fs[14:16] if len(fs)>14 else [fs[0],fs[0]])+[Image.fromarray(unpack((A/f'bossBridge{k}.pic').read_bytes()[i*6144:(i+1)*6144],128,96),'P') for i in range(6)]+[fs[0]]*10
 for im in allfs:
  yy,xx=np.where(np.asarray(im));chosen=[]
  for fx,fy in [(.22,.38),(.78,.38),(.50,.72)]:
   dist=(xx-(xx.min()+(xx.max()-xx.min())*fx))**2+(yy-(yy.min()+(yy.max()-yy.min())*fy))**2
   for x,y in chosen:dist+=np.maximum(0,18-np.sqrt((xx-x)**2+(yy-y)**2))*100
   i=dist.argmin();x,y=int(xx[i]),int(yy[i]);chosen.append((x,y));anchors+=bytes([x,y])
(A/'bossTargets097.bin').write_bytes(anchors)
# Rich segmented beam with a white core, blue shoulders, and electric edge pixels.
beam=Image.new('P',(16,16));d=ImageDraw.Draw(beam)
for y in range(16):
 edge=2+(y%5==0);d.line((edge,y,15-edge,y),fill=3);d.line((4,y,11,y),fill=4);d.line((5,y,10,y),fill=5);d.line((7,y,8,y),fill=6)
for y in [1,6,12]:d.line([(1,y),(4,y+1),(2,y+3)],fill=6)
for k in range(4):
 name=f'bossIcons063_{k}.pic';im=Image.fromarray(unpack(orig(name),128,32),'P');im.paste(beam,(64,16));(A/name).write_bytes(bytes(packed(im)))
# Matching shield minis keep the center HUD exactly three rows tall.
mini=Image.new('P',(8,8));d=ImageDraw.Draw(mini);d.polygon([(1,0),(6,0),(7,2),(6,5),(3,7),(1,5),(0,2)],fill=15,outline=4);d.line([(4,2),(2,2),(2,4),(4,4)],fill=1)
raw=bytearray(orig('healthbars.pic'));raw[10*32:11*32]=bytes(packed(mini));(A/'healthbars.pic').write_bytes(raw)
# Road atlas for the explicit laser weapon id4.
im=Image.fromarray(unpack(orig('roadRewards1.pic'),128,32),'P');gun=Image.new('P',(24,16));pieces=[134,135,136,137,138,139]
for i,n in enumerate(pieces):
 b=orig('hudWeapons.pic')[(n-128)*32:(n-127)*32];gun.paste(Image.fromarray(unpack(b,8,8),'P'),(i%3*8,i//3*8))
im.paste(0,(32,0,64,32));im.paste(gun,(36,8));(A/'roadRewards3.pic').write_bytes(bytes(packed(im)))
from compress096 import group
for k in [1,3,14,16]:
 raw=(A/f'entry098_{k}.pic').read_bytes();group(f'entry098_{k}',[raw[i:i+2048] for i in range(0,len(raw),2048)])
for k in range(8):raw=(A/f'bossBridge{k}.pic').read_bytes();group(f'bossBridge{k}',[raw[i:i+6144] for i in range(0,len(raw),6144)])
preview=Image.new('RGB',(128*8,96*8),(6,9,13))
for k,fs in enumerate(families):
 pal=shared if k>=6 else bytes(bp[k*32:(k+1)*32])
 for j,f in enumerate([0,1,4,5,6,7,8,13]):preview.paste(rgb(np.asarray(fs[f]),pal),(j*128,k*96))
preview.save(A/'boss-poses-v098.png')
print('Exported complete native movement cycles, approved crab, boss bridges, collapse/morph, beam and CBI HUD badge.')
