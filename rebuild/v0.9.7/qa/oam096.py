"""Explicit inverse of engine logical-to-physical OAM map for source-pose auditing."""
from pathlib import Path
M=(Path(__file__).resolve().parents[1]/'assets/oamMap096.bin').read_bytes()
def logical_oam(raw):
 out=bytearray(544)
 for logical,physical in enumerate(M):
  out[logical*4:logical*4+4]=raw[physical*4:physical*4+4]
  ex=(raw[512+physical//4]>>(physical%4*2))&3;out[512+logical//4]|=ex<<(logical%4*2)
 return bytes(out)
