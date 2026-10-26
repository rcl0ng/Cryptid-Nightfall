from common063 import *
def waitfor(test,limit=1200,label='condition'):
 for _ in range(limit):
  if test():return
  run()
 raise AssertionError((label,{n:val(n) for n in ['state','stage','bphase','btimer','targetState097','targetClock097','targetReady097','frameShown','bossVisiblePose063','poseKey098','poseLength098','poseIndex098','deathFrame098','dmaLate','ppuRangeOver','ppuTimeOver']}))
def clear_bolts():
 for i in range(6):put('bolts',0,i*10+3)
def stable_boss():
 clear_bolts();put('targetState097',0);put('targetLastCycle097',99);put('bphase',1);put('btimer',0);put('bcycle',0);put('bossHP',val('bossMaxHP'));put('inv',60000);put('inv',60000,1);put('bossDropActive',0)
 for _ in range(1200):
  put('btimer',0)
  if val('bossVisiblePose063')!=65535 and val('bossVisiblePose063')%32<4 and not val('poseLength098'):break
  run()
 else:raise AssertionError('boss idle fixture did not settle')
 run(3)
def trial():
 clear_bolts();put('targetState097',0);put('targetLastCycle097',65535);put('bcycle',1);put('bphase',1);put('btimer',0);put('bossDropActive',0)
 waitfor(lambda:val('targetState097')==1 and val('targetReady097'),label='published targets');run(3)
def hitmark(i,w=0):
 put('weapon',w);put('ammo',12);put('rounds',10);put('cool',0);click(signed('targetX097',i),signed('targetY097',i),delay=2)
def ink_center():
 f=val('frameShown');k=f//32;pose=f%32
 if pose>=16:raw=(root/'assets'/f'bossBridge{k}.pic').read_bytes()[(pose-16)*6144:(pose-15)*6144]
 elif k==7:raw=(root/'assets'/f'form{pose}.pic').read_bytes()
 else:
  prefix='boss' if pose<4 else 'bossB' if pose<8 else 'bossDead' if pose<12 else 'bossDeadB';raw=(root/'assets'/f'{prefix}{k}.pic').read_bytes()[(pose%4)*6144:(pose%4+1)*6144]
 im=decode(raw,128,96);yy,xx=np.where(im);i=((xx-64)**2+(yy-45)**2).argmin();return signed('bx')-48+int(xx[i]),signed('by')-40+int(yy[i])
def normalise_play():
 put('state',3);put('bossHP',val('bossMaxHP'));put('targetState097',0);put('targetLastCycle097',99);put('bphase',1);put('btimer',0);run(50)
