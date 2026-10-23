from pathlib import Path
import sys,json,hashlib,numpy as np
P=Path(__file__).resolve().parents[1];sys.path.insert(0,str(P/'tools'));from native_codec import unpack
A=P/'assets'
indices=[[134,135,136,137,138,139],[140,141,142,143,232,233],[234,235,236,237,238,239],[249,250,251,252,240,254]]
guns=[]
for row in indices:
 g=np.zeros((16,24),np.uint8)
 for i,n in enumerate(row):
  raw=(A/'hudWeapons.pic').read_bytes()[(n-128)*32:(n-127)*32] if n<144 else (A/'hudTail096.pic').read_bytes() if n==254 else (A/'rewardTiles.pic').read_bytes()[(n-232)*32:(n-231)*32]
  g[i//3*8:i//3*8+8,i%3*8:i%3*8+8]=unpack(raw,8,8)
 guns.append(g)
for family in ['field','boss']:
 for k,g in enumerate(guns):assert np.array_equal(unpack((A/f'{family}Icons063_{k}.pic').read_bytes(),128,32)[16:32,:24],g)
for k in range(3):assert np.array_equal(unpack((A/f'roadRewards{k}.pic').read_bytes(),128,32)[8:24,36:60],guns[3 if k==0 else k])
pal=(A/'effects090.pal').read_bytes();colors=np.array([[(v&31)*255/31,(v>>5&31)*255/31,(v>>10&31)*255/31] for v in [int.from_bytes(pal[i*2:i*2+2],'little') for i in range(16)]])
a=unpack((A/'fieldIcons063_0.pic').read_bytes(),128,32)
for n in [1,2]:
 cell=a[:16,n*16:n*16+16];used=set(cell.reshape(-1))-{0};assert used and all(colors[i].mean()>180 for i in used)
assert 6 in a[:16,48:64]
# Count the separate tiny droplets inside each native cluster tile.
def components(mask):
 seen=set();count=0
 for yy,xx in zip(*np.where(mask)):
  if (yy,xx) in seen:continue
  count+=1;stack=[(yy,xx)];seen.add((yy,xx))
  while stack:
   y,x=stack.pop()
   for cy,cx in [(y-1,x),(y+1,x),(y,x-1),(y,x+1)]:
    if 0<=cy<16 and 0<=cx<16 and mask[cy,cx] and (cy,cx) not in seen:seen.add((cy,cx));stack.append((cy,cx))
 return count
counts=[components(a[:16,80:96]!=0),components(a[16:32,32:48]!=0)];assert all(n>=3 for n in counts),counts
backings=0
for stage in range(7):
 for sec in range(2):
  n=(stage if not sec else stage+12) if stage<3 else 20+(stage-3)*2+sec;r=stage+sec*3 if stage<3 else 6+(stage-3)*2+sec
  for name in [f'scene{n}.pic',f'route{r}.pic']:
   b=(A/name).read_bytes();assert all(b[x+64:x+96]==b[x+32:x+64] for x in range(0,len(b),896));backings+=1
m=(A/'roadsky.map').read_bytes();assert m[128:192]==m[64:128]
assert max((A/'roadtiles.pc7').read_bytes())<16
r={'ROM_SHA256':hashlib.sha256((P/'Cryptid_Nightfall_v0.9.63.sfc').read_bytes()).hexdigest(),'HUD_exact_field_boss_atlases':8,'HUD_exact_road_weapon_images':3,'droplets_per_cluster':counts,'pale_ring_cells':2,'foamy_wave_white_pixels':int((a[:16,48:64]==6).sum()),'three_row_backings':backings+1,'road_palette_independent_of_effects':True};(P/'qa/art063.json').write_text(json.dumps(r,indent=2));print(json.dumps(r,indent=2));print('PASS art063')
