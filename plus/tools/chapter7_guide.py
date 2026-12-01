"""Create a review PDF of the six Chapter 7 regular enemies in v0.1b."""
from pathlib import Path
from io import BytesIO
import re
from PIL import Image, ImageDraw, ImageFont, ImageOps
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('ReviewSans','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs/CHAPTER7-ENEMY-SPRITE-GUIDE-v0.1b.pdf'
ROSTER = [8, 9, 10, 11, 13, 16]
NAMES = {8:'Armed guard',9:'Brain alien',10:'Heavy armored gunner',11:'Red mutant',13:'Armored crawler',16:'Blue winged flyer'}
ROLES = {8:'Projectile attacker; sliding defense',9:'Projectile attacker',10:'Projectile attacker',11:'Alternates projectile attacks and lunges',13:'Projectile attacker',16:'Flying projectile attacker'}
W, H = 1191, 842
c = Canvas(str(OUT), pagesize=(W,H))
c.setTitle('Cryptid Nightfall Plus v0.1b - Chapter 7 enemy sprite review')
c.setAuthor('RC Long / Codex / GPT')
page = 0

def label(s,x,y,size=13,color='#e6e5dc'):
 c.setFillColor(color);c.setFont('ReviewSans',size);c.drawString(x,y,s)
def new(title):
 global page
 if page:c.showPage()
 page+=1;c.setFillColor('#0b1219');c.rect(0,0,W,H,fill=1,stroke=0)
 label(title,32,H-45,25)
 label(f'v0.1b shipped artwork | Chapter 7 regular enemies | Page {page}',32,22,11,'#aab5b9')
def texture(name):
 p=ROOT/'assets/art'/f'{name}.jpg';im=Image.open(p).convert('RGBA');a=p.with_name(name+'.alpha.png')
 if a.exists():im.putalpha(Image.open(a).convert('L'))
 return im

def draw_image(im,x,y,w,h):
 bg=Image.new('RGBA',im.size,(17,28,37,255));bg.alpha_composite(im);bg=bg.convert('RGB');bg.thumbnail((1500,1000))
 b=BytesIO();bg.save(b,format='JPEG',quality=88,subsampling=0);b.seek(0)
 c.drawImage(ImageReader(b),x,y,w,h,preserveAspectRatio=True,anchor='c')

def sheet(im,prefix,cols=4,rows=4):
 cw,ch=im.width//cols,im.height//rows;step=260;head=34
 panel=Image.new('RGBA',(cols*step,rows*(step+head)),(17,28,37,255));d=ImageDraw.Draw(panel)
 font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
 for f in range(cols*rows):
  x=f%cols*step;y=f//cols*(step+head)
  d.rectangle((x,y,x+step-1,y+step+head-1),outline='#45515a')
  cell=im.crop((f%cols*cw,f//cols*ch,f%cols*cw+cw,f//cols*ch+ch));cell.thumbnail((step-10,step-10))
  panel.alpha_composite(cell,(x+(step-cell.width)//2,y+(step-cell.height)//2))
  d.text((x+10,y+step+3),f'{prefix}{f:02d}',font=font,fill='#e7dfc5')
 return panel

new('PROJECT NIGHTFALL - Chapter 7 enemy review')
label('Exactly the six allowed regular enemy kinds: 08, 09, 10, 11, 13, 16. Bosses are excluded.',32,758,16)
label('Visual names are descriptive labels; numeric IDs and B/E frame numbers identify the actual source assets.',32,732,13)
for n,k in enumerate(ROSTER):
 x=32+n%3*380;y=408-(n//3)*285
 im=texture(f'enemy-{k:02d}');cell=im.crop((0,0,im.width//4,im.height//4))
 draw_image(cell,x+30,y+36,280,240)
 label(f'ID {k:02d} - {NAMES[k]}',x,y+16,18)
 label(ROLES[k],x,y-7,12)
label('CONFIRMED MISMATCH: ID 08 extra bank contains a furry cryptid instead of the armed guard. See page 2.',32,82,13,'#ffb3a7')
label('This is a review of the current build, before the newly reported corrections. No sprites have been redrawn.',32,60,13)

for k in ROSTER:
 new(f'ID {k:02d} - {NAMES[k]}')
 label(ROLES[k],32,758,16)
 if k==8:label('CONFIRMED MISMATCH: extra bank is the wrong creature. Shown unchanged for review; replacement required.',32,736,13,'#ffb3a7')
 label('BASE BANK - B00 to B15',32,716,17)
 label('IN-BETWEEN BANK - E00 to E15',620,716,17)
 draw_image(sheet(texture(f'enemy-{k:02d}'),'B'),32,118,540,585)
 draw_image(sheet(texture(f'enemy-{k:02d}-extra'),'E'),620,118,540,585)
 label('Cells 00-07: walk / flight poses. Cells 08-15: frontal attack bank; runtime selects poses by attack role.',32,88,13)
 label('The extra bank supplies in-between poses; each bank is read left to right, then top to bottom.',32,66,13)
 label(f'Feedback example: "ID {k:02d}, E05 has the wrong wing/arm". IDs 08/09/10/13/16 do not use ordinary lunges.',32,44,12)

new('Direction reference - current right-facing and mirrored-left artwork')
label('These are the current rendered orientations of cell B00, not newly drawn turning frames.',32,754,15)
for row,k in enumerate(ROSTER):
 y=633-row*96
 label(f'{k:02d}  {NAMES[k]}',32,y+21,15)
 im=texture(f'enemy-{k:02d}');cell=im.crop((0,0,im.width//4,im.height//4))
 draw_image(ImageOps.mirror(cell),460,y,85,85);draw_image(cell,785,y,85,85)
 if row==0:label('MIRRORED LEFT',430,736,13);label('BASE ORIENTATION',750,736,13)
label('The current renderer mirrors lateral movement using the direction flag. Travel direction and facing need review.',32,60,13)

new('ID 08 - sliding defense (G00 to G15)')
label('The guard has this separate 16-cell slide bank in addition to its B/E banks.',32,758,16)
draw_image(sheet(texture('guard-slide'),'G'),300,120,575,615)
label('Current playback uses the defense bank across 24 simulation updates; the intended action remains retained.',32,86,13)
label('Regular enemies use the existing splat/explosion defeat effects; there is no new death-animation request here.',32,60,13)
c.save()
print(OUT, OUT.stat().st_size, 'bytes;',page,'pages')
