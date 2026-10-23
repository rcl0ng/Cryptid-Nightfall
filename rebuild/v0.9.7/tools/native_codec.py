from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
A=Path(__file__).resolve().parents[1]/'assets'
def unpack(raw,w,h):
 a=np.zeros((h,w),np.uint8)
 for ty in range(h//8):
  for tx in range(w//8):
   b=raw[(ty*w//8+tx)*32:(ty*w//8+tx+1)*32]
   for y in range(8):
    for x in range(8):a[ty*8+y,tx*8+x]=sum(((b[(k//2)*16+y*2+k%2]>>(7-x))&1)<<k for k in range(4))
 return a

def rgb(a,pal):
 colors=[]
 for i in range(16):
  v=int.from_bytes(pal[i*2:i*2+2],'little');colors.append(((v&31)*255//31,((v>>5)&31)*255//31,((v>>10)&31)*255//31))
 return Image.fromarray(np.array(colors,dtype=np.uint8)[a])
