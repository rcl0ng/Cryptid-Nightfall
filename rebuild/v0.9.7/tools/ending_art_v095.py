from pathlib import Path
import sys,struct,json
P=Path(__file__).resolve().parents[1];sys.path.insert(0,str(P/'tools'))
from native_codec import *
from convert_art import packed,encode
# Import generated two-panel ending reference, with a consistent black bottom band.
src=Image.open(A/'ending-reference-v095.png').convert('RGB');src.save(A/'ending-reference-v095.png')
for n,part in [(40,0),(41,1)]:
 im=Image.new('RGB',(256,224),(0,0,0));panel=src.crop((0,part*src.height//2,src.width,(part+1)*src.height//2));im.paste(panel.resize((192,144),Image.Resampling.LANCZOS),(32,0));encode(n,im)
# Recolour the effect palette blue/cyan and author ring glyphs in both static icon sets.
colors=[(0,0,0),(2,4,11),(3,10,24),(6,18,31),(15,26,31),(28,31,31),(31,31,31),(9,8,27),(14,15,31),(6,24,28),(21,29,31),(30,26,16),(23,12,7),(30,17,9),(25,29,31),(31,31,31)]
(A/'effects090.pal').write_bytes(b''.join(struct.pack('<H',r|(g<<5)|(b<<10)) for r,g,b in colors))
for name in ['fieldIcons.pic','bossIcons.pic']:
 im=Image.fromarray(unpack((A/name).read_bytes(),128,32),'P');d=ImageDraw.Draw(im)
 # Small sphere, small ring, one quadrant of a larger ring. Other icon indices retain exact pixels.
 d.rectangle((0,0,47,15),fill=0);d.ellipse((1,1,14,14),fill=2);d.ellipse((3,2,13,12),fill=3);d.ellipse((5,3,11,10),fill=5);d.arc((1,1,14,14),15,210,fill=6,width=2)
 d.ellipse((17,1,30,14),outline=3,width=3);d.arc((18,2,29,13),180,300,fill=6,width=1)
 d.arc((32,0,63,31),180,270,fill=3,width=3);d.arc((33,1,62,30),180,270,fill=6,width=1)
 # limit quadrant to its16x16 slot; PIL arc spills into neighbouring icon3 -> restore it.
 orig=Image.fromarray(unpack((A/name).read_bytes(),128,32),'P');im.paste(orig.crop((48,0,128,32)),(48,0));im.paste(orig.crop((0,16,48,32)),(0,16));(A/name).write_bytes(bytes(packed(im)))

# Boss fights never drop credit icons. Slot13 is a seamless32px fireball quadrant.
im=Image.fromarray(unpack((A/'bossIcons.pic').read_bytes(),128,32),'P');orb=Image.new('P',(32,32));d=ImageDraw.Draw(orb);d.ellipse((0,0,31,31),fill=2);d.ellipse((3,3,28,28),fill=3);d.ellipse((7,7,24,24),fill=4);d.ellipse((12,12,19,19),fill=6);im.paste(orb.crop((0,0,16,16)),(80,16));(A/'bossIcons.pic').write_bytes(bytes(packed(im)))

# Second swirl pose in otherwise unused boss splash icon3.
im=Image.fromarray(unpack((A/'bossIcons.pic').read_bytes(),128,32),'P');orb=Image.new('P',(32,32));d=ImageDraw.Draw(orb);d.ellipse((0,0,31,31),fill=2);d.ellipse((3,3,28,28),fill=3);d.ellipse((7,7,24,24),fill=4);d.ellipse((12,12,19,19),fill=6);d.arc((4,4,25,25),180,260,fill=6,width=2);im.paste(orb.crop((0,0,16,16)),(48,0));(A/'bossIcons.pic').write_bytes(bytes(packed(im)))
