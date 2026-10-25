"""Native HDMA road bends: 64 gentle phases, fixed near-road center."""
from pathlib import Path
import math,struct
A=Path(__file__).resolve().parents[1]/'assets';tables=bytearray();strength=[]
for phase in range(64):
 bend=round(24*math.sin(phase*math.tau/64));strength.append(bend&255)
 values=[384-int(bend*((127-y)**2//64)/256) for y in range(128)]
 table=bytearray([96,0,0])
 for y in range(0,96,4):table+=bytes([4])+struct.pack('<H',values[y])
 table+=bytes([1,0,0,0]);table+=bytes(100-len(table));assert len(table)==100;tables+=table
(A/'roadCurves086.bin').write_bytes(tables);(A/'roadBends086.bin').write_bytes(bytes(strength))

(A/'roadMode.bin').write_bytes(bytes([96,1,96,7,1,1,0]))
