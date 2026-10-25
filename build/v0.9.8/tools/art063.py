"""Native sprite editor: exact HUD pickups, compact bursts/waves, pale rings, 3-row backing."""
from native_codec import *
from convert_art import packed
import struct,shutil,math
R=A/'reference063';R.mkdir(exist_ok=True)
def original(n):
 p=R/n
 if not p.exists():shutil.copy2(A/n,p)
 return p.read_bytes()
def pcell(n):
 if 128<=n<144:return original('hudWeapons.pic')[(n-128)*32:(n-127)*32]
 if n==254:return original('hudTail096.pic')
 return original('rewardTiles.pic')[(n-232)*32:(n-231)*32]
indices=[[134,135,136,137,138,139],[140,141,142,143,232,233],[234,235,236,237,238,239],[249,250,251,252,240,254]];guns=[]
for row in indices:
 im=Image.new('P',(24,16))
 for i,n in enumerate(row):im.paste(Image.fromarray(unpack(pcell(n),8,8),'P'),(i%3*8,i//3*8))
 guns.append(im)
pal=original('effects090.pal');fire=Image.new('P',(16,16));d=ImageDraw.Draw(fire)
d.polygon([(4,2),(7,0),(10,3),(14,2),(13,6),(15,9),(12,12),(12,15),(8,13),(4,15),(3,11),(0,9),(3,6),(1,3)],fill=12)
d.ellipse((3,3,12,12),fill=13);d.polygon([(6,3),(10,4),(12,9),(9,12),(4,10),(4,6)],fill=11);d.ellipse((6,6,10,10),fill=6);d.point((4,5),fill=11)
def droplet(angle):
 im=Image.new('P',(5,7));q=ImageDraw.Draw(im);q.polygon([(2,0),(1,3),(0,4),(0,5),(2,6),(4,5),(4,4),(3,3)],fill=7);q.ellipse((1,3,3,5),fill=8);q.point((1,4),fill=9)
 return im.rotate(angle,resample=Image.Resampling.NEAREST,expand=True)
clusters=[]
for phase in range(2):
 im=Image.new('P',(16,16))
 for x,y,ang in ([(0,1,-15),(8,0,-35),(6,9,-10)] if not phase else [(0,0,-45),(9,3,-80),(4,10,-40)]):
  q=droplet(ang);im.paste(q,(x,y))
 clusters.append(im)
small=Image.new('P',(16,16));d=ImageDraw.Draw(small);d.ellipse((1,1,14,14),outline=4,width=3);d.arc((2,2,13,13),190,310,fill=6,width=2)
ring=Image.new('P',(32,32));d=ImageDraw.Draw(ring);d.ellipse((1,1,30,30),outline=4,width=3);d.ellipse((3,3,28,28),outline=5,width=2);d.arc((2,2,29,29),185,315,fill=6,width=2);quarter=ring.crop((0,0,16,16))
wave=Image.new('P',(16,16));d=ImageDraw.Draw(wave);d.polygon([(0,13),(0,10),(3,10),(5,5),(8,2),(12,2),(14,5),(11,4),(9,5),(9,8),(13,10),(15,10),(15,14)],fill=3);d.line([(0,10),(3,9),(5,5),(8,2),(11,2),(13,4)],fill=6,width=2);d.line([(1,12),(6,11),(9,12),(14,11)],fill=5,width=1);d.point((3,5),fill=6);d.point((11,0),fill=5)
for family in ['field','boss']:
 base=Image.fromarray(unpack(original(f'{family}Icons.pic'),128,32),'P')
 base.paste(fire,(64,0));base.paste(small,(16,0));base.paste(quarter,(32,0))
 if family=='field':base.paste(wave,(48,0));base.paste(clusters[0],(80,0));base.paste(clusters[1],(32,16))
 for k,gun in enumerate(guns):
  im=base.copy();im.paste(0,(0,16,32,32));im.paste(gun,(0,16));(A/f'{family}Icons063_{k}.pic').write_bytes(bytes(packed(im)))
for k in range(3):
 im=Image.fromarray(unpack(original(f'roadRewards{k}.pic'),128,32),'P');im.paste(0,(32,0,64,32));im.paste(guns[3 if k==0 else k],(36,8));(A/f'roadRewards{k}.pic').write_bytes(bytes(packed(im)))
# Palette7 stays shared: rings use its pale cyan/white indices4/5/6.
# Exact same dark backing as rows0/1, extended to row2, including scrolling columns.
for stage in range(7):
 for section in range(2):
  n=(stage if not section else 12+stage) if stage<3 else 20+(stage-3)*2+section;r=stage+section*3 if stage<3 else 6+(stage-3)*2+section
  for name in [f'scene{n}.pic',f'route{r}.pic']:
   raw=bytearray(original(name));assert len(raw)%896==0
   for x in range(len(raw)//896):raw[x*896+64:x*896+96]=raw[x*896+32:x*896+64]
   (A/name).write_bytes(raw)
m=bytearray(original('roadsky.map'));m[128:192]=m[64:128];(A/'roadsky.map').write_bytes(m)
preview=Image.new('RGB',(192,64),(12,15,20));ui=original('ui.pal')
for k,gun in enumerate(guns):preview.paste(rgb(np.array(gun),ui),(k*40,0))
preview.paste(rgb(np.array(fire),pal),(0,32));preview.paste(rgb(np.array(clusters[0]),original('redBurst062.pal')),(24,32));preview.paste(rgb(np.array(clusters[1]),pal),(48,32));preview.paste(rgb(np.array(wave),pal),(72,32));preview.paste(rgb(np.array(small),pal),(96,32));preview.paste(rgb(np.array(quarter),pal),(120,32));preview.resize((960,320),Image.Resampling.NEAREST).save(A/'art-v063.png')
print('HUD-exact pickups; compact fire/6-drop clusters; foam waves; pale rings; 3-row HUD backing')
