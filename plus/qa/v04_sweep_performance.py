"""Interleaved whole-UFO-sweep CPU timings, v0.3 vs v0.4 on one host.

Run alone after builds/recordings/tests finish. Includes render, mechanics and
stereo audio, excludes texture loading and frontend presentation. The badge
variant deliberately keeps all three badge targets alive for the full sweep.
"""
from harness import Host, ROOT
import json,time,platform,ctypes as C,hashlib
import numpy as np

old=Host(ROOT/'build/v03-baseline-qa.so')
new=Host(ROOT/'build/cryptid_nightfall_plus_qa.so')
for h,expected in [(old,b'0.3'),(new,b'0.4')]:
 h.lib.cn_test_version.restype=C.c_char_p
 assert h.lib.cn_test_version()==expected,(h.lib.cn_test_version(),expected)
def setup(h,badge=False):
 L=h.lib;h.buttons=[0,0];L.cn_test_action(16,0 if badge else 0x1fffff)
 h.start(5,1,1,1);L.cn_test_action(23,0)
 if badge:
  L.cn_test_badge_half();h.run(2)
  x,y,w,ht=[L.cn_test_body(18,f) for f in (1,2,3,4)]
  h.aim(0,round((x+w/2)*2/15),round((y+ht/2)*28/135));h.tap();h.run(2)
  assert h.get(33)==2,'Badge did not open'
 L.cn_test_action(11,0)
def sample(h):
 times=[];start=h.get(38);audio=h.audio_frames;active=0
 for _ in range(100):
  active+=bool(h.get(19));t=time.perf_counter_ns();h.run();times.append((time.perf_counter_ns()-t)/1e6)
 assert active==100 and h.get(38)-start==100 and h.audio_frames-audio==80000,(active,h.get(38)-start,h.audio_frames-audio)
 return times
groups={'v0.3':[], 'v0.4':[], 'v0.4-live-badge':[]}
cases=[('v0.3',old,False),('v0.4',new,False),('v0.4-live-badge',new,True)]
try:
 for _,h,b in cases:setup(h,b);sample(h)
 for r in range(12):
  for name,h,b in cases[r%3:]+cases[:r%3]:
   setup(h,b);times=sample(h);groups[name].append(times)
  print('Round',r+1,'complete',flush=True)
 rows=[]
 for name,rounds in groups.items():
  a=np.array(rounds).reshape(-1)
  row=dict(core=name,players=2,samples=len(a),mean_ms=float(a.mean()),p95_ms=float(np.percentile(a,95)),p99_ms=float(np.percentile(a,99)),max_ms=float(a.max()),round_mean_ms=[float(np.mean(x)) for x in rounds],over_16_67_ms=int(sum(a>1000/60)))
  rows.append(row);print(row,flush=True)
 hashes={name:hashlib.sha256((ROOT/'build'/path).read_bytes()).hexdigest() for name,path in [('v0.3','v03-baseline-qa.so'),('v0.4','cryptid_nightfall_plus_qa.so')]}
 result=dict(platform=platform.platform(),core_sha256=hashes,baseline_commit='ac9589f445e4d73c2f121f4917968fccd34f45e4',resolution=[1920,1080],simulation_hz=60,scenario='100-update forced UFO sweep, interleaved 12 rounds after warmup',note=__doc__,scenarios=rows,samples_ms=groups)
 (ROOT/'qa/sweep-performance-v04.json').write_text(json.dumps(result,indent=2))
finally:old.close();new.close()
