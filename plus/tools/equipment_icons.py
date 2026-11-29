"""Original vector-painted arcade equipment icons, not SNES sprites."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter
ROOT=Path(__file__).resolve().parents[1]
canvas=Image.new('RGBA',(1536,1536))
for i in range(16):
 im=Image.new('RGBA',(384,384));d=ImageDraw.Draw(im);k=i if i<5 else i%5
 if i>=10:
  d.rounded_rectangle((128,114,260,286),14,fill='#18272d',outline='#7e8a86',width=5)
  for y in range(128,274,18):d.line((141,y,246,y),fill='#47544f',width=6)
  d.rectangle((153,164,235,212),fill='#67837c' if i!=13 else '#aa8152');d.rectangle((159,169,229,177),fill='#adc4a9')
 else:
  top=160 if k<3 else 144
  shape=[(48,top),(272,top),(296,top+12),(332,top+12),(332,top+57),(212,top+57),(186,top+116),(133,top+116),(144,top+57),(76,top+57),(48,top+42)]
  if k==3:shape=[(34,top+6),(312,top+6),(341,top+20),(341,top+100),(312,top+110),(34,top+110),(21,top+94),(21,top+24)]
  if k==4:shape=[(40,top+10),(120,top),(285,top),(340,top+30),(340,top+72),(270,top+93),(208,top+85),(180,top+130),(132,top+130),(142,top+78),(40,top+70)]
  d.polygon(shape,fill='#0a1118');d.line(shape+[shape[0]],fill='#83928b',width=5)
  d.polygon([(54,top+5),(265,top+5),(284,top+17),(325,top+17),(325,top+26),(64,top+24)],fill='#697772')
  d.rectangle((84,top+30,275,top+51),fill='#344841');d.line((87,top+31,274,top+31),fill='#b7bca5',width=3)
  for x in range(93,262,22):d.line((x,top+35,x+7,top+45),fill='#14232b',width=4)
  d.rounded_rectangle((147,top+65,177,top+109),4,fill='#6a4f37');d.line((152,top+70,170,top+72),fill='#a98c60',width=3)
  if k==3:
   d.ellipse((281,top+14,336,top+103),fill='#080f16',outline='#8c927e',width=6);d.ellipse((295,top+31,324,top+85),fill='#161e24',outline='#bb9e69',width=3)
  if k==4:
   d.rounded_rectangle((102,top+33,271,top+59),8,fill='#205c5c',outline='#70d7bd',width=3)
   d.line((117,top+42,254,top+42),fill='#b7fff0',width=6)
  if k==2:d.rectangle((200,top+60,223,top+115),fill='#273c37',outline='#8b997f',width=3)
  for x in (74,270):d.ellipse((x,top+37,x+6,top+43),fill='#c0b48d')
  if i>=5:
   d.polygon([(340,top+22),(372,top+3),(362,top+35),(382,top+43),(361,top+49),(369,top+82),(339,top+62)],fill='#f4b966');d.ellipse((334,top+31,360,top+56),fill='#fff0bb')
 shadow=Image.new('RGBA',(384,384));shadow.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(5)));shadow=Image.eval(shadow,lambda v:v)
 canvas.alpha_composite(shadow,(i%4*384,i//4*384+4));canvas.alpha_composite(im,(i%4*384,i//4*384))
canvas.save(ROOT/'assets/source/weapons.png')
print('Authored 16 original HD equipment icons')
