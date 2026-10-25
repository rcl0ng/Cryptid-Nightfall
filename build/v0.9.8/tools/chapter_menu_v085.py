"""Compose the chapter menu using the existing native hero splash art."""
from native_codec import *
from convert_art import encode
BASE=A/'reference085'
# Decode the supplied native hero scene; no large original artwork required.
n=36;raw=(BASE/f'scene{n}.pic').read_bytes();mp=(BASE/f'scene{n}.map').read_bytes();pal=(BASE/f'scene{n}.pal').read_bytes();hero=Image.new('RGB',(256,224))
for y in range(28):
 for x in range(32):
  v=int.from_bytes(mp[(y*32+x)*2:(y*32+x)*2+2],'little');hero.paste(rgb(unpack(raw[(v&1023)*32:(v&1023)*32+32],8,8),pal[((v>>10)&7)*32:(((v>>10)&7)+1)*32]),(x*8,y*8))
im=Image.new('RGB',(256,224));d=ImageDraw.Draw(im)
for y in range(224):d.line((0,y,255,y),fill=(7+y//30,15+y//25,23+y//16))
im.paste(hero.crop((64,0,192,152)),(128,16));d.line((127,0,127,223),fill=(73,115,118));d.line((130,170,253,170),fill=(137,146,112))
d.text((153,180),'CBI  Z-FILES',fill=(216,216,174));d.text((152,195),'CLOSED CASES',fill=(137,179,177));encode(16,im)
