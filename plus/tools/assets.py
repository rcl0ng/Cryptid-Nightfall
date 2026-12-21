"""Compile original HD art to JPEG color + lossless alpha runtime textures.

Grid extraction, transparent-pixel cleanup and texture encoding are asset
import operations. Original generated paintings remain unchanged in source/.
"""
from pathlib import Path
import argparse,json,hashlib,re
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageOps
from scipy import ndimage

ROOT=Path(__file__).resolve().parents[1];SRC=ROOT/'assets/source';OUT=ROOT/'assets/art';OUT.mkdir(exist_ok=True)
manifest={}

def emit(name,im,grid=None):
 im=im.convert('RGBA');a=np.array(im);alpha=a[:,:,3]
 # Extrapolate edge colors beneath transparent texels to avoid JPEG fringes.
 rgb=a[:,:,:3].copy();mask=alpha>16
 if mask.any() and not mask.all():
  dist,inds=ndimage.distance_transform_edt(~mask,return_indices=True)
  rgb[~mask]=0;edge=(~mask)&(dist<=5);rgb[edge]=rgb[inds[0][edge],inds[1][edge]]
 Image.fromarray(rgb).save(OUT/(name+'.jpg'),quality=92,subsampling=0,optimize=True)
 if not (alpha==255).all():Image.fromarray(alpha).save(OUT/(name+'.alpha.png'),optimize=True)
 else:(OUT/(name+'.alpha.png')).unlink(missing_ok=True)
 manifest[name]=dict(width=im.width,height=im.height,grid=grid,source_sha256=hashlib.sha256((SRC/(name+'.png')).read_bytes()).hexdigest() if (SRC/(name+'.png')).exists() else None)

def bunker_entry(p):
 # This is one continuous alpha facade, not a 16-cell entrance atlas or a
 # full-screen painting. Preserve its authored dimensions and runtime key.
 im=Image.open(p).convert('RGBA');name='bunker-entry'
 im.convert('RGB').save(OUT/(name+'.jpg'),quality=94,subsampling=0,optimize=True)
 im.getchannel('A').save(OUT/(name+'.alpha.png'),optimize=True)
 manifest[name]=dict(width=im.width,height=im.height,grid=[1,1],source_sha256=hashlib.sha256(p.read_bytes()).hexdigest())

def atlas(p,cols=4,rows=4):
 im=Image.open(p).convert('RGBA');w,h=im.size;cell=384
 out=Image.new('RGBA',(cols*cell,rows*cell));issues=[]
 # Atlas extraction follows the actual silhouettes. Generated rows can drift
 # by a few pixels; fixed fractional cuts would sever heads or hands.
 pieces=None
 if p.stem.startswith(('enemy-','boss-','morph-','guard-slide','entrance-','ufo-crash')):
  arr=np.array(im);mask=arr[:,:,3]>48
  labels,n=ndimage.label(ndimage.binary_dilation(mask,iterations=2))
  sizes=np.bincount(labels[mask],minlength=n+1);sizes[0]=0
  ids=np.argsort(sizes)[-(cols*rows):]
  comps=[]
  for k in ids:
   if sizes[k]<150:continue
   ys,xs=np.where(labels==k);comps.append((float(ys.mean()),float(xs.mean()),int(xs.min()),int(ys.min()),int(xs.max()+1),int(ys.max()+1)))
  if len(comps)==cols*rows:
   ordered=[]
   comps.sort()
   for r in range(rows):ordered.extend(sorted(comps[r*cols:(r+1)*cols],key=lambda q:q[1]))
   if all(abs(ordered[r*cols+c][1]-(c+.5)*w/cols)<w/cols*.65 for r in range(rows) for c in range(cols)):
    maximum=max(max(q[4]-q[2],q[5]-q[3]) for q in ordered)
    pieces=[]
    for q in ordered:
     _,_,x0,y0,x1,y1=q
     piece=im.crop((max(0,x0-3),max(0,y0-3),min(w,x1+3),min(h,y1+3)))
     scale=(cell-24)/(maximum+6);piece=piece.resize((max(1,round(piece.width*scale)),max(1,round(piece.height*scale))),Image.Resampling.LANCZOS)
     framed=Image.new('RGBA',(cell,cell));framed.alpha_composite(piece,((cell-piece.width)//2,cell-10-piece.height));pieces.append(framed)

 for r in range(rows):
  for c in range(cols):
   piece=pieces[r*cols+c] if pieces else im.crop((round(c*w/cols),round(r*h/rows),round((c+1)*w/cols),round((r+1)*h/rows)))
   a=np.array(piece);mask=a[:,:,3]>32
   labels,n=ndimage.label(ndimage.binary_dilation(mask,iterations=1));sizes=np.bincount(labels[mask],minlength=n+1);sizes[0]=0
   if not n or sizes.max()<60:issues.append(dict(frame=r*cols+c,error='empty'));continue
   main=int(sizes.argmax());body=labels==main;yy,xx=np.where(body);box=(xx.min(),yy.min(),xx.max()+1,yy.max()+1)
   keep=body.copy()
   for k in range(1,n+1):
    if k==main or sizes[k]<max(8,sizes[main]*.003):continue
    ys,xs=np.where(labels==k)
    gap=max(box[0]-xs.max(),xs.min()-box[2],box[1]-ys.max(),ys.min()-box[3],0)
    if gap<max(5,piece.height*.03):keep|=labels==k
   a[:,:,3][~keep]=0;a[a[:,:,3]<8]=0
   source_box=Image.fromarray(a).getbbox()
   if source_box and not pieces and (source_box[0]<1 or source_box[1]<1 or source_box[2]>piece.width-1 or source_box[3]>piece.height-1):issues.append(dict(frame=r*cols+c,error='source touches cell edge',bounds=source_box))
   # One scale for all cells preserves limb and stance proportions.
   size=(round(piece.width*min((cell-16)/piece.width,(cell-16)/piece.height)),round(piece.height*min((cell-16)/piece.width,(cell-16)/piece.height)))
   piece=Image.fromarray(a).resize(size,Image.Resampling.LANCZOS)
   out.alpha_composite(piece,(c*cell+(cell-size[0])//2,r*cell+(cell-size[1])//2))
 emit(p.stem,out,[cols,rows]);return issues

def font():
 fpath='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
 f=ImageFont.truetype(fpath,48);im=Image.new('RGBA',(16*64,6*64));d=ImageDraw.Draw(im);width=[]
 for i in range(96):
  ch=chr(32+i);x=i%16*64;y=i//16*64;d.text((x+4,y+2),ch,font=f,fill='white',stroke_width=0);width.append(round(f.getlength(ch)))
 emit('font',im,[16,6]);(ROOT/'src/font_widths.inc').write_text('static const unsigned char font_widths[96]={'+','.join(map(str,width))+'};\n')
 num=Image.new('RGBA',(12*64,80));d=ImageDraw.Draw(num);nf=ImageFont.truetype(fpath,58)
 for i,ch in enumerate('0123456789+-'):
  d.text((i*64+8,-1),ch,font=nf,fill=(248,238,197),stroke_width=4,stroke_fill=(8,12,16))
 emit('score-digits',num,[12,1])

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--only',nargs='*');args=ap.parse_args();issues={}
 old=OUT/'manifest.json'
 if old.exists():manifest.update(json.loads(old.read_text()).get('textures',{}))
 font()
 for p in sorted(SRC.glob('*.png')):
  name=p.stem
  if name=='style-a-approved' or (args.only and name not in args.only):continue
  if name=='bunker-entry-v04':bunker_entry(p)
  elif re.match(r'(enemy|boss)-\d',name):issues[name]=atlas(p,6,4) if ('sweep' in name or (name.startswith('boss-') and name.endswith('-extra'))) else atlas(p)
  elif name.startswith(('props','effects','weapons','water','morph-','entrance-','ufo-crash','roadside')) or name=='guard-slide':issues[name]=atlas(p)
  elif name=='feedback-damaged':
   im=Image.open(p).convert('RGBA');box=im.getbbox();im=im.crop(box) if box else im;im.thumbnail((1120,400),Image.Resampling.LANCZOS);emit(name,im)
  elif name=='road-materials':
   emit(name,Image.open(p).resize((1024,1024),Image.Resampling.LANCZOS),[2,2])
  elif name.startswith(('scene-snes-','ending-')):
   im=ImageOps.fit(Image.open(p).convert('RGB'),(1920,1080),method=Image.Resampling.LANCZOS);emit(name,im)
  else:
   im=Image.open(p).convert('RGB');im=im.resize((2560,1080) if name.endswith(('-1','-2')) else (1920,1080),Image.Resampling.LANCZOS);emit(name,im)
 (OUT/'manifest.json').write_text(json.dumps(dict(format='JPEG RGB92 + PNG lossless alpha',textures=manifest),indent=2))
 (ROOT/'qa/art-import.json').write_text(json.dumps(issues,indent=2));print('Runtime textures:',len(manifest),'source edge observations:',sum(map(len,issues.values())))

if __name__=='__main__':main()
