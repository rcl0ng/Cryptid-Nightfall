"""Native sprite editor/exporter: wing-only moths, saucer drones, sand crab,
transformation intermediates, road props, and GAME OVER sprite."""
from native_codec import *
from convert_art import packed,encode
from PIL import ImageFont
import struct,math
R=A/'reference095';R.mkdir(exist_ok=True)
def original(n):
 p=R/n
 if not p.exists():p.write_bytes((A/n).read_bytes())
 return p.read_bytes()
def save(n,im):(A/n).write_bytes(bytes(packed(im)))
def mask(im):return np.packbits(np.asarray(im)!=0,axis=1).tobytes()
def bounds(im):
 yy,xx=np.where(np.array(im));return bytes([int(xx.min()),int(yy.min()),int(xx.max()),int(yy.max())])
# Author airborne silhouettes, using original indexed palette slots.
actorbounds=bytearray(original('actorBounds.bin'));growthbounds=bytearray(original('growBounds.bin'));wide=bytearray(original('growWide.bin'));sheet=Image.new('RGB',(512,160),(5,9,17))
for k in [14,17]:
 pal=(A/'actorPals.pal').read_bytes()[k*32:k*32+32];colors=[]
 for j in range(16):
  z=int.from_bytes(pal[j*2:j*2+2],'little');colors.append((z&31,(z>>5)&31,(z>>10)&31))
 ids=sorted(range(1,16),key=lambda j:sum(colors[j]));dark,shade,light,bright=ids[1],ids[5],ids[10],ids[-1]
 def design(f,w=64,h=64):
  im=Image.new('P',(64,64));d=ImageDraw.Draw(im);flap=[-8,-3,4,8,4,-3][f%6]
  if k==17:
   d.polygon([(29,28),(16,14+flap),(2,8+flap),(6,40),(18,34),(28,45)],fill=shade,outline=dark)
   d.polygon([(35,28),(48,14+flap),(61,8+flap),(57,40),(45,34),(35,45)],fill=shade,outline=dark)
   for x in [10,18,45,53]:d.line((x,22+flap,32,38),fill=light)
   d.ellipse((27,19,36,43),fill=light,outline=dark);d.ellipse((26,13,37,25),fill=shade,outline=dark)
   d.line((28,15,25,7),fill=bright);d.line((35,15,38,7),fill=bright);d.point((29,19),fill=bright);d.point((34,19),fill=bright)
  else:
   d.ellipse((18,17,46,37),fill=shade,outline=dark);d.ellipse((21,19,42,34),fill=light);d.ellipse((3,27,60,46),fill=shade,outline=dark);d.ellipse((6,27,57,39),fill=light,outline=dark)
   d.arc((10,30,53,43),0,180,fill=bright,width=2)
   for x in [13,25,37,49]:d.ellipse((x,36,x+3,39),fill=bright)
   d.ellipse((25,43,38,48),fill=dark);d.ellipse((29,44,34,47),fill=bright)
   if f%8>=6:d.arc((20,44,43,57),0,180,fill=bright,width=2)
  return im
 frames=[];raw=bytearray();masks=bytearray()
 for f in range(16):
  im=design(f%8)
  if f<8:
   small=im.resize((44,44),Image.Resampling.NEAREST);im=Image.new('P',(64,64));im.paste(small,(10,18))
  frames.append(im);ar=np.array(im);strip=Image.fromarray(np.hstack([ar[:32],ar[32:]]),'P');raw+=bytes(packed(strip));masks+=mask(im);actorbounds[(k*16+f)*4:(k*16+f+1)*4]=bounds(im)
 (A/f'actor{k}.pic').write_bytes(raw);(A/f'mask{k}.bin').write_bytes(masks)
 # Consistent wing-only/leg-free growth for every possible encounter of these kinds.
 wide[k]=1;g=[];gm=[]
 for f in range(12):
  im=Image.new('P',(96,64));s=design(7).resize((48+f*4,32+f*2),Image.Resampling.NEAREST);im.paste(s,((96-s.width)//2,64-s.height));pad=Image.new('P',(128,64));pad.paste(im,(0,0));g.append(bytes(packed(pad)));gm.append(mask(im));growthbounds[(k*12+f)*4:(k*12+f+1)*4]=bounds(im)
 (A/f'grow{k}.pic').write_bytes(b''.join(g[:6]));(A/f'growB{k}.pic').write_bytes(b''.join(g[6:]));(A/f'growmask{k}.bin').write_bytes(b''.join(gm[:6]));(A/f'growmaskB{k}.bin').write_bytes(b''.join(gm[6:]))
 for f in range(8):sheet.paste(rgb(np.array(frames[f+8]),pal),(f*64,(k==17)*80))
(A/'actorBounds.bin').write_bytes(actorbounds);(A/'growBounds.bin').write_bytes(growthbounds);(A/'growWide.bin').write_bytes(wide);sheet.save(A/'airborne-v095.png')
# Sand crab: derive every live pose from the SAME sand-crab body, avoiding sea-crab alternate art.
bb=bytearray(original('bossBounds.bin'));raw=original('boss3.pic');base=Image.fromarray(unpack(raw[:6144],128,96),'P');ar=np.array(base);yy,xx=np.where(ar);body=base.crop((int(xx.min()),int(yy.min()),int(xx.max()+1),int(yy.max()+1)))
frames=[]
for f in range(14):
 im=Image.new('P',(128,96));w,h=(86,72) if f<4 else (90,80) if f<6 else (110,88) if f==6 else (128,96) if f==7 else (86,max(12,70-(f-8)*10));s=body.resize((w,h),Image.Resampling.NEAREST);im.paste(s,(0,96-h))
 if f in [4,5]:
  # Separate raised claws/casting hands retain sand armour texture.
  claw=body.crop((0,body.height//3,body.width//3,body.height)).rotate(-40,resample=Image.Resampling.NEAREST,expand=True).resize((28,40),Image.Resampling.NEAREST);im.paste(claw,(0,14),claw.point(lambda x:255 if x else 0).convert('L'));im.paste(claw.transpose(Image.Transpose.FLIP_LEFT_RIGHT),(62,14),claw.point(lambda x:255 if x else 0).convert('L'))
 frames.append(im);bb[(3*14+f)*4:(3*14+f+1)*4]=bounds(im)
for name,lo,hi in [('boss',0,4),('bossB',4,8),('bossDead',8,12),('bossDeadB',12,14)]:(A/f'{name}3.pic').write_bytes(b''.join(bytes(packed(im)) for im in frames[lo:hi]))
(A/'bossBounds.bin').write_bytes(bb)
# Mutating human: three unique intermediate silhouette/texture frames + original + final.
human=Image.fromarray(unpack((A/'boss6.pic').read_bytes()[:6144],128,96),'P');mut=Image.fromarray(unpack((A/'form0.pic').read_bytes(),128,96),'P');hp=(A/'bossPals.pal').read_bytes()[192:224];fp=(A/'form.pal').read_bytes();colors=np.array(rgb(np.arange(16,dtype=np.uint8).reshape(1,16),fp))[0];ha=np.array(rgb(np.array(human),hp));hi=1+np.argmin(((ha[:,:,None,:].astype(float)-colors[None,None,1:,:])**2).sum(axis=3),axis=2);hi[np.array(human)==0]=0;mb=bytearray();morphsheet=Image.new('RGB',(128*5,96))
morphsheet.paste(rgb(hi.astype('uint8'),fp),(0,0))
for f in range(3):
 q=(f+1)/4;ww=round(96+32*q);humanwide=Image.fromarray(hi.astype('uint8'),'P').resize((ww,96),Image.Resampling.NEAREST);hh=Image.new('P',(128,96));hh.paste(humanwide,((128-ww)//2,0));a=np.array(hh);m=np.array(mut);yy,xx=np.indices(a.shape);sel=((xx*7+yy*11)%16)<round(q*16);a[sel]=m[sel];im=Image.fromarray(a,'P');save(f'morph{f}.pic',im);mb+=bounds(im);morphsheet.paste(rgb(a,fp),((f+1)*128,0))
(A/'morphBounds.bin').write_bytes(mb);morphsheet.paste(rgb(np.array(mut),fp),(512,0));morphsheet.save(A/'transformation-v095.png')
# Pale hit palette preserves index0 transparency.
(A/'paleBoss.pal').write_bytes(b'\0\0'+struct.pack('<H',0x6f7b)*15)
# Roadside strip at OBJ tiles192..255, the gap BETWEEN boss double buffers.
colors=[(0,0,0),(3,9,7),(5,19,9),(12,26,13),(28,30,26),(12,10,8),(22,22,19),(7,8,10),(14,16,18),(24,20,9),(30,26,16),(4,5,6),(17,8,5),(27,12,4),(12,20,22),(26,30,31)]
(A/'roadsidePal.pal').write_bytes(b''.join(struct.pack('<H',r|(g<<5)|(b<<10)) for r,g,b in colors));im=Image.new('P',(128,32));d=ImageDraw.Draw(im)
d.rectangle((5,4,26,17),fill=2,outline=4);d.text((8,6),'CBI',font=ImageFont.load_default(),fill=4);d.rectangle((9,18,10,31),fill=6);d.rectangle((23,18,24,31),fill=6)
d.rectangle((47,17,50,31),fill=5)
for y,w in [(1,6),(6,10),(12,14)]:d.polygon([(48,y),(48-w,y+12),(48+w,y+12)],fill=2,outline=1)
# 64x32 base entrance, blast doors part to reveal a dark central tunnel.
d.polygon([(64,31),(70,7),(81,2),(111,2),(122,7),(127,31)],fill=8,outline=6);d.rectangle((78,10,113,31),fill=11);d.rectangle((80,11,86,31),fill=6);d.rectangle((106,11,111,31),fill=6);d.rectangle((88,7,104,9),fill=2);d.line((91,8,101,8),fill=4)
save('roadside.pic',im);rgb(np.array(im),(A/'roadsidePal.pal').read_bytes()).resize((512,128),Image.Resampling.NEAREST).save(A/'roadside-v095.png')
# Native GAME OVER stamp in four32px OBJs, separate from the menu text.
im=Image.new('P',(128,32));d=ImageDraw.Draw(im);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',20);d.rounded_rectangle((0,0,127,31),radius=3,fill=1,outline=4);d.text((8,3),'GAME OVER',font=font,fill=4,stroke_width=0);save('gameover.pic',im)
# Black dialogue tile; same native glyph alpha and black band on every story page.
save('dialogFill.pic',Image.new('P',(8,8),2))
print('PASS v0.9.5 native airborne sprites, sand crab consistency, morphs, pale palette, props, gameover stamp')

# Preserve original mothmen elsewhere; export a compact highway-only variant.
raw=(A/'actor17.pic').read_bytes();pal=(A/'actorPals.pal').read_bytes();cols=np.array(rgb(np.arange(16,dtype=np.uint8).reshape(1,16),pal[32:64]))[0].astype(float);op=np.array(rgb(np.arange(16,dtype=np.uint8).reshape(1,16),pal[17*32:18*32]))[0].astype(float);lookup=1+np.argmin(((op[:,None,:]-cols[None,1:,:])**2).sum(axis=2),axis=1);lookup[0]=0
out=bytearray();masks=bytearray();bounds=bytearray()
for f in [0,1,2,3,8,9,10,11]:
 st=unpack(raw[f*2048:(f+1)*2048],128,32);ar=np.vstack([st[:,:64],st[:,64:]]);ar=lookup[ar].astype('uint8');st=np.hstack([ar[:32],ar[32:]]);out+=bytes(packed(Image.fromarray(st,'P')));masks+=np.packbits(ar!=0,axis=1).tobytes();yy,xx=np.where(ar);bounds+=bytes([int(xx.min()),int(yy.min()),int(xx.max()),int(yy.max())])
(A/'highwayMoth.pic').write_bytes(out);(A/'highwayMothMask.bin').write_bytes(masks);(A/'highwayMothBounds.bin').write_bytes(bounds)
# Preserve all other chapters' parasite and growth art.
for name in ['actor17.pic','mask17.bin','grow17.pic','growB17.pic','growmask17.bin','growmaskB17.bin']:(A/name).write_bytes((A/'reference095'/name).read_bytes()) if (A/'reference095'/name).exists() else None
# Initial editor did not back up growth; original release is authoritative.
old=A/'reference095'
for name in ['grow17.pic','growB17.pic','growmask17.bin','growmaskB17.bin']:(A/name).write_bytes((old/name).read_bytes())
for name,lo,hi in [('actorBounds.bin',17*16*4,18*16*4),('growBounds.bin',17*12*4,18*12*4),('growWide.bin',17,18)]:
 b=bytearray((A/name).read_bytes());b[lo:hi]=(old/name).read_bytes()[lo:hi];(A/name).write_bytes(b)
