from pathlib import Path
from PIL import Image,ImageDraw,ImageEnhance
import struct,numpy as np

P=Path(__file__).resolve().parents[1]/'assets'
def packed(im):
 a=np.asarray(im,dtype=np.uint8);out=bytearray()
 for ty in range(0,im.height,8):
  for tx in range(0,im.width,8):
   tile=a[ty:ty+8,tx:tx+8]
   for k0 in (0,2):
    for y in range(8):
     for k in (k0,k0+1):out.append(sum(int((tile[y,x]>>k)&1)<<(7-x) for x in range(8)))
 return out

def encode(n,src):
 w=src.width;out=np.zeros((224,w),dtype=np.uint8);pal=[]
 for band in range(7):
  q=src.crop((0,band*32,w,band*32+32)).quantize(colors=15,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
  qp=q.getpalette()+[0]*768;colors=[tuple(qp[i*3:i*3+3]) for i in range(15)];order=sorted(range(15),key=lambda i:sum(colors[i][j]*[.21,.72,.07][j] for j in range(3)))
  remap=np.zeros(256,dtype=np.uint8)
  for j,i in enumerate(order):remap[i]=j+1
  pal+=[(0,0,0)]+[colors[i] for i in order];out[band*32:band*32+32]=remap[np.asarray(q)]
 tiles=np.array([out[y:y+8,x:x+8].reshape(64) for y in range(0,224,8) for x in range(0,w,8)],dtype=np.float32)
 uniq,inv=np.unique(tiles,axis=0,return_inverse=True)
 proto=uniq.astype(np.uint8);labels=inv
 raw=b''.join(packed(Image.fromarray(t.reshape(8,8),'P')) for t in proto)
 grid=np.zeros((32,w//8),dtype=np.uint16);preview=Image.new('RGB',(w,224));pixels=preview.load()
 for i,l in enumerate(labels):
  ty=i//(w//8);tx=i%(w//8);grid[ty,tx]=int(l)|((ty//4)<<10)
  tile=proto[l].reshape(8,8)
  for y in range(8):
   for x in range(8):pixels[tx*8+x,ty*8+y]=pal[(ty//4)*16+int(tile[y,x])]
 # SNES 64-wide maps are two consecutive 32x32 screen blocks.
 mp=b''.join(grid[:,x:x+32].astype('<u2').tobytes() for x in range(0,w//8,32))
 if w==512:
  # Each 8px column is 28 contiguous tiles; stream 32 right-half columns
  # into a 36-column VRAM cache while the 64-column map scrolls.
  cols=[b''.join(packed(Image.fromarray(out[y:y+8,x:x+8],'P')) for y in range(0,224,8)) for x in range(0,512,8)]
  raw=b''.join(cols[:32]);(P/f'route{6+n-20 if n>=20 else n-9 if n>=12 else n}.pic').write_bytes(b''.join(cols[32:]))
  for y in range(28):
   for x in range(64):grid[y,x]=(x%36)*28+y|((y//4)<<10)
  mp=b''.join(grid[:,x:x+32].astype('<u2').tobytes() for x in [0,32])
 (P/f'scene{n}.pic').write_bytes(raw);(P/f'scene{n}.map').write_bytes(mp);(P/f'scene{n}.pal').write_bytes(b''.join(struct.pack('<H',(r>>3)|((g>>3)<<5)|((b>>3)<<10)) for r,g,b in pal));preview.save(P/f'scene{n}.png');print(n,len(raw),len(mp),flush=True)

def main():
 atlas=Image.open(P/'original/routes-v04.png').convert('RGB');w,h=atlas.size
 for i in range(6):
  im=atlas.crop(((i%2)*w//2,(i//2)*h//3,(i%2+1)*w//2,(i//2+1)*h//3)).resize((512,224),Image.Resampling.LANCZOS);d=ImageDraw.Draw(im);d.rectangle((0,0,511,15),fill=(6,9,14));d.rectangle((0,198,511,223),fill=(8,12,18));encode(i//2 if i%2==0 else 12+i//2,im)
 hero=Image.open(P/'original/hero-chapters.png').convert('RGB');w,h=hero.size;scenes=[]
 for row in range(2):
  for col in range(3):
   crop=hero.crop((col*w//3,row*h//2,(col+1)*w//3,(row+1)*h//2));top=int([.16,.11,.24,.18,.04,.08][row*3+col]*crop.height);crop=crop.crop((0,top,crop.width,top+int(crop.width*170/256)));im=Image.new('RGB',(256,224),(7,11,17));im.paste(crop.resize((256,170),Image.Resampling.LANCZOS),(0,18));d=ImageDraw.Draw(im);d.rectangle((0,154,255,223),fill=(8,12,18));d.line((8,154,247,154),fill=(95,112,119));scenes.append(im);encode(3+row*3+col,im)
 def menu(n,count,heroIndex=0):
  im=ImageEnhance.Brightness(scenes[heroIndex]).enhance(.85)
  # Restore the artwork below the old dialogue panel for an open splash.
  crop=hero.crop((0,0,w//3,h//2)) if False else None
  for k in range(count):
   x=8+(k%2)*124 if count>3 else 8;y=152+(k//2 if count>3 else k)*24;bw=116 if count>3 else 240
   d=ImageDraw.Draw(im);d.rounded_rectangle((x+1,y+2,x+bw,y+20),radius=6,fill=(1,4,8));d.rounded_rectangle((x,y,x+bw-1,y+19),radius=6,fill=(20,37,44),outline=(142,154,134),width=1);d.line((x+7,y+2,x+bw-8,y+2),fill=(196,164,90))
  encode(n,im)
 menu(9,3);menu(10,3);menu(11,6);menu(15,4);menu(16,6);menu(17,2,3);menu(18,3,3);menu(19,2)
 # New campaign routes and their arrival/debrief panels.
 atlas=Image.open(P/'original/chapters4-7-v06.png').convert('RGB');w,h=atlas.size
 for row in range(4):
  for col in range(2):
   im=atlas.crop((col*w//2,row*h//4,(col+1)*w//2,(row+1)*h//4)).resize((512,224),Image.Resampling.LANCZOS);d=ImageDraw.Draw(im);d.rectangle((0,0,511,15),fill=(6,9,14));d.rectangle((0,198,511,223),fill=(8,12,18));encode(20+row*2+col,im)
 heroNew=Image.open(P/'original/heroes4-7-v06.png').convert('RGB');w,h=heroNew.size
 for row in range(4):
  for col in range(2):
   crop=heroNew.crop((col*w//2,row*h//4,(col+1)*w//2,(row+1)*h//4));im=Image.new('RGB',(256,224),(7,11,17));im.paste(crop.resize((256,170),Image.Resampling.LANCZOS),(0,18));d=ImageDraw.Draw(im);d.rectangle((0,154,255,223),fill=(8,12,18));d.line((8,154,247,154),fill=(95,112,119));encode(28+row*2+col,im)
 end=im.copy();d=ImageDraw.Draw(end)
 for j in range(2):d.rounded_rectangle((8,152+j*24,247,171+j*24),radius=6,fill=(20,37,44),outline=(142,154,134))
 encode(36,end)
if __name__=='__main__':main()
