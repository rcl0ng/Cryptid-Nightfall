"""Upgrade changed SRAM structure through real reset, without a campaign sweep."""
from common098 import *
r={}
def load_words(words,version):
 words[0]=0x4e46;words[1]=version;c=0x71a3
 for i,w in enumerate(words[:-1]):c^=(w+i*31)&65535
 words[-1]=c;raw=b''.join(x.to_bytes(2,'little') for x in words);sram[:]=bytes(len(sram));sram[:len(raw)]=raw;lib.retro_reset();run(300)
words=[0]*92;words[4]=1;words[7]=2;words[13]=4;words[16]=15;words[25]=10;words[38]=4321;words[57]=5;words[74]=1;words[75]=3;words[81]=18;words[63]=2
load_words(words,8)
assert val('save',1)==9 and all(val('save',i)==words[i] for i in range(2,91) if i!=74)
assert val('save',74)==4 and val('save',93)==3 and val('save',91)==0
r['v8_to_v9_preserves_all_old_fields_and_migrates_legacy_laser']=True
new=bytes(sram)[:192];assert int.from_bytes(new[2:4],'little')==9
lib.retro_reset();run(300);assert bytes(sram)[:192]==new and val('save',93)==3;r['v9_reset_roundtrip']=True
words=[0]*56;words[4]=1;words[7]=2;words[13]=4;words[16]=15;words[25]=10;words[38]=4321
load_words(words,7);assert val('save',1)==9 and all(val('save',i)==words[i] for i in range(2,55)) and val('save',93)==3
r['v7_to_v9_preserves_progress_scores']=True
report('saves098',r)
