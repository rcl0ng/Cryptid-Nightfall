"""Native mutant Vesper editor, standalone ending panel, opaque dialogue tile."""
from native_codec import *
from convert_art import packed,encode
import struct,random
src=Image.open(A/'vesper-reference-v092.png').convert('RGBA');ar=np.array(src);pixels=ar[ar[:,:,3]>=160,:3][::4]
q=Image.fromarray(pixels[None,:,:],'RGB').quantize(colors=15,method=Image.Quantize.MEDIANCUT);pal=q.getpalette()[:45];cols=[tuple(pal[j:j+3]) for j in range(0,45,3)];cols=sorted(cols,key=lambda c:sum(v*w for v,w in zip(c,[.21,.72,.07])))
(A/'form.pal').write_bytes(b'\0\0'+b''.join(struct.pack('<H',(r>>3)|((g>>3)<<5)|((b>>3)<<10)) for r,g,b in cols))
def cell(col,row,w,h):
 im=src.crop((col*src.width//2,row*src.height//2,(col+1)*src.width//2,(row+1)*src.height//2));im=im.crop(im.getchannel('A').getbbox());scale=min(w/im.width,h/im.height);im=im.resize((round(im.width*scale),round(im.height*scale)),Image.Resampling.LANCZOS);ar=np.array(im)
 diff=ar[:,:,:3].astype(float)[:,:,None,:]-np.array(cols)[None,None,:,:];ix=1+np.argmin(np.sum(diff*diff,axis=3),axis=2);ix[ar[:,:,3]<160]=0
 out=Image.new('P',(128,96));out.paste(Image.fromarray(ix.astype('uint8'),'P'),((128-im.width)//2,96-im.height));return out
frames=[cell(0,0,112,88+j%2) for j in range(4)]+[cell(1,0,116,92),cell(0,1,120,92),cell(1,1,116,90),cell(1,1,128,96)]
for f in range(6):
 im=Image.new('P',(128,96));body=frames[0].crop((0,0,128,96));h=96-f*9;body=body.resize((128,h),Image.Resampling.NEAREST);im.paste(body,(0,96-h));a=np.array(im);rng=np.random.default_rng(9200+f);a[rng.random(a.shape)<f*.11]=0;frames.append(Image.fromarray(a,'P'))
# Reuse duplicate logical poses instead of consuming extra ROM banks.
for dst,srcframe in [(1,0),(2,0),(3,0),(9,8),(11,10),(12,13)]:frames[dst]=frames[srcframe].copy()
bounds=bytearray();sheet=Image.new('RGB',(128*4,96*4),(7,10,18))
for f,im in enumerate(frames):
 (A/f'form{f}.pic').write_bytes(bytes(packed(im)));yy,xx=np.where(np.array(im));bounds.extend([int(xx.min()),int(yy.min()),int(xx.max()),int(yy.max())]);sheet.paste(rgb(np.array(im),(A/'form.pal').read_bytes()),(f%4*128,f//4*96))
(A/'formBounds.bin').write_bytes(bounds);sheet.save(A/'vesper-poses-v092.png')
# Reuse the existing ending hero art, replace the two menu panels with one box.
raw=(A/'scene36.pic').read_bytes();mp=(A/'scene36.map').read_bytes();pal=(A/'scene36.pal').read_bytes();im=Image.new('RGB',(256,224))
for y in range(28):
 for x in range(32):
  v=struct.unpack_from('<H',mp,(y*32+x)*2)[0];im.paste(rgb(unpack(raw[(v&1023)*32:(v&1023)*32+32],8,8),pal[((v>>10)&7)*32:]),(x*8,y*8))
d=ImageDraw.Draw(im);d.rectangle((0,152,255,223),fill=(6,9,15));d.rounded_rectangle((8,152,247,215),radius=5,fill=(12,28,36),outline=(152,169,140),width=1);encode(39,im)
# Tile 253 was unused. An opaque native UI tile makes in-arena dialogue legible.
(A/'dialogFill.pic').write_bytes(bytes(packed(Image.new('P',(8,8),5))))
print('PASS v0.9.2 mutant form, native palette, death frames, ending panel and dialogue tile')

(A/'roadOffsets092.bin').write_bytes(b''.join(struct.pack('<H',i*100) for i in range(64)))
