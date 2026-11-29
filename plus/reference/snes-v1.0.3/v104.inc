/* Forced blank lasts until the first complete new-scene OAM/text frame commits. */
void screenOn104(void){if(!scenePending104){REG_INIDISP=15;mirrorINIDISP=15;}}
void sceneCommit104(void){if(scenePending104!=2)return;if(!vblank_flag)return;if(!(REG(0x4212)&128))return;if(scr_txt_dirty)return;if(state==REVEAL&&frameShown==NO_FRAME)return;scenePending104=0;sceneCommits104++;REG_INIDISP=15;mirrorINIDISP=15;}
u16 roleWait104(u16 k){u16 n=attackRole[k]==1?78:102;if(difficulty==2)n-=18;if(stage==0)n+=18;else if(stage==1)n+=12;else if(stage==2)n+=6;return n;}
u16 endingChoice104(void){u16 i,n=0;for(i=0;i<7;i++)n+=countBadges(i);if(cheat)return 0;if(!difficulty)return 1;if(n!=21)return 2;if(difficulty==2)return 4;return 3;}
u16 endingScene104(void){if(endingKind==0)return 41;if(endingKind==1)return 42;if(endingKind==2)return 43;if(endingKind==4)return 40;return 35;}
void clearFinalBoxes104(void){u16 i;for(i=0;i<8;i++)crate[i]=2;for(i=0;i<3;i++){badgeOpen[i]=2;badgeStage104[i]=3;}for(i=0;i<12;i++)rewardOldY[i]=99;badgeCue104=65535;coverStamp=999;}
void resetBadge104(void){u16 i;for(i=0;i<3;i++){badgeStage104[i]=badgeDeadline104[i]=badgeProgress104[i]=badgeGuard104[i]=badgeSerial104[i]=0;}badgeCue104=badgeTick104=65535;badgeActive106=99;badgePending106=badgePublished106=badgeTexture106=65535;badgeMapShown106=0;}
u16 badgePaused104(void){return badgeActive106<3;}
void badgeCueText104(u16 i,u16 action){badgeCue104=i*8+action;}
void badgeUnlock104(u16 i){badgeStage104[i]=2;}
void badgeStep104(void){u16 i;if(badgeActive106>=3)return;i=badgeActive106;if(badgePublished106!=65535&&badgeMapShown106&&badgeReady107)badgeClock106+=logicStep;if(badgeClock106>=badgeLimit106){badgeErase106();badgeActive106=99;badgePending106=65535;badgeStage104[i]=3;badgeOpen[i]=2;badgeMiss104++;badgeCueText104(i,5);coverStamp=999;}}
u16 badgeTouch104(u16 p,u16 i){if(boss||badgeCollected(i))return 0;if(badgeOpen[i]==2)return 0;if(i==0){badgeAward106(p,i);return 1;}if(badgeActive106<3)return 1;if(shotActive108)shotTouched108=1;badgeReady107=0;badgeActive106=i;badgeOpen[i]=1;badgeStage104[i]=1;badgeClock106=badgeMask106=0;badgeLimit106=difficulty==0?480:360;badgePending106=12;badgePublished106=badgeTexture106=65535;badgeMapShown106=0;badgeCueText104(i,1);sound(11);coverStamp=999;return 1;}
void drawBadges104(void){u16 i;for(i=0;i<3;i++){if(section==0&&i!=0)continue;if(section&&i==0)continue;if(badgeCollected(i)||badgeOpen[i]==2||badgeActive106==i)continue;itemPosition(0,i);if(!itemSize||itemX<-8||itemX>232||itemY<HUD_BOTTOM||itemY>168)continue;drawBadge097(i);}}

/* Three nonzero weights at every boss; later forms favor stronger checks. */
u16 chooseTier104(void){static const u16 light[8]={75,65,55,40,30,20,15,10},cut[8]={95,95,90,80,70,60,50,40};u16 k=stage,r;if(stage==6&&vesperForm)k=7;if(k>7)k=7;targetRng104=targetRng104*109+1021;r=targetRng104%100;if(r<light[k])return 0;if(r<cut[k])return 1;return 2;}
void healthBarEntry104(u16 i){Enemy *e=&foes[i];u8 *b;u16 shown=actorShown[i];s16 l,r,x,y;if(shown==NO_FRAME)return;if(entryStyle098[i]==2)b=entryBounds098(e->kind)+entryFrame098[i]*4;else b=enemyBounds062(i);l=e->dir<0?63-b[2]:b[0];r=e->dir<0?63-b[0]:b[2];if(e->x+r<0||e->x+l>255||e->y+b[3]<HUD_BOTTOM||e->y+b[1]>199)return;x=e->x+20;if(x<0)x=0;if(x>232)x=232;y=e->y+b[1]-6;if(y<HUD_BOTTOM)y=HUD_BOTTOM;if(y>192)y=192;healthBar(i,x,y,3,e->hp,enemyMaxHP(e->kind));}
