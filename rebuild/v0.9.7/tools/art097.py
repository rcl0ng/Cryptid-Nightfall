"""Deterministic indexed sprite editing and two ending compositions for v0.9.7."""
from native_codec import *
from convert_art import packed,encode
import shutil,math,struct
R=A/'reference097';R.mkdir(exist_ok=True)
def original(n):
    p=R/n
    if not p.exists():shutil.copy2(A/n,p)
    return p.read_bytes()
def paste(dest,part,xy):
    dest.paste(part,xy,Image.fromarray(((np.asarray(part)!=0)*255).astype('uint8'),'L'))
def field_image(raw):
    q=unpack(raw,128,32);return Image.fromarray(np.vstack([q[:,:64],q[:,64:]]),'P')
def field_bytes(im):
    q=np.array(im);return bytes(packed(Image.fromarray(np.hstack([q[:32],q[32:]]),'P')))
def bounds(im):
    yy,xx=np.where(np.asarray(im));assert len(xx);return bytes([xx.min(),yy.min(),xx.max(),yy.max()])
def articulated(im,phase,flying=False):
    out=Image.new('P',im.size);a=np.asarray(im);yy,xx=np.where(a);assert len(xx)
    x0,y0,x1,y1=xx.min(),yy.min(),xx.max()+1,yy.max()+1;cx=(x0+x1)//2
    swing=[0,1,1,0,-1,-1][phase];bob=[0,-1,0,1,0,-1][phase]
    if flying:
        paste(out,im.crop((cx-7,y0,cx+7,y1)),(cx-7,y0+bob))
        for side,(l,r) in enumerate([(x0,cx-7),(cx+7,x1)]):
            if r<=l:continue
            part=im.crop((l,y0,r,y1));q=part.rotate(swing*(17 if side else -17),Image.Resampling.NEAREST,expand=False)
            paste(out,q,(l,y0+bob))
    else:
        cut=y0+(y1-y0)*3//5;paste(out,im.crop((x0,y0,x1,cut)),(x0,y0+bob))
        for side,(l,r) in enumerate([(x0,cx),(cx,x1)]):
            q=im.crop((l,cut,r,y1));q=q.rotate(swing*(14 if side else -14),Image.Resampling.NEAREST,expand=False)
            paste(out,q,(l+(swing*2 if side else -swing*2),cut+bob))
    return out
ab=bytearray(original('actorBounds.bin'));preview=Image.new('RGB',(64*6,64*5),(5,8,12))
for k in range(18):
    raw=original(f'actor{k}.pic');fs=[field_image(raw[f*2048:(f+1)*2048]) for f in range(16)]
    for bank in [0,8]:
        for f in range(6):fs[bank+f]=articulated(field_image(raw[bank*2048:(bank+1)*2048]),f,k==1 or k==3 or k>=14)
    (A/f'actor{k}.pic').write_bytes(b''.join(field_bytes(im) for im in fs))
    (A/f'mask{k}.bin').write_bytes(b''.join(np.packbits(np.array(im)!=0,axis=1).tobytes() for im in fs))
    for f,im in enumerate(fs):ab[(k*16+f)*4:(k*16+f+1)*4]=bounds(im)
    if k<5:
        for f in range(6):preview.paste(rgb(np.array(fs[f]),(A/'actorPals.pal').read_bytes()[k*32:(k+1)*32]),(f*64,k*64))
(A/'actorBounds.bin').write_bytes(ab)
for name in ['highwayMoth','highwaySaucer']:
    raw=original(name+'.pic');fs=[];bb=bytearray()
    for bank in [0,4]:
        for f in range(4):
            im=field_image(raw[(bank+f)*2048:(bank+f+1)*2048])
            if name=='highwayMoth':im=articulated(field_image(raw[bank*2048:(bank+1)*2048]),[0,1,3,4][f],True)
            fs.append(im);bb+=bounds(im)
    (A/(name+'.pic')).write_bytes(b''.join(field_bytes(im) for im in fs));(A/(name+'Mask.pic')).unlink(missing_ok=True)
    (A/(name+'Mask.bin')).write_bytes(b''.join(np.packbits(np.array(im)!=0,axis=1).tobytes() for im in fs));(A/(name+'Bounds.bin')).write_bytes(bb)
bb=bytearray(original('bossBounds.bin'));families=[]
for k in range(7):
    frames=[]
    for prefix in ['boss','bossB','bossDead','bossDeadB']:
        raw=original(f'{prefix}{k}.pic');frames.extend(Image.fromarray(unpack(raw[o:o+6144],128,96),'P') for o in range(0,len(raw),6144))
    if k==3:
        base=frames[0];yy,xx=np.where(np.array(base));body=base.crop((xx.min(),yy.min(),xx.max()+1,yy.max()+1))
        frames[:4]=[articulated(base,f) for f in [0,1,3,4]]
        for f in [4,5,6,7]:
            out=Image.new('P',(128,96));q=body.resize(((88 if f==6 else 112) if f>=6 else body.width,80 if f==7 else 72 if f==6 else body.height),Image.Resampling.NEAREST)
            if f<6:
                # Raise the existing claws from the same body/material sheet.
                cw=max(10,q.width//3);top=max(12,q.height//2);paste(out,q,((96-q.width)//2,96-q.height))
                for side in [0,1]:
                    claw=q.crop((0 if not side else q.width-cw,0,cw if not side else q.width,top)).rotate(25 if side else -25,Image.Resampling.NEAREST,expand=True)
                    paste(out,claw,(7 if not side else 80-claw.width,22 if f==4 else 13))
            else:paste(out,q,((128-q.width)//2,96-q.height))
            frames[f]=out
        for f in range(8,14):
            out=Image.new('P',(128,96));q=body.resize((max(10,body.width-(f-8)*9),max(8,body.height-(f-8)*8)),Image.Resampling.NEAREST);paste(out,q,((96-q.width)//2,96-q.height));frames[f]=out
    elif k!=5:
        frames[:4]=[articulated(frames[0],f) for f in [0,1,3,4]]
    else:
        for f in [4,6,7]:frames[f]=frames[0].copy()
        frames[5]=frames[0].copy();d=ImageDraw.Draw(frames[5]);d.ellipse((43,53,55,62),fill=14);d.ellipse((46,55,52,60),fill=15)
    for prefix,lo,hi in [('boss',0,4),('bossB',4,8),('bossDead',8,12),('bossDeadB',12,14)]:
        (A/f'{prefix}{k}.pic').write_bytes(b''.join(bytes(packed(im)) for im in frames[lo:hi]))
    for f,im in enumerate(frames):bb[(k*14+f)*4:(k*14+f+1)*4]=bounds(im)
    families.append(frames)
(A/'bossBounds.bin').write_bytes(bb)
form=[Image.fromarray(unpack((A/f'form{f}.pic').read_bytes(),128,96),'P') for f in range(14)];families.append(form)
anchors=bytearray()
for frames in families:
    for im in frames:
        yy,xx=np.where(np.asarray(im));x0,x1,y0,y1=xx.min(),xx.max(),yy.min(),yy.max()
        chosen=[]
        for fx,fy in [(.20,.40),(.78,.40),(.50,.72)]:
            distance=(xx-(x0+(x1-x0)*fx))**2+(yy-(y0+(y1-y0)*fy))**2
            for x,y in chosen:distance+=np.maximum(0,18-np.sqrt((xx-x)**2+(yy-y)**2))*100
            at=distance.argmin();x,y=int(xx[at]),int(yy[at]);chosen.append((x,y));anchors+=bytes([x,y])
(A/'bossTargets097.bin').write_bytes(anchors)
badge=Image.new('P',(24,24));d=ImageDraw.Draw(badge)
d.polygon([(2,1),(21,1),(23,4),(22,15),(18,20),(12,23),(6,20),(2,15),(0,4)],fill=2)
d.polygon([(3,2),(20,2),(22,5),(20,15),(17,19),(12,22),(7,19),(4,15),(2,5)],fill=15)
d.polygon([(5,4),(18,4),(20,6),(18,14),(15,18),(12,20),(9,18),(6,14),(4,6)],fill=4)
d.line([(3,3),(20,3),(21,5)],fill=1,width=1);d.line([(7,17),(12,20),(17,17)],fill=1)
# Readable tiny CBI lettering engraved in the shield.
for x,rows in [(5,['111','100','100','100','111']),(10,['110','101','110','101','110']),(15,['111','010','010','010','111'])]:
    for y,row in enumerate(rows):
        for dx,z in enumerate(row):
            if z=='1':d.point((x+dx,8+y),fill=1)
smoke=Image.new('P',(16,16));d=ImageDraw.Draw(smoke)
for box in [(1,6,10,15),(6,5,15,14),(4,1,12,11),(0,5,7,12)]:d.ellipse(box,fill=14)
d.ellipse((3,3,10,10),fill=15);d.ellipse((8,7,13,12),fill=6);d.arc((1,7,9,15),40,140,fill=2,width=2)
target=[]
for hp in [2,1]:
    im=Image.new('P',(16,16));d=ImageDraw.Draw(im);d.ellipse((1,1,14,14),outline=6,width=2);d.ellipse((4,4,11,11),outline=4);d.line((0,8,5,8),fill=6);d.line((10,8,15,8),fill=6);d.line((8,0,8,5),fill=6);d.line((8,10,8,15),fill=6)
    if hp==1:d.line([(3,2),(7,6),(5,9),(11,14)],fill=12,width=2)
    target.append(im)
beam=Image.new('P',(16,16));d=ImageDraw.Draw(beam);d.rectangle((1,0,14,15),fill=4);d.rectangle((4,0,11,15),fill=5);d.rectangle((6,0,9,15),fill=6)
def cell(im,n,q):im.paste(q,((n%8)*16,(n//8)*16))
for family in ['field','boss']:
    for k in range(4):
        name=f'{family}Icons063_{k}.pic';im=Image.fromarray(unpack(original(name),128,32),'P')
        if family=='field':
            for n,box in [(7,(0,0,16,16)),(13,(8,0,24,16)),(14,(0,8,16,24))]:cell(im,n,badge.crop(box))
        else:
            cell(im,5,smoke);cell(im,7,target[0]);cell(im,10,target[1]);cell(im,12,beam)
        (A/name).write_bytes(bytes(packed(im)))
im=Image.fromarray(unpack(original('deathIcons096.pic'),128,32),'P');cell(im,5,smoke);(A/'deathIcons096.pic').write_bytes(bytes(packed(im)))
pal=bytearray(original('effects090.pal'))
for i in range(1,16):
    z=5+i*26//15;pal[i*2:i*2+2]=struct.pack('<H',z|z<<5|z<<10)
(A/'smoke097.pal').write_bytes(pal)
hb=bytearray(original('healthbars.pic'));empty=Image.new('P',(8,8));d=ImageDraw.Draw(empty);d.polygon([(1,0),(6,0),(7,2),(6,5),(3,7),(1,5),(0,2)],outline=1)
hb[(153-144)*32:(154-144)*32]=bytes(packed(empty));(A/'healthbars.pic').write_bytes(hb)
# Distinct ending compositions from the game's original illustrated backgrounds.
def scene_rgb(n):
    raw=original(f'scene{n}.pic');tiles=unpack(raw,8,len(raw)//4);mp=original(f'scene{n}.map');pal=original(f'scene{n}.pal');colors=[]
    for i in range(len(pal)//2):
        z=int.from_bytes(pal[i*2:i*2+2],'little');colors.append(((z&31)*255//31,(z>>5&31)*255//31,(z>>10&31)*255//31))
    out=np.zeros((224,256,3),np.uint8)
    for y in range(28):
        for x in range(32):
            t=int.from_bytes(mp[(y*32+x)*2:(y*32+x+1)*2],'little');a=tiles[(t&1023)*8:(t&1023)*8+8]
            if t&0x4000:a=a[:,::-1]
            if t&0x8000:a=a[::-1]
            out[y*8:y*8+8,x*8:x*8+8]=np.array(colors,np.uint8)[((t>>10)&7)*16+a]
    return Image.fromarray(out)
rookie=scene_rgb(35).crop((0,18,256,154)).resize((192,144),Image.Resampling.LANCZOS)
arr=np.asarray(rookie).astype(float);arr[:,:,0]*=1.10;arr[:,:,1]*=1.04;arr[:,:,2]*=.79;rookie=Image.fromarray(np.clip(arr,0,255).astype('uint8'))
partial=scene_rgb(34).crop((0,18,256,154)).resize((192,144),Image.Resampling.LANCZOS);d=ImageDraw.Draw(partial)
d.rectangle((114,91,181,140),fill=(12,17,23),outline=(100,119,123),width=2);d.rectangle((121,99,172,117),fill=(12,59,49));d.line([(126,109),(133,109),(136,102),(140,114),(145,106),(149,109),(169,109)],fill=(96,221,154),width=2)
for x in range(122,176,5):d.line((x,125,x,134),fill=(63,72,76))
for n,panel in [(42,rookie),(43,partial)]:
    im=Image.new('RGB',(256,224));im.paste(panel,(32,0));encode(n,im)
preview.save(A/'enemy-cycles-v097.png');rgb(np.asarray(badge),(A/'ui.pal').read_bytes()).resize((192,192),Image.Resampling.NEAREST).save(A/'badge-v097.png')
print('Native walking/flight cycles, crab poses, body anchors, badge, smoke, beam and ending scenes exported.')
