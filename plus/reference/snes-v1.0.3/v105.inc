/* The eight ordinary movement poses are decoded once per arena/form. */
u8 *bossCachePointer105(u16 f){if(f==7)return bossCache105B;return bossCache105A+f*6144;}
void fillBossCache105(u16 visual){u16 f;u8 *p;for(f=0;f<8;f++){p=bossData100(visual,f);unpackBoss096(p+((u16 *)p)[f&3],bossCachePointer105(f));}bossCacheKind105=visual;bossCacheFills105++;}
u8 *bossCached105(u16 visual,u16 f){if(bossCacheKind105!=visual)fillBossCache105(visual);else bossCacheHits105++;return bossCachePointer105(f);}

void bossBadgeHud098(void){u16 mask,j;if(!perfDraw105){bossBadgeHudReference105();return;}mask=stage<5?save.badges[slot]>>(stage*3):save.badgesHi[slot]>>((stage-5)*3);mask&=7;if(hudBadgesValid105)if(hudBadgesMask105==mask)if(hudBadgesStage105==stage)if(hudBadgesSlot105==slot){hudSkip105++;return;}hudBadgesMask105=mask;hudBadgesStage105=stage;hudBadgesSlot105=slot;hudBadgesValid105=1;for(j=0;j<3;j++)putMap(14+j,2,0x3c00+153+((mask>>j)&1));}
void bossCounter105(void){u16 value=counterFlash096?1:0;if(perfDraw105)if(counterValid105)if(counterState105==value)if(counterWorld105==worldVersion105){hudSkip105++;return;}counterState105=value;counterWorld105=worldVersion105;counterValid105=1;centered(7,value?"COUNTER!":"        ");}
