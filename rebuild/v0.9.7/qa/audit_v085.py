"""Continuous actual VRAM/source comparison during pending updates as well."""
import ctypes as C
import json
class Audit:
 def __init__(self,a):
  self.a=a;self.vp=a.lib.retro_get_memory_data(3);self.n=self.g=self.b=self.frames=0;self.growth=set();P=a.root/'assets'
  self.actors=[(P/f'actor{k}.pic').read_bytes() for k in range(18)];self.grow=[((P/f'grow{k}.pic').read_bytes()+(P/f'growB{k}.pic').read_bytes()) for k in range(18)];self.bosses=[b''.join((P/f'{name}{k}.pic').read_bytes() for name in ['boss','bossB','bossDead','bossDeadB']) for k in range(7)]+[b"".join((P/f"form{f}.pic").read_bytes() for f in range(14))]
 def check(self):
  a=self.a;v=a.val;self.frames+=1
  if v('state') not in [3,4,13,16]:return
  assert not v('dmaLate'),('late DMA',v('stage'),[v('dmaLateKind',i) for i in range(6)])
  
  if v('ppuRangeOver') or v('ppuTimeOver'):
   a.lib.nightfall_qa_frame_oam.restype=C.c_void_p;o=C.string_at(a.lib.nightfall_qa_frame_oam(),544);rows=[];objects=[]
   for i in range(128):
    x,y,t,at=o[i*4:i*4+4];ex=o[512+i//4]>>(i%4*2);size=32 if ex&2 else 16;x=x-256 if ex&1 else x
    if y<224 or size==32:objects.append([i,x,y,size,t,at])
   for yy in range(224):
    active=[q for q in objects if (yy-q[2])%256<q[3]];cost=sum(q[3]//8 for q in active if q[1]>-q[3] and q[1]<256)
    if cost>34:rows.append([yy,cost,[q[0] for q in active]])
   print('PPUDETAIL',v('state'),v('bphase'),v('frameShown'),v('maxLineTiles'),rows,objects,flush=True)
  assert not v('ppuRangeOver') and not v('ppuTimeOver'),('PPU overflow',v('stage'),v('ppuRangeOver'),v('ppuTimeOver'))
  assert v('maxLineTiles')<=34 and v('maxLineObjects')<=32,('budget',v('maxLineTiles'),v('maxLineObjects'))
  if v('boss'):
   if v('stage')==5 and v('state')==13 and v('deathClock')>=240:return
   f=v('frameShown')
   if f!=65535:
    base=0x4000+v('bossBuffer')*4096;got=C.string_at(self.vp+base*2,6144);want=((a.root/'assets'/f'morph{f%16}.pic').read_bytes() if f//16==8 else self.bosses[7 if f//16==7 else v('stage')][f%16*6144:(f%16+1)*6144])
    assert got==want,('boss art',v('stage'),f,v('bossBuffer'));self.b+=1
  else:
   for i in range(3):
    f=v('actorShown',i)
    if v('foes',i*16+5) and f!=65535:
     assert f//16==v('foes',i*16+4),('species',i,f,v('foes',i*16+4))
     base=0x5000+i*1024;got=C.string_at(self.vp+base*2,2048)
     want=((a.root/'assets/highwayMoth.pic').read_bytes()[((4 if f%16>=8 else 0)+f%4)*2048:((4 if f%16>=8 else 0)+f%4+1)*2048] if v('stage')==5 and f//16==1 else (a.root/'assets/highwaySaucer.pic').read_bytes()[((4 if f%16>=8 else 0)+f%4)*2048:((4 if f%16>=8 else 0)+f%4+1)*2048] if v('stage')==5 and f//16==14 else self.actors[f//16][f%16*2048:(f%16+1)*2048]);assert got==want,('ordinary art',i,f);self.n+=1
   if v('giantSlot')!=99 and v('growFrame')!=99:
    k=v('foes',v('giantSlot')*16+4);f=v('growFrame');buf=v('growBuffer');wide=v('growLayout')
    if wide:got=C.string_at(self.vp+(0x4000+buf*2048)*2,4096)
    else:got=b''.join(C.string_at(self.vp+(0x4000+buf*128+r*256)*2,256) for r in range(16))
    assert got==self.grow[k][f*4096:(f+1)*4096],('growth art',k,f,buf,wide,v('largePending'));self.g+=1;self.growth.add((k,f))
 def report(self):
  v=self.a.val
  return dict(video_frames=self.frames,ordinary=self.n,growth=self.g,boss=self.b,growth_poses=sorted(self.growth),max_tiles=v('maxLineTiles'),max_objects=v('maxLineObjects'),range_over=v('ppuRangeOver'),time_over=v('ppuTimeOver'),dma_late=v('dmaLate'),late_types=[v('dmaLateKind',i) for i in range(6)],road_late=v('roadNmiLate'))
