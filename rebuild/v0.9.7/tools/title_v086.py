"""Build the native 256x224 opening title from the existing hero artwork."""
from native_codec import *
from convert_art import encode
from PIL import ImageFont
import struct
raw=(A/'scene10.pic').read_bytes();mp=(A/'scene10.map').read_bytes();pal=(A/'scene10.pal').read_bytes();im=Image.new('RGB',(256,224))
for y in range(19):
 for x in range(32):
  v=struct.unpack_from('<H',mp,(y*32+x)*2)[0];im.paste(rgb(unpack(raw[(v&1023)*32:(v&1023)*32+32],8,8),pal[((v>>10)&7)*32:]),(x*8,y*8))
d=ImageDraw.Draw(im)
# A dark sky keeps the custom outlined lettering legible at native resolution.
d.rectangle((0,0,255,66),fill=(5,12,21))
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',42)
def center(text,y,font,fill,stroke=0):
 box=d.textbbox((0,0),text,font=font);x=(256-(box[2]-box[0]))//2-box[0];d.text((x,y),text,font=font,fill=fill,stroke_width=stroke,stroke_fill=(4,12,20))
center('CRYPTID',0,font,(12,67,69),3);center('CRYPTID',-2,font,(184,209,163),1)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',16);center('N I G H T F A L L',43,f,(210,155,79),1)
# Framing and a subtle case-file motif connect the logo and the hero scene.
d.line((18,66,238,66),fill=(88,120,116));d.line((18,154,238,154),fill=(88,120,116))
small=ImageFont.load_default()
center("The Central Bureau of Investigation's",165,small,(198,214,205))
center('Z-Files Looking Into the Cryptid Mystery',179,small,(198,214,205))
encode(38,im)
