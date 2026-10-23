from pathlib import Path
import sys,os
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
from verify import *
syms={}
for line in (root/'Cryptid_Nightfall_v0.9.7.sym').read_text().splitlines():
 a=line.split()
 if len(a)==2:
  try:syms[a[1]]=int(a[0],16)-0x7e0000
  except ValueError:pass
def val(s,i=0):a=syms[s]+i*2;return ram[a]+256*ram[a+1]
def signed(s,i=0):v=val(s,i);return v-65536 if v>=32768 else v
def put(s,v,i=0):a=syms[s]+i*2;ram[a]=v&255;ram[a+1]=(v>>8)&255
def click(x,y,p=1,reload=False,delay=24):
 gunpos[p]=(x,y);gunoff[p]=reload;run(5);guntrig[p]=True;run(5);guntrig[p]=False;run(delay);gunoff[p]=False
if os.environ.get('HYBRID'):lib.retro_set_controller_port_device(0,5633);lib.retro_set_controller_port_device(1,5889)
else:lib.retro_set_controller_port_device(1,516);lib.retro_set_controller_port_device(2,772)
def dialogue():
 while val('state') in (2,12):
  click(100,100);run(130);click(100,100);run(3)
def field(n,slot=0):return val('save',{'created':2,'diff':5,'cheat':8,'next':11,'clear':14,'badges':17,'best':20,'checkpoint':23,'badgesHi':26}[n]+slot)
def start(trainer=True,two=True):
 run(260);
 if val('state')==15:
  snap('v086_title');gunstart[1]=True;run(12);gunstart[1]=False;run(30)
 snap('v08_splash');click(100,162);run(40);assert val('state')==7
 if trainer:click(180,162)
 click(50,184);run(40);assert val('state')==1
 if two:click(180,162)
 click(50,162);dialogue();assert val('state')==3
if __name__=='__main__':
 start();print('started',val('players'),val('cheat'),flush=True)
 for j in range(25):
  run(30)
  if j%3==0:snap('v08_action'+str(j));print(j,val('clockn'),val('wave'),val('actorPending'),[val('actorShown',i) for i in range(4)],val('giantSlot'),val('dmaLate'),flush=True)
 print('PASS smoke',flush=True)
