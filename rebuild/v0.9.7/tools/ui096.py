"""Pixel-authored 24px HUD guns, detailed metal badges and credit coins."""
from native_codec import *
from convert_art import packed
import json
pal=(A/'ui.pal').read_bytes();guns=[]
for w in range(5):
 im=Image.new('P',(24,16));d=ImageDraw.Draw(im)
 if w==0:
  d.polygon([(1,4),(21,4),(23,6),(22,9),(13,9),(10,15),(5,15),(6,9),(1,9)],fill=11,outline=2);d.rectangle((2,4,21,7),fill=9);d.line((3,4,20,4),fill=1);d.rectangle((3,7,16,8),fill=7);d.polygon([(7,9),(12,9),(9,14),(5,14)],fill=12);d.line((6,12,10,12),fill=13);d.rectangle((20,5,23,6),fill=8)
 elif w==1:
  d.polygon([(0,7),(6,5),(22,5),(23,8),(12,9),(8,12),(1,13)],fill=11,outline=2);d.rectangle((7,5,23,6),fill=9);d.line((7,5,22,5),fill=1);d.rectangle((9,7,21,8),fill=7);d.polygon([(1,8),(6,7),(8,10),(2,12)],fill=13);d.rectangle((12,8,17,10),fill=12);d.line((13,9,16,9),fill=4)
 elif w==2:
  d.rectangle((3,4,17,8),fill=7,outline=2);d.line((4,4,16,4),fill=10);d.rectangle((17,5,23,6),fill=9);d.point((23,4),fill=1);d.polygon([(4,9),(8,9),(6,14),(3,14)],fill=11);d.polygon([(10,9),(14,9),(13,15),(9,15)],fill=8);d.line((10,14,12,14),fill=10);d.polygon([(0,6),(3,5),(3,10),(0,12)],fill=12);d.line((8,3,11,3),fill=1)
 elif w==3:
  d.polygon([(0,4),(21,4),(23,6),(23,9),(20,11),(0,11)],fill=8,outline=2);d.rectangle((3,5,21,8),fill=10);d.rectangle((3,8,20,10),fill=7);d.rectangle((0,4,3,11),fill=12);d.line((5,5,18,5),fill=1);d.rectangle((8,11,11,15),fill=11);d.rectangle((18,3,21,4),fill=4);d.line((21,5,21,9),fill=2)
 else:
  d.polygon([(0,5),(7,4),(19,4),(23,6),(22,9),(11,10),(8,14),(4,14),(5,10),(0,9)],fill=7,outline=2);d.rectangle((7,5,20,8),fill=14);d.line((8,5,19,5),fill=1);d.rectangle((11,6,15,7),fill=6);d.rectangle((19,6,23,7),fill=15);d.polygon([(5,10),(10,10),(8,14),(4,14)],fill=8)
 guns.append(im)
raw=b''.join(bytes(packed(g)) for g in guns[:4]);(A/'hudWeapons.pic').write_bytes(raw[:512]);reward=bytearray((A/'rewardTiles.pic').read_bytes());reward[:256]=raw[512:768]
laser=bytes(packed(guns[4]));# 249..252 already contains four16px laser tiles; assign all six explicitly.
for i,index in enumerate([249,250,251,252,240,254]):
 if index==254:(A/'hudTail096.pic').write_bytes(laser[i*32:(i+1)*32])
 else:reward[(index-232)*32:(index-231)*32]=laser[i*32:(i+1)*32]
coin=Image.new('P',(16,16));d=ImageDraw.Draw(coin);d.ellipse((1,0,14,15),fill=11);d.ellipse((1,0,13,14),fill=4);d.ellipse((3,2,12,12),fill=13);d.arc((2,1,13,14),100,250,fill=1);d.arc((3,2,12,13),-60,80,fill=12);d.ellipse((4,3,11,11),fill=4)
for j,row in enumerate(['111','100','100','100','111']):
 for i,c in enumerate(row):
  if c=='1':d.point((6+i,5+j),fill=11)
for x,y in [(5,2),(9,2),(3,7),(11,7),(5,12),(9,12)]:d.point((x,y),fill=10)
badge=Image.new('P',(16,16));d=ImageDraw.Draw(badge);d.polygon([(7,0),(10,3),(14,2),(13,6),(15,8),(12,10),(11,14),(7,15),(4,13),(3,10),(0,8),(3,5),(2,2),(6,3)],fill=12,outline=11);d.polygon([(7,1),(10,4),(13,3),(12,7),(14,8),(11,10),(10,13),(7,14),(4,12),(4,9),(2,8),(4,5),(3,3),(6,4)],fill=4);d.line((4,4,7,2,10,5),fill=1);d.polygon([(5,5),(10,5),(10,10),(7,12),(5,10)],fill=8,outline=10);d.line((6,6,9,6),fill=1);d.point((7,8),fill=4);d.line((6,9,8,9),fill=4)
health=bytearray((A/'healthbars.pic').read_bytes());health[(159-144)*32:(160-144)*32]=bytes(packed(coin.resize((8,8),Image.Resampling.NEAREST)));mini=badge.resize((8,8),Image.Resampling.NEAREST);health[(154-144)*32:(155-144)*32]=bytes(packed(mini));e=np.array(mini);e[e!=0]=8;e[2:6,2:6]=0;health[(153-144)*32:(154-144)*32]=bytes(packed(Image.fromarray(e,'P')));(A/'healthbars.pic').write_bytes(health)
reward[(245-232)*32:(249-232)*32]=bytes(packed(coin));(A/'rewardTiles.pic').write_bytes(reward)
for n in ['fieldIcons.pic','bossIcons.pic']:
 im=Image.fromarray(unpack((A/n).read_bytes(),128,32),'P')
 for w in range(3):im.paste(guns[w+1].resize((16,16),Image.Resampling.NEAREST),(w*16,16))
 if n=='fieldIcons.pic':
  im.paste(coin,(80,16));im.paste(badge,(112,0));small=Image.new('P',(16,16));small.paste(badge.resize((14,14),Image.Resampling.NEAREST),(1,1));im.paste(small,(96,16))
 (A/n).write_bytes(bytes(packed(im)))
# Static wreck in the left64px of a death-only icon atlas; cursor6/12 survive intact.
orig=Image.fromarray(unpack((A/'bossIcons.pic').read_bytes(),128,32),'P');wreck=unpack((A/'wreck096.pic').read_bytes(),128,96);yy,xx=np.where(wreck);p=Image.fromarray(wreck,'P').crop((xx.min(),yy.min(),xx.max()+1,yy.max()+1));p=p.resize((60,30),Image.Resampling.NEAREST);orig.paste(0,(0,0,64,32));orig.paste(p,(2,2));(A/'deathIcons096.pic').write_bytes(bytes(packed(orig)))
sheet=Image.new('RGB',(24*5,48),(4,8,13))
for i,g in enumerate(guns):sheet.paste(rgb(np.array(g),pal),(i*24,0))
sheet.paste(rgb(np.array(coin),pal),(0,24));sheet.paste(rgb(np.array(badge),pal),(24,24));sheet.resize((720,288),Image.Resampling.NEAREST).save(A/'hud-art-v096.png')
print('24px guns / C coin / detailed badge / death-only static wreck atlas')

# Match the highway reward silhouettes to the wider weapon art.
for w in range(3):
 im=Image.fromarray(unpack((A/f'roadRewards{w}.pic').read_bytes(),128,32),'P');im.paste(badge.resize((32,32),Image.Resampling.NEAREST),(0,0));im.paste(0,(32,0,64,32));im.paste(guns[4 if w==0 else w+1].resize((32,22),Image.Resampling.NEAREST),(32,5));im.paste(coin.resize((32,32),Image.Resampling.NEAREST),(96,0));(A/f'roadRewards{w}.pic').write_bytes(bytes(packed(im)))
