"""Convert the preserved SNES weapon, damage and enemy edits without synthesizing replacements."""
from pathlib import Path
import hashlib,json,subprocess
ROOT=Path(__file__).resolve().parents[1]
NAMES=['pistol','hurt','reload','growl','shotgun','machinegun','rocket','pickup','empty','hurt_female','bat','spit','explosion','huge','deathroar','splash','laser','ufo','wolf','hiss','alien','impact']
def restore():
 rows=[]
 for name in NAMES:
  source=ROOT/'reference/snes-v1.0.3/audio'/(name+'.wav');out=ROOT/'assets/music'/('sfx-'+name.replace('_','-')+'.ogg')
  subprocess.run(['ffmpeg','-v','error','-y','-i',str(source),'-ar','48000','-ac','2','-c:a','libvorbis','-q:a','6',str(out)],check=True)
  rows.append(dict(effect=name,source=str(source.relative_to(ROOT)),source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),runtime=str(out.relative_to(ROOT)),runtime_sha256=hashlib.sha256(out.read_bytes()).hexdigest()))
 (ROOT/'assets/music/original-weapon-sfx.json').write_text(json.dumps(dict(sample_rate=48000,channels=2,source='SNES v1.0.3 edited WAVs; see SOUND-CREDITS.txt',effects=rows),indent=2))
 return rows
if __name__=='__main__':restore()
