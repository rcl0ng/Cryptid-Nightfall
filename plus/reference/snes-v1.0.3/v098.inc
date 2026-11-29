void resetPose098(void){poseKey098=poseGoal098=poseLength098=poseIndex098=bossIdleKey098=0;}
u8 *bridge098(u16 k){if(!k)return (u8 *)&bossBridge0;if(k==1)return (u8 *)&bossBridge1;if(k==2)return (u8 *)&bossBridge2;if(k==3)return (u8 *)&bossBridge3;if(k==4)return (u8 *)&bossBridge4;if(k==5)return (u8 *)&bossBridge5;if(k==6)return (u8 *)&bossBridge6;return (u8 *)&bossBridge7;}
u8 *poseBounds098(u16 k,u16 f){if(k>7)k=6;if(f>63)f=0;return (u8 *)&bossBounds100+(k*64+f)*4;}
u16 poseReady098(u16 key,u16 hold){return bossVisiblePose063!=NO_FRAME&&bossVisiblePose063%64==key&&!poseLength098&&(u16)(videoFrames-bossVisibleSince063)>=hold;}
u16 idlePose098(void){if(poseReady098(bossIdleKey098,6))bossIdleKey098=(bossIdleKey098+1)%8;return bossIdleKey098;}
void queue098(u16 p){if(poseLength098<16)poseQueue098[poseLength098++]=p;}
u16 pose098(u16 goal){poseKey098=goal;poseLength098=0;return goal;}
void publish098(void){u16 i,j,ok,physical,expected;if(!vblank_flag)return;for(i=0;i<3;i++)if(actorDraw098[i]){ok=1;for(j=0;j<4;j++){physical=sortOn100?sortCells101[i*4+j]:oamMap096[i*4+j];if(oamMemory[physical*4+1]>=224)ok=0;}if(ok&&actorVisible098[i]!=actorDrawFrame098[i]){actorVisible098[i]=actorDrawFrame098[i];actorVisibleSince098[i]=videoFrames;}}
if(targetState097==1&&targetDraw097){ok=1;expected=32;if(bossVisiblePose063==NO_FRAME||bossVisiblePose063%64!=expected)ok=0;for(i=0;i<targetCount097;i++)if(targetHP097[i]){physical=oamMap096[54+i];if(oamMemory[physical*4+1]>=224)ok=0;}targetReady097=ok;if(ok)targetFramesVisible098++;}else targetReady097=0;if(badgeActive106<3&&!boss){ok=1;for(i=0;i<=badgeActive106;i++)if(!(badgeMask106&(1<<i))){physical=oamMap096[55+i];if(oamMemory[physical*4+1]>=224)ok=0;}badgeReady107=ok;}}
u8 *entryData098(u16 k,u16 mask){if(k==1)return mask?(u8 *)&entryMask098_1:(u8 *)&entry098_1;if(k==3)return mask?(u8 *)&entryMask098_3:(u8 *)&entry098_3;if(k==14)return mask?(u8 *)&entryMask098_14:(u8 *)&entry098_14;return mask?(u8 *)&entryMask098_16:(u8 *)&entry098_16;}
u8 *entryBounds098(u16 k){if(k==1)return (u8 *)&entryBounds098_1;if(k==3)return (u8 *)&entryBounds098_3;if(k==14)return (u8 *)&entryBounds098_14;return (u8 *)&entryBounds098_16;}
void spawnEntry098(u16 i){Enemy *e=&foes[i];entryActive098[i]=1;entryStyle098[i]=(wave+i)%3;entryFrame098[i]=0;entrySeen098[i]=NO_FRAME;entryHold098[i]=0;entryToX098[i]=48+pathMode[i]*80;entryToY098[i]=116+pathMode[i]*12;entryFromX098[i]=entryStyle098[i]==0?-40:entryStyle098[i]==1?296:128;e->wx=camera+entryFromX098[i];e->ground=entryStyle098[i]==2?96:entryToY098[i];e->x=e->wx-camera-32;e->y=e->ground-64;e->pose=0;e->size=56;e->dir=entryStyle098[i]==1?-1:1;}
u16 moveEntry098(u16 i){Enemy *e=&foes[i];u16 f=entryFrame098[i],progress,shown=actorVisible098[i];if(!entryActive098[i])return 0;entryAge[i]+=logicStep;if(shown!=NO_FRAME&&shown%16==(entryStyle098[i]==2?f:f%8)){if(entrySeen098[i]!=shown){entrySeen098[i]=shown;entryHold098[i]=0;}else entryHold098[i]=(u16)(videoFrames-actorVisibleSince098[i]);if(entryHold098[i]>=10){if(f<7){entryFrame098[i]++;f++;entrySeen098[i]=NO_FRAME;entryHold098[i]=0;}else{entryActive098[i]=0;actorShown[i]=actorVisible098[i]=NO_FRAME;walkWanted097[i]=0;walkSeen097[i]=NO_FRAME;e->age=0;pathBase[i]=entryToY098[i];return 0;}}}progress=entryAge[i];if(progress>80)progress=80;e->wx=camera+entryFromX098[i]+(entryToX098[i]-entryFromX098[i])*(s16)progress/80;e->ground=entryStyle098[i]==2?96+(entryToY098[i]-96)*(s16)progress/80:entryToY098[i];e->pose=entryStyle098[i]==2?f:f%8;e->size=56;e->x=e->wx-camera-32;e->y=e->ground-64;return 1;}
/* Chapter6 substitutes successive MG candidates with Laser, Rocket, Laser...
   Other chapter eligibility, the campaign step and trainer rockets are unchanged. */
u16 nextWeapon098(void){u16 n=replayRun?replayWeapon098:save.weaponStep[slot],w;
if(cheat)return 3;
if(n<3)w=n+1;else w=1+(n-3)%(stage>=3?4:3);
if(stage==5&&w==2)return (n/4)&1?3:4;
return w;}
/* Old battery-save boss checkpoints may contain an MG. Preserve its remaining
   magazine proportion as a Laser magazine:80 MG rounds correspond to40 laser. */
void highwayLoadout089(void){u16 p;
if(stage!=5)return;
for(p=0;p<2;p++)if(weapon[p]==2){
 weapon[p]=4;rounds[p]=rounds[p]>80?40:(rounds[p]+1)/2;
 cool[p]=0;mgCancel088(p);textdirty=1;
}}

void giveWeapon098(void){u16 p,w=nextWeapon098();for(p=0;p<players;p++)if(hp[p]&&!retired[p]){mgCancel088(p);pending[p]=pendingOff[p]=pendingSawOff[p]=queuedShot[p]=reloadHeld[p]=0;offSamples[p]=off[p]=0;weapon[p]=w;rounds[p]=w==1?18:w==2?80:w==3?6:40;reloadUntil[p]=cool[p]=0;}weapons_taken++;weapon_pickup_mask|=1<<w;if(replayRun)replayWeapon098++;else{if(save.weaponStep[slot]<60000)save.weaponStep[slot]++;writeSave();}iconPending098=chaseActive?2:1;}
u8 *roadAtlas098(void){u16 w=nextWeapon098();if(w==1)return (u8 *)&roadRewards3;if(w==2)return (u8 *)&roadRewards1;if(w==3)return (u8 *)&roadRewards2;return (u8 *)&roadRewards0;}
void migrateWeapons098(void){u16 s,p;for(s=0;s<3;s++){save.weaponStep[s]=save.next[s]?3:0;for(p=0;p<2;p++)if(save.next[s]>=3&&save.gateWeapon[s*2+p]==1)save.gateWeapon[s*2+p]=4;}}
void weaponLabel098(u16 p){u16 x=p?20:0;text062(x,27,"",12);text062(x+4,26,"",8);if(weapon[p]==3){text062(x+4,26,"Rocket",8);text062(x+4,27,"Launcher",8);}else text062(x,27,weapon[p]==0?"PISTOL":weapon[p]==1?"SHOTGUN":weapon[p]==2?"Machine Gun":"LASER",12);}
void bossBadgeHudReference105(void){u16 j;for(j=0;j<3;j++)putMap(14+j,2,0x3c00+153+(badgeCollected(j)?1:0));}
void ufoMark098(void){u16 t=clockn%720;drawUfoMark();t=t<360?t:720-t;ufoEntryX098=(2+t/18)*8+24;ufoEntryY098=78;ufoEntryValid098=1;}
void smolder098(void){u16 j,f=frameShown==NO_FRAME?0:frameShown%64,k=frameShown==NO_FRAME?stage:frameShown/64,t=videoFrames;u8 *b; s16 left,right,top,bottom,cx,cy,w,h,x,y;if(stage==5&&deathClock>=240){left=144;right=208;top=160;bottom=192;}else{if(k>7)return;b=poseBounds098(k,f);left=bx-48+b[0];right=bx-48+b[2];top=by-40+b[1];bottom=by-40+b[3];}w=right-left;h=bottom-top;cx=(left+right)/2;cy=(top+bottom)/2;for(j=0;j<6;j++){x=left+(w>12?w-12:0)*(s16)(j%3)/2-2;y=cy-((t/3+j*7)%((h/2<12)?12:h/2>24?24:h/2));if(y<top-6)y=top-6;mappedEx((32+j)*4,OBJ_SMALL,OBJ_SHOW);setObject((32+j)*4,x,y,3,j&1,0,458,4);}}
void collapse098(void){u16 f=deathFrame098;sceneclock+=logicStep;bx=deathX098;by=collapseStartY098;drawBoss();if(poseReady098(f,10)){if(f<31)deathFrame098++;else if(!collapseReady098){collapseReady098=1;deathY098=by;vesperForm=1;bossHealthDrops063=0;gateStore097();vesperForm=0;clearText();centered(17,"Vesper Has Been Defeated");advancePrompt107();defeatReady=videoFrames+60;dialogueReset097();}}if(collapseReady098&&(s16)(videoFrames-defeatReady)>=0&&dialogueEdge097())startTransform();}

/* Entry decoder is native and bounded to 2048 output bytes. */
