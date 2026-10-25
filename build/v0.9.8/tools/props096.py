"""Sprite editor/exporter: textured highway props, drone, moth, bunker, wreck."""
from native_codec import *
from convert_art import packed
from PIL import ImageEnhance
import struct,shutil,json
ref=A/'props-reference-v096.png';src=Image.open(ref).convert('RGBA');W,H=src.size

def clean(cell):
 alpha=np.array(cell.getchannel('A'));ys,xs=np.where(alpha>150);return cell.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
def quant(im,pal):
 c=np.array(rgb(np.arange(16,dtype=np.uint8)[None,:],pal))[0].astype(float);a=np.array(im.convert('RGBA'));out=1+np.argmin(((a[:,:,:3,None].transpose(0,1,3,2)-c[None,None,1:])**2).sum(axis=3),axis=2);out[a[:,:,3]<140]=0;return Image.fromarray(out.astype('uint8'),'P')
def palette(ims):
 canvas=Image.new('RGB',(256,128))
 x=0
 for im in ims:
  cell=Image.new('RGB',(64,128),(0,0,0));cell.paste(im.resize((64,128)),(0,0),im.resize((64,128)).getchannel('A'));canvas.paste(cell,(x,0));x+=64
 colors=canvas.quantize(colors=15,method=Image.Quantize.MEDIANCUT).getpalette()[:45];return bytes(2)+b''.join(struct.pack('<H',(colors[j]//8)|((colors[j+1]//8)<<5)|((colors[j+2]//8)<<10)) for j in range(0,45,3))
parts=[clean(src.crop((i*W//4,0,(i+1)*W//4,round(H*.61)))) for i in range(4)]
pal=palette(parts[:3]);(A/'roadsidePal.pal').write_bytes(pal);atlas=Image.new('P',(128,32))
for i in range(3):
 p=parts[i];ratio=min(32/p.width,32/p.height);p=p.resize((round(p.width*ratio),round(p.height*ratio)),Image.Resampling.LANCZOS);im=quant(p,pal);atlas.paste(im,(i*32+(32-im.width)//2,32-im.height))
for i,(x,y) in enumerate([(96,0),(112,0),(96,16)]):atlas.paste(atlas.crop((i*32,0,i*32+32,32)).resize((16,16),Image.Resampling.NEAREST),(x,y))
(A/'roadside.pic').write_bytes(bytes(packed(atlas)));rgb(np.array(atlas),pal).resize((768,192),Image.Resampling.NEAREST).save(A/'roadside-v096.png')
# Detailed horizon entrance, seven sizes streamed through free boss OBJ buffers.
bunker=clean(src.crop((0,round(H*.61),W,H)));bp=palette([bunker]);(A/'entrance096.pal').write_bytes(bp);sizes=[(64,32),(96,32),(128,32),(128,64),(160,64),(192,64),(224,64)]
for f,(w,h) in enumerate(sizes):
 im=quant(bunker.resize((w,h),Image.Resampling.LANCZOS),bp);cols=w//32;count=cols*(h//32);native=Image.new('P',(128,((count+3)//4)*32))
 for j in range(count):native.paste(im.crop((j%cols*32,j//cols*32,j%cols*32+32,j//cols*32+32)),(j%4*32,j//4*32))
 (A/f'entrance096_{f}.pic').write_bytes(bytes(packed(native)))
 if f==6:rgb(np.array(im),bp).resize((896,256),Image.Resampling.NEAREST).save(A/'entrance-v096.png')
# Preserve original spiderbot everywhere except the highway.
old=A/'reference096/original092'
for n in ['actor14.pic','mask14.bin','grow14.pic','growB14.pic','growmask14.bin','growmaskB14.bin']:(A/n).write_bytes((old/n).read_bytes())
for name,lo,hi in [('actorBounds.bin',14*64,15*64),('growBounds.bin',14*48,15*48),('growWide.bin',14,15)]:
 b=bytearray((A/name).read_bytes());b[lo:hi]=(old/name).read_bytes()[lo:hi];(A/name).write_bytes(b)
# Highway variant uses its own palette transaction (only 8 unique frames).
dronepal=palette([parts[3]]);(A/'highwaySaucer.pal').write_bytes(dronepal);frames=[];masks=[];bounds=[];sheet=Image.new('RGB',(512,128))
for f in range(8):
 large=f>=4;q=f%4;w=44 if not large else 60;h=round(w*parts[3].height/parts[3].width);cell=parts[3].resize((w,h),Image.Resampling.LANCZOS).rotate([0,-3,0,3][q],resample=Image.Resampling.BICUBIC,expand=False);im=Image.new('P',(64,64));im.paste(quant(cell,dronepal),((64-w)//2,58-h));a=np.array(im);frames.append(bytes(packed(Image.fromarray(np.hstack([a[:32],a[32:]]),'P'))));masks.append(np.packbits(a!=0,axis=1).tobytes());yy,xx=np.where(a);bounds+= [xx.min(),yy.min(),xx.max(),yy.max()];sheet.paste(rgb(a,dronepal),(f*64,0))
(A/'highwaySaucer.pic').write_bytes(b''.join(frames));(A/'highwaySaucerMask.bin').write_bytes(b''.join(masks));(A/'highwaySaucerBounds.bin').write_bytes(bytes(bounds))
# Wing-only moth: retain the Mothman lunge's textured wings and head, remove legs.
pal=(A/'actorPals.pal').read_bytes()[32:64];srcm=unpack((A/'bossB1.pic').read_bytes()[2*6144:3*6144],128,96);mp=(A/'bossPals.pal').read_bytes()[32:64];mi=Image.fromarray(srcm,'P');mi=mi.crop((0,0,108,78));a=np.array(mi);a[55:,35:73]=0;mi=Image.fromarray(a,'P');rgba=rgb(a,mp).convert('RGBA');rgba.putalpha(Image.fromarray((a!=0).astype('uint8')*255));mi=quant(rgba,pal);base=np.array(mi)
frames=[];masks=[];bounds=[]
for f in range(8):
 q=f%4;scale=[1,.82,.65,.82][q];top=Image.fromarray(base,'P').resize((60,round(49*scale)),Image.Resampling.NEAREST);im=Image.new('P',(64,64));im.paste(top,(2,12+round(24*(1-scale))));a=np.array(im)
 if f<4:small=im.resize((44,44),Image.Resampling.NEAREST);im=Image.new('P',(64,64));im.paste(small,(10,16));a=np.array(im)
 frames.append(bytes(packed(Image.fromarray(np.hstack([a[:32],a[32:]]),'P'))));masks.append(np.packbits(a!=0,axis=1).tobytes());yy,xx=np.where(a);bounds +=[xx.min(),yy.min(),xx.max(),yy.max()];sheet.paste(rgb(a,pal),(f*64,64))
(A/'highwayMoth.pic').write_bytes(b''.join(frames));(A/'highwayMothMask.bin').write_bytes(b''.join(masks));(A/'highwayMothBounds.bin').write_bytes(bytes(bounds));sheet.save(A/'airborne-v096.png')
# Permanent wreck: crush saucer, rotate onto side; torn hull exposes frame ribs.
pal=(A/'bossPals.pal').read_bytes()[160:192];raw=unpack((A/'boss5.pic').read_bytes()[:6144],128,96);im=Image.fromarray(raw,'P');yy,xx=np.where(raw);im=im.crop((xx.min(),yy.min(),xx.max()+1,yy.max()+1)).resize((86,37),Image.Resampling.NEAREST).rotate(-24,resample=Image.Resampling.NEAREST,expand=True);a=np.array(im);d=ImageDraw.Draw(im)
d.polygon([(im.width//2-4,10),(im.width//2+9,12),(im.width//2+1,27),(im.width//2+14,36),(im.width//2-6,31)],fill=1);d.line((im.width//2-4,12,im.width//2+1,27,im.width//2+13,35),fill=7,width=2);wreck=Image.new('P',(128,96));wreck.paste(im,(10,96-im.height));(A/'wreck096.pic').write_bytes(bytes(packed(wreck)));rgb(np.array(wreck),pal).resize((512,384),Image.Resampling.NEAREST).save(A/'wreck-v096.png')
print('textured props,7 entrance sizes, highway-only drone/moth and mangled side-on wreck exported')
