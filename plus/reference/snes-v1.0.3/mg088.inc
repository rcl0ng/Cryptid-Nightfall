/* Five independently aimed bullets; one pending tap, never an accumulating queue. */
void mgCancel088(u16 p){
if(burstLeft[p]||mgQueued088[p]||mgAudioLeft088[p])textdirty=1;
burstLeft[p]=mgQueued088[p]=mgAudioLeft088[p]=mgPull088[p]=0;
if(mgAudioLive088[p]){spcBurst088(p,0);mgAudioLive088[p]=0;mgAudioStops088++;}
}
void mgStepReference088(u16 p){
if(weapon[p]!=2){mgCancel088(p);return;}
if(off[p]){mgCancel088(p);return;}
if(fire[p]==2){mgCancel088(p);return;}
if(!hp[p]){mgCancel088(p);return;}
if(retired[p]){mgCancel088(p);return;}
if(respawnTimer[p]){mgCancel088(p);return;}
if(continueWait[p]){mgCancel088(p);return;}
if(mgPull088[p])mgQueued088[p]=1;
if(!burstLeft[p]){u16 want=mgQueued088[p];if(mgHeld088[p]){if(!pending[p])want=1;}if(want){burstLeft[p]=rounds[p]<5?rounds[p]:5;mgQueued088[p]=0;mgBursts088[p]++;}}
fire[p]=burstLeft[p]?1:0;
}
/* One audio command per full/partial burst. Other real bullets only retire
   entries in its audio group; the two players have separate DSP voices. */
void mgBulletSoundReference088(void){u16 p=actingPlayer,n;
if(!sfxOn||p>=2)return;
lastSound=5;soundCounts[5]++;
if(mgAudioLeft088[p]){mgAudioLeft088[p]--;mgSoundMerged088++;return;}
n=burstLeft[p]+1;if(n>5)n=5;if(n>rounds[p]+1)n=rounds[p]+1;
if((u8)(spc_fwrite-spc_fread)>24){soundDropped++;return;}
spcBurst088(p,n);mgAudioLeft088[p]=n-1;mgAudioLive088[p]=1;
mgSoundQueued088++;soundQueued++;
}
