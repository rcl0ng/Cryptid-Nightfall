"""Lossless independently addressable 6KiB boss frames. Roundtrip verified."""
from pathlib import Path
import struct,json
A=Path(__file__).resolve().parents[1]/'assets'
def encode(b):
 out=bytearray();i=0
 while i<len(b):
  j=i+1
  while j<len(b) and b[j]==b[i] and j-i<130:j+=1
  if j-i>=3:out+=bytes([128+j-i-3,b[i]]);i=j;continue
  lo=i;i=j
  while i<len(b) and i-lo<128:
   n=1
   while i+n<len(b) and b[i+n]==b[i] and n<3:n+=1
   if n>=3:break
   i+=min(n,128-(i-lo))
  out+=bytes([i-lo-1])+b[lo:i]
 return bytes(out)
def decode(b):
 out=bytearray();i=0
 while i<len(b):
  c=b[i];i+=1
  if c&128:out+=b[i:i+1]*((c&127)+3);i+=1
  else:out+=b[i:i+c+1];i+=c+1
 return bytes(out)
def group(name,frames):
 enc=[encode(f) for f in frames]
 for raw,e in zip(frames,enc):assert decode(e)==raw
 offsets=[];pos=len(enc)*2
 for e in enc:offsets.append(pos);pos+=len(e)
 out=struct.pack('<'+'H'*len(enc),*offsets)+b''.join(enc);assert len(out)<32768
 (A/(name+'.rle')).write_bytes(out)
 return [sum(map(len,frames)),len(out)]
r={}
for k in range(7):
 for prefix in ['boss','bossB','bossDead','bossDeadB']:
  raw=(A/f'{prefix}{k}.pic').read_bytes();r[f'{prefix}{k}']=group(f'{prefix}{k}',[raw[i:i+6144] for i in range(0,len(raw),6144)])
for i in range(4):
 fs=[(A/f'form{f}.pic').read_bytes() for f in range(i*4,min(14,i*4+4))];r[f'packedForm{i}']=group(f'packedForm{i}',fs)
for i in range(4):
 fs=[(A/f'morph{f}.pic').read_bytes() for f in range(i*4,i*4+4)];r[f'packedMorph{i}']=group(f'packedMorph{i}',fs)
(A/'compression096.json').write_text(json.dumps(r,indent=2));print('boss frame bytes',*[sum(v[j] for v in r.values()) for j in [0,1]])
