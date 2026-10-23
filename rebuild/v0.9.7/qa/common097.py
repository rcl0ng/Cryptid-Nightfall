from common063 import *
def waitfor(test,limit=900,label='condition'):
 for _ in range(limit):
  if test():return
  run()
 raise AssertionError((label,{n:val(n) for n in ['state','stage','bphase','btimer','targetState097','targetReady097','targetClock097','frameShown','bossVisiblePose063','framePending','dmaLate','ppuRangeOver','ppuTimeOver']}))
def trial():
 for i in range(6):put('bolts',0,i*10+3)
 put('bossDropActive',0);put('bcycle',3);put('targetLastCycle097',0);put('targetState097',0);put('bphase',1);put('btimer',0)
 waitfor(lambda:val('targetState097')==1 and val('targetReady097'),label='published markers')
 run(3)
def hitmark(i):
 put('weapon',0);put('ammo',12);put('cool',0);click(signed('targetX097',i),signed('targetY097',i),delay=2)
