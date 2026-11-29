/* Credits belong to an attempt; only explicit new starts and post-loss retries reset them. */
void creditStore106(void){save.creditValid106[slot]=1;save.creditStage106[slot]=stage;save.creditBalance106[slot]=credits;writeSave();}
u16 creditValue106(u16 fallback){if(creditMode106==1)return creditAllowance();if(creditMode106==2)return players*2;if(save.creditValid106[slot])if(save.creditStage106[slot]==stage)return save.creditBalance106[slot];return fallback;}
void completeBegin106(u16 next){u16 p;completeNext106=next;state=COMPLETE106;sceneclock=0;completeReady106=videoFrames+45;roadStopped=1;for(p=0;p<2;p++){mgCancel088(p);pending[p]=queuedShot[p]=0;}dialogueReset097();framePending=actorPending=actorJobReady=largePending=columnPending=scrollPending=entrancePending096=0;if(chaseActive&&!arenaBoss102){graphicsHold=1;scenePending104=1;sceneGeneration104++;chaseActive=0;setScreenOff();arenaSetup102();graphicsHold=0;setScreenOn();}chaseActive=0;REG_HDMAEN=0;clearText();}
void completeStep106(void){u16 i,edge=dialogueEdge097(),wreck=stage==5&&completeNext106==2;
if(sceneclock==0){hideAll();hud();centered(wreck?6:10,(char *)names[stage]);if(completeNext106!=2){if(section)centered(13,"Stage 2");else centered(13,"Stage 1");}else{if(stage==6&&vesperForm)centered(wreck?8:13,"VESPEROTH");else centered(wreck?8:13,(char *)bossnames[stage]);}centered(wreck?10:16,completeNext106==2?"Defeated":"Complete");advancePrompt107();}
if(wreck){entranceStep096();drawWreck096();}sceneclock++;if((s16)(videoFrames-completeReady106)<0)return;if(!edge)return;for(i=0;i<2;i++)pending[i]=queuedShot[i]=fire[i]=0;dialogueReset097();if(completeNext106==3){chaseActive=stage==5;roadStopped=0;startBoss097(1);return;}if(completeNext106==2&&stage==6)startEnding();else startDialogue(completeNext106);}

u16 enemyHitSound106(u16 k){return k==3?10:3;}
void damagePoints106(u16 p,u16 hp,u16 damage,s16 x,s16 y){if(damage>hp)damage=hp;if(damage)points106(p,damage*25,x,y);}
void popupErase106(u16 p){popupLen106[p]=0;}
void points106(u16 p,u16 amount,s16 x,s16 y){if(p>=players)return;actingPlayer=p;pointsAnchor106=1;pointsX106=x;pointsY106=y;awardScore(amount);pointsAnchor106=0;}
void scorePopup106(u16 p,u16 amount){if(popupValue106[p])if((u16)(videoFrames-popupSince106[p])<36){popupValue106[p]+=amount;if(popupValue106[p]>9999)popupValue106[p]=9999;return;}popupErase106(p);popupValue106[p]=amount;popupSince106[p]=videoFrames;popupX106[p]=pointsAnchor106?pointsX106:ax[p];popupY106[p]=pointsAnchor106?pointsY106:ay[p];if(popupX106[p]<0)popupX106[p]=0;if(popupX106[p]>255)popupX106[p]=255;if(popupY106[p]<48)popupY106[p]=48;if(popupY106[p]>184)popupY106[p]=184;}
void popupStep106(void){popupDraw107();}
void overlayReset106(void){badgeReady107=0;popupJob107=0;flameHave107=65535;popupCached106[0]=popupCached106[1]=0;popupValue106[0]=popupValue106[1]=popupLen106[0]=popupLen106[1]=0;badgeActive106=99;badgePending106=badgePublished106=badgeTexture106=65535;badgeMapShown106=0;finalCleared106=0;}

u16 finalBoxArea106(void){if(boss)return 1;if(section)if(camera>=256)return 1;return 0;}
void finalBoxes106(void){if(finalCleared106)return;if(!section)return;if(camera<256)return;badgeErase106();badgeActive106=99;clearFinalBoxes104();finalCleared106=1;}
void itemPosition(u16 kind,u16 i){u16 height;itemPositionNative106(kind,i);if(!chaseActive)return;if(!itemSize)return;height=itemSize<24?24:32;if(itemY+height>192)itemY=192-height;}
s16 lungeDepth106(u16 i){u8 *b;if(growFrame==99)return foes[i].ground;b=(u8 *)&growBounds+(foes[i].kind*GROW_FRAMES+growFrame)*4;return foes[i].y+b[3];}
void badgeErase106(void){badgeMapShown106=0;}
void badgeAward106(u16 p,u16 i){collectBadge(i);badgeStage104[i]=3;badgeOpen[i]=2;badgeWins104++;badgeErase106();badgeActive106=99;badgePending106=65535;actingPlayer=2;awardScore(500);actingPlayer=p;hits[p]++;writeSave();badgeCueText104(i,4);sound(7);coverStamp=999;}
u16 badgeHit106(u16 p){u16 i,n=0,count; s16 dx,dy;if(badgeActive106>=3)return 0;if(badgePublished106==65535||!badgeReady107)return 0;if(!badgeMapShown106)return 0;count=badgeActive106+1;for(i=0;i<count;i++){if(badgeMask106&(1<<i))continue;dx=ax[p]-badgeTargetX106[i];dy=ay[p]-badgeTargetY106[i];if(dx<0)dx=-dx;if(dy<0)dy=-dy;if(dx>10||dy>10)continue;badgeMask106|=1<<i;n=1;hits[p]++;sound(7);break;}if(n){badgeErase106();if(badgeMask106==(1<<count)-1)badgeAward106(p,badgeActive106);}return n;}
void badgeDraw106(void){badgeRender107();}
u16 badgeVblank106(void){if(badgePending106==NO_FRAME)return 0;if(!boss&&badgeActive106<3)badgePublished106=badgePending106;badgePending106=NO_FRAME;return 0;}

void formatPopup106(u16 p){u16 v=popupValue106[p],digit,n=1,started=0;char *t=popupText106+p*6;t[0]='+';digit=0;while(v>=1000){v-=1000;digit++;}if(digit){t[n++]='0'+digit;started=1;}digit=0;while(v>=100){v-=100;digit++;}if(digit||started){t[n++]='0'+digit;started=1;}digit=0;while(v>=10){v-=10;digit++;}if(digit||started)t[n++]='0'+digit;t[n++]='0'+v;t[n]=0;popupDigits106[p]=n;}
