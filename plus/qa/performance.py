"""Wall-clock throughput of complete 1080p render + audio + mechanics calls.
Not a frontend/physical-controller or Windows runtime measurement.
"""
from harness import Host,ROOT
import time,json,platform,numpy as np
h=Host();L=h.lib;rows=[]
try:
 for chapter in range(7):
  for fight in (0,1):
   h.start(chapter,0 if not fight else 1,fight,1);L.cn_test_action(23,0)
   for p in range(2):L.cn_test_weapon(p,4 if chapter==5 else 2,60000);h.aim(p,100+p*55,132+p*10);h.buttons[p]=1
   h.run(240);times=[];start=h.get(38);audio=h.audio_frames
   for _ in range(240):
    t=time.perf_counter_ns();h.run();times.append((time.perf_counter_ns()-t)/1e6)
   v=dict(chapter=chapter+1,scenario='boss' if fight else 'stage',players=2,mean_ms=float(np.mean(times)),p95_ms=float(np.percentile(times,95)),p99_ms=float(np.percentile(times,99)),max_ms=float(max(times)),throughput_updates_per_sec=1000/float(np.mean(times)),simulation_updates=h.get(38)-start,audio_frames=h.audio_frames-audio)
   rows.append(v);print(v,flush=True);h.buttons=[0,0]
 result=dict(platform=platform.platform(),machine=platform.machine(),resolution=[1920,1080],simulation_hz=60,sample_rate=48000,note='Headless Linux ctypes host, complete CPU renderer and stereo audio. No frontend presentation or physical Wiimote/network measurement. Cold asset loading may be visible in p99/max.',scenarios=rows)
 (ROOT/'qa/performance.json').write_text(json.dumps(result,indent=2))
finally:h.close()
