extern char scene44,scene44_end,map44,pal44,bossBeam082;
extern char gameoverPal096,hudTail096,deathIcons096,entrancePal096,entrance096_0,entrance096_1,entrance096_2,entrance096_3,entrance096_4,entrance096_5,entrance096_6;
extern char fieldIcons,giant0,giantmask0,giant1,giantmask1,giant2,giantmask2,giant3,giantmask3,giant4,giantmask4,giant5,giantmask5,giant6,giantmask6,giant7,giantmask7,giant8,giantmask8,giant9,giantmask9,giant10,giantmask10,giant11,giantmask11,giant12,giantmask12,giant13,giantmask13,giant14,giantmask14,giant15,giantmask15,giant16,giantmask16,giant17,giantmask17;
#define spcBoot spcBoot088
#define spcEffect spcEffect088
#define spcLoad spcLoad088
#define spcLoadEffect spcLoadEffect088
#define spcPlay spcPlay088
#define spcProcess spcProcess088
#define spcSetBank spcSetBank088
#define spcStop spcStop088
#include <snes.h>
#include "v100.h"
#include "v101.h"
#include "v102.h"
#include "v103.h"
#include "v104.h"
#include "v105.h"
#include "v106.h"
#include "v107.h"
#include "v108.h"
#define setScreenOn screenOn104
#include <string.h>
volatile u16 workPhase085=0;
void frameBegin085(void);void frameEnd085(void);void frameReset085(void);
u16 barValue082[5],barMaximum082[5];

u16 hudAmmo082[2]={65535,65535},hudWeapon082[2]={65535,65535},hudHP082[2]={65535,65535};
#include "sfx_map.inc"
extern char scene40,scene40_end,map40,pal40;
extern char scene41,scene41_end,map41,pal41;
extern char effects090, paleBoss, roadside, roadsidePal, morph0,morph1,morph2,morphBounds;
extern char highwayMoth,highwayMothMask,highwayMothBounds,highwaySaucer,highwaySaucerMask,highwaySaucerBounds,highwaySaucerPal;
extern char gameover;void startGameOver(void);void gameOverStep(void);
s16 handX096(u16 h);s16 handY096(u16 h);u16 bossLunge(void);void drawRoadside(void);void fakeoutStep(void);void drawCharge(void);void bossHitFlash(void);
u16 entranceShown096=65535,entranceWanted096=0,entranceBuffer096=0,entranceBank096=0,entranceChunk096=0,entranceChunks096=0,entranceHold096=0,entranceReady096=0;volatile u16 entrancePending096=0;u8 *entranceSource096;u16 forestBorn096=0,forestSeen096=0;u16 signBorn096[2],signSeen096[2],signCount096=0,roadPropX096[8],roadPropY096[8];void entranceStep096(void);void drawWreck096(void);u16 roadStopped=0,bossFlash=0,morphClock=0,morphPose=0,morphStep=0,morphHold=0,morphDone=0,gameOverReady=0,gameOverStopped=0,gameOverReloadDown=0;
u16 counterFlash096=0;void counterBoss096(void);u16 boltHP[6],boltRing[6],boltDelay[6];
u16 laserEvents[2]={0,0};
extern char fieldIcons063_0,fieldIcons063_1,fieldIcons063_2,fieldIcons063_3,bossIcons063_0,bossIcons063_1,bossIcons063_2,bossIcons063_3;
u16 bossHealthDrops063=0; s16 ufoDeathY063=78;
void weaponPickup063(u16 left,u16 right,s16 x,s16 y);u8 *bossAtlas063(void);u16 bossBody063(s16 x,s16 y);u16 bossHealth063(u16 form);void waterWave063(u16 i);
extern char waterFrames087;volatile u16 waterDraw087=0;u16 waterPhase087=0,waterLast087=65535,waterClock087=0;
void waterVblank087(void);
extern char redBurst062,fieldIcons062_0,fieldIcons062_1,fieldIcons062_2;u8 *fieldAtlas062(void);
u32 hudScore062[2]={0xffffffff,0xffffffff};u16 hudCredits062=99,hudStage062=99,hudSection062=99;u16 boltOwner062[6],launchOwner062=99;u16 visibleAge062[4],walkAge062[4],actorRendered062[4],gfxJobs062=0,textJobs062=0,dmaTurn062=0,gfxTurn062=0,actorCursor062=0;
u16 rocketAge062[2]={99,99},buckshotFX099[2],buckshotImpacts099=0,buckshotVictims099=0,rocketImpacts062=0,rocketVictims062=0; s16 rocketX062[2],rocketY062[2];
void text062(u16 x,u16 y,char *t,u16 width);u16 attackVisible062(u16 i);void launchEnemy062(u16 i);void rocketImpact062(u16 p);void buckshotImpact099(u16 p);void drawRocket062(void);u8 *enemyBounds062(u16 i);
extern volatile u8 spc_fread,spc_fwrite;
u16 soundDropped=0,soundQueued=0,bossDefeatShown=0;
u16 bossBufferFree(u16 bank);u16 growthBufferFree(u16 layout,u16 bank);
u16 lungeAge[4]={0,0,0,0},burstRadius[4]={18,18,18,18};
#define LUNGE_TIME 66
#define PROJECTILE_TIME 54
void drawFireball(u16 i);void drawBurst(u16 i);
extern char ufoBlast,blankOam,gamefont,healthbars,uiPal,ufomark,cover0,cover1,cover2,cover3,cover4,cover5,cover6,actor12,actor13,actor14,actor15,actor16,actor17,mask12,mask13,mask14,mask15,mask16,mask17,lunge0,lunge1,lunge2,lunge3,lunge4,lunge5,lunge6,lunge7,lunge8,lunge9,lunge10,lunge11,lunge12,lunge13,lunge14,lunge15,lunge16,lunge17,lmask0,lmask1,lmask2,lmask3,lmask4,lmask5,lmask6,lmask7,lmask8,lmask9,lmask10,lmask11,lmask12,lmask13,lmask14,lmask15,lmask16,lmask17,bossDead0,bossDead1,bossDead2,bossDead3,bossDead4,bossDead5,bossDead6;
extern char bossIcons;
extern char lungeB0,lungeB1,lungeB2,lungeB3,lungeB4,lungeB5,lungeB6,lungeB7,lungeB8,lungeB9,lungeB10,lungeB11,lungeB12,lungeB13,lungeB14,lungeB15,lungeB16,lungeB17,lungeC0,lungeC1,lungeC2,lungeC3,lungeC4,lungeC5,lungeC6,lungeC7,lungeC8,lungeC9,lungeC10,lungeC11,lungeC12,lungeC13,lungeC14,lungeC15,lungeC16,lungeC17,bossB0,bossDeadB0,bossB1,bossDeadB1,bossB2,bossDeadB2,bossB3,bossDeadB3,bossB4,bossDeadB4,bossB5,bossDeadB5,bossB6,bossDeadB6,actorBounds,largeBounds,bossBounds,ufobanks;
#define REG(a) (*(volatile u8 *)(a))
#define TITLE 15
#define TRANSFORM 16
#define GAMEOVER 18
#define FAKEOUT 17
#define NO_FRAME 65535
extern char scene39,scene39_end,map39,pal39,dialogFill,formPal,formBounds;
extern char form0;
extern char form1;
extern char form2;
extern char form3;
extern char form4;
extern char form5;
extern char form6;
extern char form7;
extern char form8;
extern char form9;
extern char form10;
extern char form11;
extern char form12;
extern char form13;

extern char grow0mid,grow0hi;
extern char scene38,scene38_end,map38,pal38;
#define SPLASH 0
#define FILEMENU 1
#define STORY 2
#define PLAY 3
#define REVEAL 4
#define RESULTS 5
#define LOST 6
#define SETUP 7
#define CHAPTERS 8
#define OPTIONS 9
#define DELETEFILE 10
#define CREDITS 11
#define INTRO 12
#define BOSSDEATH 13
extern char roadCurves086,roadBends086,roadOffsets092;
s16 roadBend=0;u16 roadCurveOffset=0;
extern char roadsky,roadskymap,roadskypal;
extern char scene20,scene20_end,map20,pal20,scene21,scene21_end,map21,pal21,scene22,scene22_end,map22,pal22,scene23,scene23_end,map23,pal23,scene24,scene24_end,map24,pal24,scene25,scene25_end,map25,pal25,scene26,scene26_end,map26,pal26,scene27,scene27_end,map27,pal27,scene28,scene28_end,map28,pal28,scene29,scene29_end,map29,pal29,scene30,scene30_end,map30,pal30,scene31,scene31_end,map31,pal31,scene32,scene32_end,map32,pal32,scene33,scene33_end,map33,pal33,scene34,scene34_end,map34,pal34,scene35,scene35_end,map35,pal35,scene36,scene36_end,map36,pal36,route6,route7,route8,route9,route10,route11,route12,route13,actor9,actor10,actor11,mask9,mask10,mask11,boss3,boss4,boss5,boss6,bossPals,feedback,roadtiles,roadtiles_end,roadmap,roadpal,chaseProps,roadPX,roadPY,roadMode;

extern char actor0,actor1,actor2,actor3,actor4,actor5,actor6,actor7,actor8,actorPals,mask0,mask1,mask2,mask3,mask4,mask5,mask6,mask7,mask8,boss0,boss1,boss2,scene19,scene19_end,map19,pal19,scene12,scene12_end,map12,pal12,scene13,scene13_end,map13,pal13,scene14,scene14_end,map14,pal14,route3,route4,route5;
extern char scene15,scene15_end,map15,pal15,scene16,scene16_end,map16,pal16,scene17,scene17_end,map17,pal17,scene18,scene18_end,map18,pal18;
extern char sprites,sprites_end,spal,SOUNDBANK__0,SOUNDBANK__1,SOUNDBANK__2,bossframes,route0,route1,route2;
extern char scene0,scene0_end,map0,pal0;
extern char scene1,scene1_end,map1,pal1;
extern char scene2,scene2_end,map2,pal2;
extern char scene3,scene3_end,map3,pal3;
extern char scene4,scene4_end,map4,pal4;
extern char scene5,scene5_end,map5,pal5;
extern char scene6,scene6_end,map6,pal6;
extern char scene7,scene7_end,map7,pal7;
extern char scene8,scene8_end,map8,pal8;
extern char scene9,scene9_end,map9,pal9;
extern char scene10,scene10_end,map10,pal10;
extern char scene11,scene11_end,map11,pal11;

typedef struct {u16 magic,version,created[3],diff[3],cheat[3],next[3],clear[3],badges[3],best[3],checkpoint[3],badgesHi[3],scoreReserved;u32 runTotal[6],chapterStart[6];u16 scoreReservedEnd,check;} V7Save;
typedef struct {u16 magic,version,created[3],diff[3],cheat[3],next[3],clear[3],badges[3],best[3],checkpoint[3],badgesHi[3],scoreReserved;u32 runTotal[6],chapterStart[6];u16 scoreReservedEnd,bossGate[3],gatePlayers[3],gateCredits[3],gateHP[6],gateWeapon[6],gateRounds[6],gateAmmo[6],gateHealthUsed[3],check;} V8Save;
typedef struct {u16 magic,version,created[3],diff[3],cheat[3],next[3],clear[3],badges[3],best[3],checkpoint[3],badgesHi[3],scoreReserved;u32 runTotal[6],chapterStart[6];u16 scoreReservedEnd,bossGate[3],gatePlayers[3],gateCredits[3],gateHP[6],gateWeapon[6],gateRounds[6],gateAmmo[6],gateHealthUsed[3],weaponStep[3],weaponReserved098,check;} V9Save;
typedef struct {u16 magic,version,created[3],diff[3],cheat[3],next[3],clear[3],badges[3],best[3],checkpoint[3],badgesHi[3],scoreReserved;u32 runTotal[6],chapterStart[6];u16 scoreReservedEnd,bossGate[3],gatePlayers[3],gateCredits[3],gateHP[6],gateWeapon[6],gateRounds[6],gateAmmo[6],gateHealthUsed[3],weaponStep[3],weaponReserved098,creditValid106[3],creditStage106[3],creditBalance106[3],gateForm106[3],check;} Save;
typedef struct {u16 magic,version,created[3],diff[3],cheat[3],next[3],clear[3],badges[3],best[3],checkpoint[3],check;} V5Save;
typedef struct {u16 magic,version,created[3],diff[3],cheat[3],next[3],clear[3],badges[3],best[3],check;} OldSave;
typedef struct {u16 magic,version,clear[3],badges[3],cheated[3],best[3],check;} Legacy;
V9Save v9save106;
typedef struct {s16 x,y;u16 hp,age,kind,active,flash,lunge; s16 wx,ground,coverWX,coverY;u16 size,pose;s16 dir;u16 cover;} Enemy;
typedef struct {s16 x,y;u16 age,active,target,boss;s16 sx,sy,tx,ty;} Bolt;

extern char hudWeapons,rewardTiles,roadRewards0,roadRewards1,roadRewards2,growWide;
extern char grow0,growmask0;
extern char grow1,growmask1;
extern char grow2,growmask2;
extern char grow3,growmask3;
extern char grow4,growmask4;
extern char grow5,growmask5;
extern char grow6,growmask6;
extern char grow7,growmask7;
extern char grow8,growmask8;
extern char grow9,growmask9;
extern char grow10,growmask10;
extern char grow11,growmask11;
extern char grow12,growmask12;
extern char grow13,growmask13;
extern char grow14,growmask14;
extern char grow15,growmask15;
extern char grow16,growmask16;
extern char grow17,growmask17;

#define HUD_BOTTOM 48
#define GROW_FRAMES 8
extern char growBounds;
extern char growmaskB0;
extern char growmaskB1;
extern char growmaskB2;
extern char growmaskB3;
extern char growmaskB4;
extern char growmaskB5;
extern char growmaskB6;
extern char growmaskB7;
extern char growmaskB8;
extern char growmaskB9;
extern char growmaskB10;
extern char growmaskB11;
extern char growmaskB12;
extern char growmaskB13;
extern char growmaskB14;
extern char growmaskB15;
extern char growmaskB16;
extern char growmaskB17;

extern char growB0;
extern char growB1;
extern char growB2;
extern char growB3;
extern char growB4;
extern char growB5;
extern char growB6;
extern char growB7;
extern char growB8;
extern char growB9;
extern char growB10;
extern char growB11;
extern char growB12;
extern char growB13;
extern char growB14;
extern char growB15;
extern char growB16;
extern char growB17;

#define ENDING 14
u16 continueWait[2]={0,0},continueDrawn[2]={0,0},continueReady[2]={0,0};
u16 lungeTarget[4],bossTarget=0; s16 lungeFromX[4],lungeFromY[4],lungeToX[4],bossLungeX=0,bossLungeY=0,deathCenterX[4],deathCenterY[4];
u16 continueReloadDown[2]={0,0};
void handleContinues(void);void drawContinues(void);u16 hitPickup(u16 p);u8 *growthDataB(u16 k);u8 *growthMaskB(u16 k);
u16 hudLayoutDirty=1,laserFlash[2]={0,0};
u16 weaponTile(u16 w);
u16 credits=0,runActive=0,advanceRun=0,spentCredits=0,creditsTaken=0,actingPlayer=0;
u16 respawnTimer[2]={0,0},retired[2]={0,0},hitDamage=0;
u32 scoreP[2]={0,0},chapterBase[2]={0,0};
u16 bossShotSent=0,vesperForm=0,transformPage=0,transformShown=0,transformReady=0,transformLast=0,defeatReady=0;
u16 burstLeft[2]={0,0};
u16 mgPull088[2],mgHeld088[2],mgQueued088[2],mgAudioLeft088[2],mgAudioLive088[2],mgBursts088[2],mgAudioStops088=0;
void sound(u16 kind);void spcBurst088(u16 p,u16 count);void mgCancel088(u16 p);void mgStep088(u16 p);void mgBulletSound088(void);
void startTransform(void);void transformStep(void);void dialoguePanel(void);u8 *formData(u16 f);
u16 sectionQuota=0,travelQuota=0,ambushIndex=0,ambushUntil=0,ambushStops=0,finalStarted=0,finalUntil=0,finalFrames=0,finalWaves=0;
u16 lootKills096=0,lootNext096=0,lootActive096[4],lootAge096[4],lootType096[4];s16 lootWX096[4],lootY096[4];u16 badgeAge096[3],badgeStarted096[3];u16 badgeReady[3],supplyReady[8],supplyType[8];
u16 rewardOldX[12],rewardOldY[12],rewardOldW[12],rewardOldH[12];
u16 largeReadyFrame=0;volatile u16 growthFence=0,bossFence=0;
u16 growBuffer=0,growUploadBuffer=0,growFrame=99,growWanted=0,growLayout=0,growTarget=0;
u16 waterEntry[4],entryAge[4],waterSplashes=0;u16 endingKind=0,endingPage=0,endingShown=0,endingReady=0,endingLast=0;
u16 supplyVisit088=0,supplyLayout088=0;
u16 bossDropActive=0,bossDropType=0,bossDropAge=0,bossDropLast=99,bossDropsTaken=0; s16 bossDropX=48,bossDropY=48;
u16 badgeGrace096(void);void drawLoot096(void);void dropLoot096(u16 i);u16 hitLoot096(u16 p);void grantSupply(u16 t,u16 p);void bossSupplyStep(void);
u16 sectorSpawns=0,roadNmiLate=0,projectileFrame[6];
static const u16 chapterRoster[42]={0,3,4,5,6,7, 1,3,4,5,6,7, 2,3,5,6,7,2, 12,5,7,12,10,14, 8,9,10,11,13,14, 1,3,14,16,1,14, 8,9,10,11,13,16};
static const u16 attackRole[18]={0,0,0,0,0,0,0,1,1,1,1,2,0,1,1,0,1,0};
static const u16 stopCamera[28]={48,144,64,192, 72,176,40,152, 32,128,88,200, 64,160,48,184, 40,136,80,192, 56,152,72,176, 64,184,32,144};
s16 supplyWX[8]={74,130,206,276,330,394,448,476},supplyWY[8]={144,168,120,152,176,128,152,176};
static const u16 waterWX[6]={88,272,440,112,300,456},waterWY[3]={148,164,148};
void encounterStep(u16 alive);void hud(void);u16 creditAllowance(void);void freshPistols(void);void initEncounter(void);void resolveDeaths(void);void damagePlayer(u16 p,u16 heavy);void requestGrowth(u16 f);void clearReward(u16 i);void rewardMap(u16 id,s16 x,s16 y,u16 base,u16 w,u16 h);void endingStep(void);void startEnding(void);void roadCommit(void);void roadRewardsLoad(void);void drawHudWeapon(u16 p);void rewardWeapon096(u16 id,s16 x,s16 y,u16 w);u16 weaponPiece096(u16 w,u16 i);u16 activeTarget(u16 preferred);void spawnSupply(u16 i,u16 p);u8 *growthData(u16 k);u8 *growthMask(u16 k);

Save save;V8Save v8save;V7Save v7save;V5Save v5save;OldSave oldsave;Legacy legacy;Enemy foes[4];Bolt bolts[6];
volatile u16 queuedShot[2]={0,0},queuedStart=0;u16 logicStep=1,lastLogicFrame=0,nextSpawn=1,cameraNext=0;
u16 maxHP=20,bossMaxHP=44,trainerRefill[2]={0,0};
u16 giantSlot=99,largeWanted=0,largeShown=99,largeChunk=0;volatile u16 largePending=0;
u16 deathAge[4]={0,0,0,0},enemyDeaths=0,bossDeaths=0,trainerRefills=0,giantAttacks=0,deathClock=0,bossIntroPage=99;
u16 barSeen[5]={0,0,0,0,0};u16 barX[5]={99,99,99,99,99},barY[5]={99,99,99,99,99},barW[5]={0,0,0,0,0};
/* QA fault injection: hold graphics uploads to exercise visible-attack gating. */
volatile u16 graphicsHold=0;
u16 dmaLateKind[6]={0,0,0,0,0,0};
u16 ppuRangeOver=0,ppuTimeOver=0,maxLineTiles=0,maxLineObjects=0;
u16 spriteCulled=0,dmaLate=0,perspectiveFrames=0;extern u8 tileBudget[28],objectBudget[28];u8 spriteSeen[128];
s16 itemX=0,itemY=0;u16 itemSize=0,itemDepth=0;
u16 replayRun=0,replayCheckpoint=0;u16 introAdvances=0;u16 chapterPage=0,vesperChanged=0;u16 reloadUntil[2]={0,0},reloadHeld[2]={0,0},pendingSawOff[2]={0,0},damageUntil[2]={0,0},tagShown[2]={99,99},hitShown[2]={99,99};
s16 shotX[2]={0,0},shotY[2]={0,0};
u16 actorBuffer[4]={0,0,0,0},uploadBuffer=0;u8 roadH[10]={96,0,0,127,0,0,1,0,0,0},roadV[10]={96,255,255,96,0,0,1,255,255,0};
u16 chaseActive=0,roadY=0,roadX=384,roadFrames=0,actorPart=0,uploadSlot=0,uploadFrame=0;
dmaMemory roadModePtr,roadXPtr,roadYPtr,roadHPtr,roadVPtr;
u16 offSamples[2]={0,0},pendingOff[2]={0,0};
u16 coverLast=999;
u16 resumeSection=0,resumeBattle=0;
u16 section=0,dialogKind=0,dialogPage=0,dialogShown=0,dialogLength=0,dialogPrinted=0;volatile u16 videoFrames=0;u16 dialogLast=0,dialogReady=0,dialogReveals=0,dialogAdvances=0;
u8 *actorSource,*actorPalette,*bossSource,*bossPalette,*giantSource,*giantPalette;u16 actorTarget=0,jobSlot=0,jobFrame=0;volatile u16 actorJobReady=0;
u16 actorWanted[4],actorShown[4]={NO_FRAME,NO_FRAME,NO_FRAME,NO_FRAME};volatile u16 actorPending=0;
u16 badgeOpen[3],sections_completed=0,scaled_attacks=0;
u16 state=0,stage=0,slot=0,difficulty=1,cheat=0,players=1,menuline=0,tick=0,clockn=0,score=0,wave=0,boss=0;
u16 hp[2],ammo[2],weapon[2],rounds[2],cool[2],inv[2],prevpad[2],pad[2],pressed[2],fire[2],pending[2],off[2],flashshot[2];
s16 ax[2]={112,144},ay[2]={112,112};
u16 gun=0,raw=0,oldraw=0,gunstart=0,latched=0,samplegun=0,textdirty=1,sceneclock=0,paused=0,musicOn=1,sfxOn=1;
u16 camera=0,scroll_pixels=0,scroll_stops=0,crate[8],shots[2],hits[2],notice=0,noticeType=0,track=99;
u16 bphase=0,btimer=0,bcycle=0,weak=0,weakHP=0,guardHP=0,bdefended=0,exposure=0,bossHP=0;
s16 bx=112,by=128,partx=112,party=98;
volatile u16 framePending=0,frameWanted=0,scrollPending=0,columnPending=0,columnWanted=32,cameraWanted=0;u16 frameShown=NO_FRAME;volatile u16 bossDrawReady063=0,bossDrawPose063=NO_FRAME,bossVisiblePose063=NO_FRAME,bossVisibleSince063=0;volatile u16 bossChunk=0;
u16 rosterSeen[14]={0,0,0,0,0,0,0,0,0,0,0,0,0,0};
u16 ranged_attacks=0,lunge_projectiles=0,lastSound=0,soundCounts[17]={0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0},bgJobs=0,actorJobs=0;
u16 projectiles_spawned=0,projectiles_destroyed=0,parts_destroyed=0,weapons_taken=0,weapon_pickup_mask=0,enemy_lunges=0,boss_cycles=0,intro_shots_blocked=0;
static const char *shortnames[7]={"FOREST","BRIDGE","SWAMP","OUTPOST","CBI","CHASE","LAB"};
static const char *names[7]={"BLACKWOOD FOREST","MOTHMAN CROSSING","BLACKWATER SWAMP","DESERT RESEARCH OUTPOST","THE CBI CONSPIRACY","HIGHWAY TO THE UNKNOWN","PROJECT NIGHTFALL"};
static const char *bossnames[7]={"THE BLACKWOOD BRUTE","MOTHMAN","RIVER MONSTER","THE SANDSTRIDER","CONTAINMENT WARDEN","THE STRANGE SAUCER","DR VESPER"};
static const char *diffs[3]={"ROOKIE","FIELD AGENT","VETERAN"};
static const char *weapons[4]={"PISTOL","SHOTGUN","MACHINE GUN","ROCKETS"};
static const u16 entrances[6]={80,120,176,96,160,136};
static const u16 roster[42]={3,4,5,0,7,6,3,4,1,6,8,5,3,5,1,2,7,6,12,6,14,0,10,4,13,10,11,14,8,2,3,1,14,15,16,17,9,10,11,13,14,16};
const s16 coverWX[8]={54,116,190,250,318,382,444,500};
static const u16 groundY[6]={112,144,184,128,168,152};
const u16 coverY[8]={120,184,152,104,176,136,192,160};
const u16 coverKind[8]={0,1,2,3,1,0,3,2};
u16 coverMap[896],coverStamp=999,encounterSeed=0;
u16 bossUploadReady096=0;u16 bossBuffer=0,bossUploadBuffer=0,bossSmall=0,bossUploadSmall=0;u16 bossFrameSize=80,actorFrameSize[4]={32,32,32,32},bossTalkShown=0,bossTalkLast=0,bossTalkReady=0;
u16 pathDepth[4],pathMode[4],attackAt[4],attackSent[4],pathBase[4],walkCycle[4],airKills=0;
static const s16 crateWX[4]={342,468,0,0},crateWY[4]={112,164,148,148};
const s16 badgeWX[3]={148,120,432},badgeWY[3]={80,80,104};
u16 flying(u16 k);u16 depthPriority(u16 i);void drawActor(u16 i);void moveEnemy(u16 i);u16 moveEnemyFast085(u16 i);void spawnEnemy(u16 i);void awardScore(u16 n);u16 enemyMaxHP(u16 k);void pollGun(void);void finishBars(void);void putMap(u16 x,u16 y,u16 n);void eraseBars(void);void healthBar(u16 id,s16 x,s16 y,u16 width,u16 value,u16 maximum);void limitSprites(void);void beginGiant(u16 i);void releaseGiant(void);void drawGiant(u16 i);void killEnemy(u16 i);void deathEnemy(u16 i);void bossDeath(void);void startBossDeath(void);void itemPosition(u16 kind,u16 i);void drawItems(void);void drawUfoMark(void);u8 *largeData(u16 k);u8 *largeMask(u16 k);u8 *deadData(u16 k);u8 *coverData(u16 k);u16 occluded(u16 i,s16 x,s16 y);
void roadTick092(void);void roadSetup(void);void roadVblank(void);void drawFeedback(void);void doReload(u16 p);void drawCover(void);void highwayLoadout089(void);void startChapter(u16 n);void saveRunScore(void);void startDialogue(u16 k);void continueSection(void);void consoleVblank(void);void scene(u16 s);void enter(u16 s);void beginStage(void);void song(u16 n);void hurt(u16 p);void shoot(u16 p);
u16 countBadges(u16 chapter){u16 i,n=0;for(i=0;i<3;i++)if(chapter<5){if(save.badges[slot]&(1<<(chapter*3+i)))n++;}else if(save.badgesHi[slot]&(1<<((chapter-5)*3+i)))n++;return n;}
#include "v097.h"
#include "v098.h"
#include "projection085.h"
u16 checksum(void){u16 i,c=0x71a3;u16 *p=(u16 *)&save;for(i=0;i<(sizeof(Save)/2-1);i++)c^=p[i]+i*31;return c;}
void writeSave(void){save.magic=0x4e46;save.version=10;save.check=checksum();consoleCopySram((u8 *)&save,sizeof(Save));statsWrite108();}
void readSaveBody108(void){u16 i,c=0x71a3;u16 *p;consoleLoadSram((u8 *)&save,sizeof(Save));if(save.magic==0x4e46&&save.version==10&&save.check==checksum())return;
consoleLoadSram((u8 *)&v9save106,sizeof(V9Save));p=(u16 *)&v9save106;for(i=0;i<sizeof(V9Save)/2-1;i++)c^=p[i]+i*31;
if(v9save106.magic==0x4e46&&v9save106.version==9&&v9save106.check==c){memset(&save,0,sizeof(Save));memcpy(&save,&v9save106,sizeof(V9Save)-2);for(i=0;i<3;i++)if(save.bossGate[i]){save.creditValid106[i]=1;save.creditStage106[i]=save.next[i];save.creditBalance106[i]=save.gateCredits[i];}writeSave();return;}c=0x71a3;
/* v6 retains all progress; it did not store cumulative run scores. */
consoleLoadSram((u8 *)&v8save,sizeof(V8Save));p=(u16 *)&v8save;for(i=0;i<91;i++)c^=p[i]+i*31;
if(v8save.magic==0x4e46&&v8save.version==8&&v8save.check==c){memset(&save,0,sizeof(Save));memcpy(&save,&v8save,182);migrateWeapons098();writeSave();return;}c=0x71a3;
consoleLoadSram((u8 *)&v7save,sizeof(V7Save));p=(u16 *)&v7save;for(i=0;i<55;i++)c^=p[i]+i*31;
if(v7save.magic==0x4e46&&v7save.version==7&&v7save.check==c){memset(&save,0,sizeof(Save));memcpy(&save,&v7save,110);migrateWeapons098();writeSave();return;}c=0x71a3;
if(save.magic==0x4e46&&save.version==6){p=(u16 *)&save;for(i=0;i<29;i++)c^=p[i]+i*31;if(p[29]==c){memset(save.bossGate,0,80);memset(save.runTotal,0,48);save.scoreReserved=save.scoreReservedEnd=0;writeSave();return;}c=0x71a3;}
consoleLoadSram((u8 *)&v5save,sizeof(V5Save));p=(u16 *)&v5save;for(i=0;i<26;i++)c^=p[i]+i*31;
if(v5save.magic==0x4e46&&v5save.version==5&&v5save.check==c){memset(&save,0,sizeof(Save));memcpy(&save,&v5save,52);writeSave();return;}c=0x71a3;
consoleLoadSram((u8 *)&oldsave,sizeof(OldSave));p=(u16 *)&oldsave;for(i=0;i<23;i++)c^=p[i]+i*31;
if(oldsave.magic==0x4e46&&oldsave.version==3&&oldsave.check==c){memset(&save,0,sizeof(Save));memcpy(&save,&oldsave,46);writeSave();return;}
consoleLoadSram((u8 *)&legacy,sizeof(Legacy));c=0x71a3;p=(u16 *)&legacy;for(i=0;i<14;i++)c^=p[i]+i*31;memset(&save,0,sizeof(Save));
if(legacy.magic==0x4e46&&legacy.version==1&&legacy.check==c){for(i=0;i<3;i++){save.clear[i]=legacy.clear[i]&7;save.badges[i]=legacy.badges[i]&511;save.best[i]=legacy.best[i];if(save.clear[i]||save.badges[i]){save.created[i]=1;save.diff[i]=1;save.cheat[i]=legacy.cheated[i]?1:0;while(save.next[i]<2&&(save.clear[i]&(1<<save.next[i])))save.next[i]++;}}}writeSave();}
void centered(u16 y,char *t){u16 i,x=(32-strlen(t))/2;for(i=0;t[i];i++)putMap(x+i,y,0x3c00+((t[i]>=32&&t[i]<=126)?t[i]-32:31));}
u8 *actorData(u16 k){if(k==0)return (u8 *)&actor0;if(k==1)return (u8 *)&actor1;if(k==2)return (u8 *)&actor2;if(k==3)return (u8 *)&actor3;if(k==4)return (u8 *)&actor4;if(k==5)return (u8 *)&actor5;if(k==6)return (u8 *)&actor6;if(k==7)return (u8 *)&actor7;if(k==8)return (u8 *)&actor8;if(k==9)return (u8 *)&actor9;if(k==10)return (u8 *)&actor10;if(k==11)return (u8 *)&actor11;if(k==12)return (u8 *)&actor12;if(k==13)return (u8 *)&actor13;if(k==14)return (u8 *)&actor14;if(k==15)return (u8 *)&actor15;if(k==16)return (u8 *)&actor16;return (u8 *)&actor17;}
u8 *maskData(u16 k){if(k==0)return (u8 *)&mask0;if(k==1)return (u8 *)&mask1;if(k==2)return (u8 *)&mask2;if(k==3)return (u8 *)&mask3;if(k==4)return (u8 *)&mask4;if(k==5)return (u8 *)&mask5;if(k==6)return (u8 *)&mask6;if(k==7)return (u8 *)&mask7;if(k==8)return (u8 *)&mask8;if(k==9)return (u8 *)&mask9;if(k==10)return (u8 *)&mask10;if(k==11)return (u8 *)&mask11;if(k==12)return (u8 *)&mask12;if(k==13)return (u8 *)&mask13;if(k==14)return (u8 *)&mask14;if(k==15)return (u8 *)&mask15;if(k==16)return (u8 *)&mask16;return (u8 *)&mask17;}
u8 *deadData(u16 k){if(k==0)return (u8 *)&bossDead0;if(k==1)return (u8 *)&bossDead1;if(k==2)return (u8 *)&bossDead2;if(k==3)return (u8 *)&bossDead3;if(k==4)return (u8 *)&bossDead4;if(k==5)return (u8 *)&bossDead5;return (u8 *)&bossDead6;}
u8 *coverData(u16 k){if(k==0)return (u8 *)&cover0;if(k==1)return (u8 *)&cover1;if(k==2)return (u8 *)&cover2;if(k==3)return (u8 *)&cover3;if(k==4)return (u8 *)&cover4;if(k==5)return (u8 *)&cover5;return (u8 *)&cover6;}
u16 badgeCollected(u16 i){if(stage<5)return (save.badges[slot]&(1<<(stage*3+i)))?1:0;return (save.badgesHi[slot]&(1<<((stage-5)*3+i)))?1:0;}
void collectBadge(u16 i){coverStamp=999;if(stage<5)save.badges[slot]|=1<<(stage*3+i);else save.badgesHi[slot]|=1<<((stage-5)*3+i);}
u16 heroScene(void){if(stage<3)return (dialogKind==2?6:3)+stage;return 28+(stage-3)*2+(dialogKind==2?1:0);}
u16 levelScene(void){if(stage<3)return section?12+stage:stage;return 20+(stage-3)*2+section;}
u8 *routeData(void){u16 k=stage<3?stage+section*3:6+(stage-3)*2+section;
if(k==0)return (u8 *)&route0;if(k==1)return (u8 *)&route1;if(k==2)return (u8 *)&route2;if(k==3)return (u8 *)&route3;if(k==4)return (u8 *)&route4;if(k==5)return (u8 *)&route5;if(k==6)return (u8 *)&route6;if(k==7)return (u8 *)&route7;if(k==8)return (u8 *)&route8;if(k==9)return (u8 *)&route9;if(k==10)return (u8 *)&route10;if(k==11)return (u8 *)&route11;if(k==12)return (u8 *)&route12;return (u8 *)&route13;}
void clearText(void){u16 y;popupJob107=0;popupValue106[0]=popupValue106[1]=0;hudTextEpoch105++;hudBadgesValid105=counterValid105=0;arenaHudForce102=1;hudLayoutDirty=1;for(y=0;y<5;y++)barW[y]=0;for(y=0;y<28;y++)consoleDrawText(0,y,"                                ");}
const u8 oamMap096[128]={63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,120,121,122,123,124,125,126,127,0,1,46,47,48,49,6,7,10,11,12,13,14,15,81,82,34,35,36,5,79,80,8,9,57,58,59,60,61,62,2,3,4,37,83,84,50,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,51,52,53,54,55,56,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,114,115,116,117,118,119,38,39,40,41,42,43,44,45};
void mappedEx(u16 id,u8 size,u8 show);
void mappedVisible(u16 id,u8 show);
/* Explicit SNES OAM encoding avoids the SDK binary's flip-argument mismatch. */
void setObject(u16 id,s16 x,s16 y,u16 priority,u16 hflip,u16 vflip,u16 tile,u16 pal);
void hideAll(void){u16 i;frameReset085();for(i=0;i<128;i++)mappedVisible(i*4,OBJ_HIDE);}
u16 tile(u16 n){return ((n>>2))*64+((n&3))*4;}
void sprite(u16 id,s16 x,s16 y,u16 n,u16 flip){u16 roadReward=0,g=448+((n&7))*2+((n>>3))*32;if(id>=64&&id<=71)roadReward=1;if(id>=20&&id<=22)roadReward=1;if(chaseActive&&roadReward){if(itemSize<24){g=448+((n==0?7:n==1?8+(stage+section)%3:n==2?15:13)%8)*2+((n==0?7:n==1?8+(stage+section)%3:n==2?15:13)/8)*32;x+=8;y+=8;if(y<HUD_BOTTOM||y>223||x<=-16||x>=256)return;mappedEx(id*4,OBJ_SMALL,OBJ_SHOW);setObject(id*4,x,y,3,flip!=0,0,g,3);return;}g=384+n*4;if(y<HUD_BOTTOM||y>223||x<=-32||x>=256)return;mappedEx(id*4,OBJ_LARGE,OBJ_SHOW);setObject(id*4,x,y,2,0,0,g,6);return;}x+=8;y+=8;if((state==PLAY||state==REVEAL||state==BOSSDEATH)&&y<HUD_BOTTOM)return;if(y<0||y>223||x<=-16||x>=256)return;if(boss&&(state==PLAY||state==REVEAL||state==BOSSDEATH))g=448+((n&7))*2+((n>>3))*32;mappedEx(id*4,OBJ_SMALL,OBJ_SHOW);setObject(id*4,x,y,3,flip!=0,0,g,3);}

/* SDK binary takes vertical flip before horizontal flip; verified against PPU OAM. */
u16 uploadActor64(u8 *source,u16 target,u8 *palette,u16 paletteTarget);u16 uploadTallChunk(u8 *source,u16 target,u8 *palette,u16 paletteTarget);
/* Alternate pending text and graphics jobs: firing cannot starve actor/lunge art. */
void waterVblank087(void){u8 *p;if(!waterDraw087){waterClock087=0;return;}if(++waterClock087>=6){waterClock087=0;if(++waterPhase087==6)waterPhase087=0;}if(waterLast087==waterPhase087)return;p=(u8 *)&waterFrames087+waterPhase087*128;dmaCopyVram(p,0x5c60,64);dmaCopyVram(p+64,0x5d60,64);waterLast087=waterPhase087;if(!(REG(0x4212)&128)){dmaLate++;}}
u8 beamShadow087[544];volatile u16 beamStart087=0;u16 beamShadowReady087=0,beamVisualClock087=0,beamVisualX087=0;
void beamShadowDraw087(void);void beamOamCommit087(void);void beamShadowLatch087(void);
/* Commit only a completed frame's shadow; never read a partially built OAM list. */
void beamRefresh087(void){if(!boss||stage!=5||targetState097!=3){beamShadowReady087=0;return;}if(vblank_flag){beamShadowLatch087();beamShadowReady087=1;}if(!beamShadowReady087)return;beamVisualClock087=(u16)(videoFrames-beamStart087);if(beamVisualClock087>84)beamVisualClock087=84;beamShadowDraw087();beamOamCommit087();if(!(REG(0x4212)&128))dmaLate++;}
void bossDMA(void){u16 savedPhase085=workPhase085,job=0,row,textBusy=0,defer=0;workPhase085=13;u8 *p;u16 status=REG(0x213e);beamRefresh087();
/* SDK commits OAM before this hook. Only acknowledge a completed body draw. */
if(vblank_flag&&bossDrawReady063&&oamMemory[253]<224){if(arenaBoss102){REG(0x2101)=0x60+arenaDrawBank102;arenaDisplay102=arenaDrawBank102;}if(bossVisiblePose063!=bossDrawPose063){bossVisiblePose063=bossDrawPose063;bossVisibleSince063=videoFrames;}}
if(!vblank_flag)textBusy=1;if(graphicsHold)textBusy=1;if(scr_txt_dirty==2)textBusy=1;
if(!textBusy){dmaTurn062^=1;if(iconPending098||columnPending||entrancePending096||framePending||largePending||actorJobReady){if(dmaTurn062)defer=1;}if(!scr_txt_dirty||defer)gfxTurn062++;}
if(state==PLAY||state==REVEAL||state==BOSSDEATH){if(status&64)ppuRangeOver++;if(status&128)ppuTimeOver++;}
if(chaseActive&&!arenaBoss102){REG_HDMAEN=0;roadVblank();}
if(scr_txt_dirty){if(!defer){textBusy=1;if(vblank_flag&&scr_txt_dirty==1){job=1;if(arenaHudReady102){dmaCopyVram(sweepBackground102,arenaBoss102?0x7800:0x7000,2048);scr_txt_dirty=0;}textJobs062++;}}}
sceneCommit104();
videoFrames++;
flashPhase097++;if(flashPhase097==3)flashPhase097=0;flashPalette097=bossFlash&&!flashPhase097?512:0;flashPublish097();
arenaRoadBytes102=0;if(!textBusy)arenaRoadBytes102=arenaRoadVblank102();
if(sweepVblank102(textBusy||arenaRoadBytes102)){job=6;}
else if(!textBusy&&!arenaRoadBytes102&&badgeVblank106()){job=7;}
else if(!textBusy&&!arenaRoadBytes102&&!framePending&&targetUIVblank103()){job=7;}
else if(!textBusy&&!arenaRoadBytes102&&iconPending098){if(iconPending098==2){if(arenaBoss102){dmaCopyVram(roadAtlas098(),0x1800,2048);dmaCopyVram(roadAtlas098(),0x3800,2048);}else dmaCopyVram(roadAtlas098(),0x5800,2048);iconPending098=1;}else{if(arenaBoss102){dmaCopyVram(bossAtlas063(),0x1c00,2048);dmaCopyVram(bossAtlas063(),0x3c00,2048);}else dmaCopyVram(boss?bossAtlas063():fieldAtlas062(),0x5c00,2048);iconPending098=0;popupHave107[0]=popupHave107[1]=65535;flameHave107=65535;waterLast087=65535;}}
else if(!textBusy&&!arenaRoadBytes102&&columnPending){job=2;p=routeData();p+=(columnWanted-32)*896;dmaCopyVram(p,(columnWanted%36)*448,896);if(!(REG(0x4212)&128)){dmaLate++;dmaLateKind[2]++;}columnPending=0;bgJobs++;}
else if(!textBusy&&!arenaRoadBytes102&&entrancePending096&&(s16)(videoFrames-entranceReady096)>=0){p=entranceSource096+entranceChunk096*1024;dmaCopyVram(p,(arenaBoss102?(entranceBank096?0x2000:0):(entranceBank096?0x5000:0x4000))+entranceChunk096*512,1024);if(!entranceChunk096)dmaCopyCGram(&entrancePal096,128,32);if(!(REG(0x4212)&128)){dmaLate++;dmaLateKind[3]++;}entranceChunk096++;if(entranceChunk096==entranceChunks096){entranceShown096=entranceWanted096;entranceBuffer096=entranceBank096;entrancePending096=0;entranceHold096=0;}}
else if(!textBusy&&!arenaRoadBytes102&&framePending&&!bossFence&&arenaFree102(bossUploadBuffer)){job=3;
p=bossSource;p+=bossChunk*1024;dmaCopyVram(p,(arenaBoss102?(bossUploadBuffer?0x2000:0):(bossUploadBuffer?0x5000:0x4000))+bossChunk*512,2048);if(!bossChunk)dmaCopyCGram(bossPalette,128,32);if(!(REG(0x4212)&128)){dmaLate++;dmaLateKind[3]++;}bossChunk+=2;if(bossChunk==6){bossBuffer=bossUploadBuffer;bossFence=2;bossSmall=bossUploadSmall;frameShown=frameWanted;framePending=0;bossChunk=0;}}
else if(!textBusy&&!arenaRoadBytes102&&actorJobReady&&largePending&&!(gfxTurn062&3)){job=5;if(!uploadActor64(actorSource,actorTarget,actorPalette,192+jobSlot*16)){dmaLate++;dmaLateKind[5]++;}actorShown[jobSlot]=jobFrame;actorPending&=~(1<<jobSlot);actorJobReady=0;actorJobs++;}
else if(!textBusy&&!arenaRoadBytes102&&largePending&&!growthFence&&(s16)(videoFrames-largeReadyFrame)>=0&&growthBufferFree(growLayout,growUploadBuffer)){job=4;p=giantSource;if(growLayout){if(!largeChunk)dmaCopyCGram(giantPalette,128,32);dmaCopyVram(p,growTarget,2048);if(!(REG(0x4212)&128)){dmaLate++;dmaLateKind[4]++;}}else if(!uploadTallChunk(p,growTarget,giantPalette,128)){dmaLate++;dmaLateKind[4]++;}giantSource+=2048;growTarget+=growLayout?1024:2048;largeChunk++;if(largeChunk==2){growBuffer=growUploadBuffer;largeReadyFrame=videoFrames+2;growthFence=2;growFrame=growWanted;largeShown=largeWanted;largePending=0;largeChunk=0;}}
else if(!textBusy&&!arenaRoadBytes102&&actorJobReady){job=5;if(!uploadActor64(actorSource,actorTarget,actorPalette,192+jobSlot*16)){dmaLate++;dmaLateKind[5]++;}actorShown[jobSlot]=jobFrame;actorPending&=~(1<<jobSlot);actorJobReady=0;actorJobs++;}



if(stage==2&&section==0&&!boss&&!textBusy&&job!=3&&job!=4)waterVblank087();
if(!textBusy&&!job&&!arenaRoadBytes102)overlayVblank107();
if(job>=2)gfxJobs062++;
if(vblank_flag&&scrollPending&&!columnPending){if(!chaseActive)bgSetScroll(1,cameraWanted&~7,-1);scrollPending=0;}if(chaseActive)roadTick092();/* Read the gun before four-target publication bookkeeping can cross the
next display-frame boundary and invalidate its latch. PPU transfers are done. */pollGun();publish098();workPhase085=savedPhase085;}
extern char packedForm0,packedForm1,packedForm2,packedForm3,packedMorph0,packedMorph1,packedMorph2,packedMorph3;
u8 bossStage096[6144];void unpackBoss096(u8 *source,u8 *dest);
void setBossFrame(u16 f){u8 *p;u16 visual=stage,n,off;
if(stage==6&&vesperForm)visual=7;if(state==TRANSFORM&&!morphDone)visual=8;
if(visual==8)f=morphPose;if(f>63)f=0;n=visual*64+f;if(n==frameShown||framePending)return;
if(frameShown==NO_FRAME)bossFence=2;frameWanted=n;
bossPalette=visual>=7?(u8 *)&formPal:(u8 *)&bossPals+stage*32;
if(stage==5&&state==BOSSDEATH)bossPalette=(u8 *)&ufoCrashPal100;
bossUploadReady096=0;bossUploadSmall=1;bossUploadBuffer=frameShown==NO_FRAME?0:1-bossBuffer;bossChunk=0;
if(visual==8)p=f<4?(u8 *)&packedMorph0:f<8?(u8 *)&packedMorph1:f<12?(u8 *)&packedMorph2:(u8 *)&packedMorph3;else p=bossData100(visual,f);
if(perfDraw105&&visual<8&&f<8)bossSource=bossCached105(visual,f);else{off=((u16 *)p)[f&3];unpackBoss096(p+off,bossStage096);bossSource=bossStage096;}framePending=1;}

u16 mgSoundTick088=0,mgSoundValid088=0,mgSoundMerged088=0;
u16 mgSoundGroup088=1,mgSoundCount088=0,mgSoundLastFrame088=0,mgSoundQueued088=0;
void soundReference088(u16 kind){if(!sfxOn)return;if(kind==5){mgBulletSound088();return;}if(kind>16)kind=3;if(kind==4&&(u8)(spc_fwrite-spc_fread)>6){soundDropped++;return;}lastSound=kind;soundCounts[kind]++;if((u8)(spc_fwrite-spc_fread)>24){soundDropped++;return;}spcEffect(2,kind,0xb8);soundQueued++;}
void song(u16 n){u16 i;if(track==n)return;audioLoad102=0x100+n;spcStop();spcLoad(n);for(i=1;i<=16;i++){audioLoad102=0x200+i;audioSample102=i==5&&stage>=3?laserSample:stage==5&&i==4?sfxMap[5*16+3]:sfxMap[n*16+i-1];spcLoadEffect(audioSample102);}audioLoad102=0x300;audioSample102=sfxMap[n*16+4];spcLoadEffect(audioSample102);for(i=0;i<5;i++){audioLoad102=0x400+i;audioSample102=mgCueMap088[n*5+i];spcLoadEffect(audioSample102);}if(musicOn)spcPlay(0);track=n;audioLoad102=0;}
void scene(u16 s){u16 z;popupHave107[0]=popupHave107[1]=65535;overlayReset106();worldVersion105++;memset(depthValid105,0,sizeof(depthValid105));memset(occlusionValid105,0,sizeof(occlusionValid105));bossCacheKind105=65535;scenePending104=1;sceneGeneration104++;targetJob103=0;arenaBoss102=0;sweepActive102=sweepCache102=sweepEarlyDone102=sweepList102=0;mgCancel088(0);mgCancel088(1);waterDraw087=0;waterPhase087=waterClock087=0;waterLast087=65535;rocketAge062[0]=rocketAge062[1]=99;for(z=0;z<5;z++){barX[z]=barY[z]=99;barW[z]=0;}memset(coverMap,0,sizeof(coverMap));coverStamp=999;largePending=0;largeChunk=0;giantSlot=99;REG_HDMAEN=0;chaseActive=0;actorPart=0;actorPending=0;actorJobReady=0;bossChunk=0;framePending=0;columnPending=0;scrollPending=0;frameShown=NO_FRAME;bossDrawReady063=0;bossVisiblePose063=NO_FRAME;setScreenOff();hideAll();
oamInitGfxSet(&sprites,&sprites_end-&sprites,&spal,128,0,0x4000,OBJ_SIZE16_L32);dmaCopyVram(fieldAtlas062(),0x5c00,2048);badgeLoad108();dmaCopyCGram(&redBurst062,144,32);dmaCopyCGram(&effects090,240,32);dmaCopyCGram(&uiPal,160,32);
if(s==0){bgInitTileSet(1,&scene0,&pal0,0,&scene0_end-&scene0,224,BG_16COLORS,0);bgInitMapSet(1,&map0,4096,SC_64x32,0x7800);}
if(s==1){bgInitTileSet(1,&scene1,&pal1,0,&scene1_end-&scene1,224,BG_16COLORS,0);bgInitMapSet(1,&map1,4096,SC_64x32,0x7800);}
if(s==2){bgInitTileSet(1,&scene2,&pal2,0,&scene2_end-&scene2,224,BG_16COLORS,0);bgInitMapSet(1,&map2,4096,SC_64x32,0x7800);}
if(s==3){bgInitTileSet(1,&scene3,&pal3,0,&scene3_end-&scene3,224,BG_16COLORS,0);bgInitMapSet(1,&map3,2048,SC_32x32,0x7800);}
if(s==4){bgInitTileSet(1,&scene4,&pal4,0,&scene4_end-&scene4,224,BG_16COLORS,0);bgInitMapSet(1,&map4,2048,SC_32x32,0x7800);}
if(s==5){bgInitTileSet(1,&scene5,&pal5,0,&scene5_end-&scene5,224,BG_16COLORS,0);bgInitMapSet(1,&map5,2048,SC_32x32,0x7800);}
if(s==6){bgInitTileSet(1,&scene6,&pal6,0,&scene6_end-&scene6,224,BG_16COLORS,0);bgInitMapSet(1,&map6,2048,SC_32x32,0x7800);}
if(s==7){bgInitTileSet(1,&scene7,&pal7,0,&scene7_end-&scene7,224,BG_16COLORS,0);bgInitMapSet(1,&map7,2048,SC_32x32,0x7800);}
if(s==8){bgInitTileSet(1,&scene8,&pal8,0,&scene8_end-&scene8,224,BG_16COLORS,0);bgInitMapSet(1,&map8,2048,SC_32x32,0x7800);}
if(s==9){bgInitTileSet(1,&scene9,&pal9,0,&scene9_end-&scene9,224,BG_16COLORS,0);bgInitMapSet(1,&map9,2048,SC_32x32,0x7800);}
if(s==10){bgInitTileSet(1,&scene10,&pal10,0,&scene10_end-&scene10,224,BG_16COLORS,0);bgInitMapSet(1,&map10,2048,SC_32x32,0x7800);}
if(s==11){bgInitTileSet(1,&scene11,&pal11,0,&scene11_end-&scene11,224,BG_16COLORS,0);bgInitMapSet(1,&map11,2048,SC_32x32,0x7800);}
if(s==12){bgInitTileSet(1,&scene12,&pal12,0,&scene12_end-&scene12,224,BG_16COLORS,0);bgInitMapSet(1,&map12,4096,SC_64x32,0x7800);}
if(s==13){bgInitTileSet(1,&scene13,&pal13,0,&scene13_end-&scene13,224,BG_16COLORS,0);bgInitMapSet(1,&map13,4096,SC_64x32,0x7800);}
if(s==14){bgInitTileSet(1,&scene14,&pal14,0,&scene14_end-&scene14,224,BG_16COLORS,0);bgInitMapSet(1,&map14,4096,SC_64x32,0x7800);}
if(s==15){bgInitTileSet(1,&scene15,&pal15,0,&scene15_end-&scene15,224,BG_16COLORS,0);bgInitMapSet(1,&map15,2048,SC_32x32,0x7800);}
if(s==16){bgInitTileSet(1,&scene16,&pal16,0,&scene16_end-&scene16,224,BG_16COLORS,0);bgInitMapSet(1,&map16,2048,SC_32x32,0x7800);}
if(s==17){bgInitTileSet(1,&scene17,&pal17,0,&scene17_end-&scene17,224,BG_16COLORS,0);bgInitMapSet(1,&map17,2048,SC_32x32,0x7800);}
if(s==18){bgInitTileSet(1,&scene18,&pal18,0,&scene18_end-&scene18,224,BG_16COLORS,0);bgInitMapSet(1,&map18,2048,SC_32x32,0x7800);}

if(s==19){bgInitTileSet(1,&scene19,&pal19,0,&scene19_end-&scene19,224,BG_16COLORS,0);bgInitMapSet(1,&map19,2048,SC_32x32,0x7800);}
if(s==20){bgInitTileSet(1,&scene20,&pal20,0,&scene20_end-&scene20,224,BG_16COLORS,0);bgInitMapSet(1,&map20,4096,SC_64x32,0x7800);}
if(s==21){bgInitTileSet(1,&scene21,&pal21,0,&scene21_end-&scene21,224,BG_16COLORS,0);bgInitMapSet(1,&map21,4096,SC_64x32,0x7800);}
if(s==22){bgInitTileSet(1,&scene22,&pal22,0,&scene22_end-&scene22,224,BG_16COLORS,0);bgInitMapSet(1,&map22,4096,SC_64x32,0x7800);}
if(s==23){bgInitTileSet(1,&scene23,&pal23,0,&scene23_end-&scene23,224,BG_16COLORS,0);bgInitMapSet(1,&map23,4096,SC_64x32,0x7800);}
if(s==24){bgInitTileSet(1,&scene24,&pal24,0,&scene24_end-&scene24,224,BG_16COLORS,0);bgInitMapSet(1,&map24,4096,SC_64x32,0x7800);}
if(s==25){bgInitTileSet(1,&scene25,&pal25,0,&scene25_end-&scene25,224,BG_16COLORS,0);bgInitMapSet(1,&map25,4096,SC_64x32,0x7800);}
if(s==26){bgInitTileSet(1,&scene26,&pal26,0,&scene26_end-&scene26,224,BG_16COLORS,0);bgInitMapSet(1,&map26,4096,SC_64x32,0x7800);}
if(s==27){bgInitTileSet(1,&scene27,&pal27,0,&scene27_end-&scene27,224,BG_16COLORS,0);bgInitMapSet(1,&map27,4096,SC_64x32,0x7800);}
if(s==28){bgInitTileSet(1,&scene28,&pal28,0,&scene28_end-&scene28,224,BG_16COLORS,0);bgInitMapSet(1,&map28,2048,SC_32x32,0x7800);}
if(s==29){bgInitTileSet(1,&scene29,&pal29,0,&scene29_end-&scene29,224,BG_16COLORS,0);bgInitMapSet(1,&map29,2048,SC_32x32,0x7800);}
if(s==30){bgInitTileSet(1,&scene30,&pal30,0,&scene30_end-&scene30,224,BG_16COLORS,0);bgInitMapSet(1,&map30,2048,SC_32x32,0x7800);}
if(s==31){bgInitTileSet(1,&scene31,&pal31,0,&scene31_end-&scene31,224,BG_16COLORS,0);bgInitMapSet(1,&map31,2048,SC_32x32,0x7800);}
if(s==32){bgInitTileSet(1,&scene32,&pal32,0,&scene32_end-&scene32,224,BG_16COLORS,0);bgInitMapSet(1,&map32,2048,SC_32x32,0x7800);}
if(s==33){bgInitTileSet(1,&scene33,&pal33,0,&scene33_end-&scene33,224,BG_16COLORS,0);bgInitMapSet(1,&map33,2048,SC_32x32,0x7800);}
if(s==34){bgInitTileSet(1,&scene34,&pal34,0,&scene34_end-&scene34,224,BG_16COLORS,0);bgInitMapSet(1,&map34,2048,SC_32x32,0x7800);}
if(s==35){bgInitTileSet(1,&scene35,&pal35,0,&scene35_end-&scene35,224,BG_16COLORS,0);bgInitMapSet(1,&map35,2048,SC_32x32,0x7800);}
if(s==38){bgInitTileSet(1,&scene38,&pal38,0,&scene38_end-&scene38,224,BG_16COLORS,0);bgInitMapSet(1,&map38,2048,SC_32x32,0x7800);}
if(s==36){bgInitTileSet(1,&scene36,&pal36,0,&scene36_end-&scene36,224,BG_16COLORS,0);bgInitMapSet(1,&map36,2048,SC_32x32,0x7800);}

if(s==42){bgInitTileSet(1,&scene42,&pal42,0,&scene42_end-&scene42,224,BG_16COLORS,0);bgInitMapSet(1,&map42,2048,SC_32x32,0x7800);}
if(s==43){bgInitTileSet(1,&scene43,&pal43,0,&scene43_end-&scene43,224,BG_16COLORS,0);bgInitMapSet(1,&map43,2048,SC_32x32,0x7800);}
if(s==40){bgInitTileSet(1,&scene40,&pal40,0,&scene40_end-&scene40,224,BG_16COLORS,0);bgInitMapSet(1,&map40,2048,SC_32x32,0x7800);}
if(s==41){bgInitTileSet(1,&scene41,&pal41,0,&scene41_end-&scene41,224,BG_16COLORS,0);bgInitMapSet(1,&map41,2048,SC_32x32,0x7800);}
if(s==44){bgInitTileSet(1,&scene44,&pal44,0,&scene44_end-&scene44,224,BG_16COLORS,0);bgInitMapSet(1,&map44,2048,SC_32x32,0x7800);}
bgSetGfxPtr(0,0x6000);bgSetMapPtr(0,0x7000,SC_32x32);bgSetScroll(0,0,-1);bgSetScroll(1,(s<3||(s>=12&&s<=14)||(s>=20&&s<28))?camera:0,-1);setMode(BG_MODE1,0);bgSetDisable(2);dmaCopyVram(&gamefont,0x6000,3072);dmaCopyVram(&feedback,0x6600,1024);dmaCopyVram(&hudWeapons,0x6800,512);dmaCopyVram(&healthbars,0x6900,512);dmaCopyVram(coverData(stage<7?stage:0),0x6a00,2304);dmaCopyVram(&rewardTiles,0x6e80,672);dmaCopyVram(&dialogFill,0x6fd0,32);dmaCopyVram(&hudTail096,0x6fe0,32);dmaCopyCGram((u8 *)&uiPal,112,32);dmaCopyCGram((u8 *)&uiPal,160,32);clearText();if(s<3||(s>=12&&s<=14)||(s>=20&&s<28))fieldLayers103();setScreenOn();textdirty=1;}
void enter(u16 s){if(s==FILEMENU){if(runActive)creditStore106();runOrigin104=0;replayRun=0;runActive=0;replayGate097.valid=0;}state=s;menuline=0;sceneclock=0;paused=0;if(s==TITLE)scene(38);else if(s==SPLASH)scene(10);else if(s==STORY)scene(heroScene());else if(s==INTRO)scene(3);else if(s==ENDING)scene(endingScene104());else if(s==RESULTS){if(stage==6){endingKind=endingChoice104();scene(endingScene104());}else scene(17);}else if(s==CREDITS)scene(36);else if(s==LOST)scene(18);else if(s==DELETEFILE)scene(19);else if(s==SETUP)scene(15);else if(s==CHAPTERS)scene(16);else if(s==FILEMENU)scene(11);else scene(9);}
extern volatile u16 mathBusy082;u16 gunSerial082(void);
void pollGun(void){u16 h=0,v=0,serial=0,status=0,j,edge=0,bits=0;if((REG(0x421a)&15)!=14)return;
  while(REG(0x4212)&1){}
  status=REG(0x213f);h=REG(0x213c);h|=(REG(0x213c)&1)<<8;v=REG(0x213d);v|=(REG(0x213d)&1)<<8;
  serial=gunSerial082();
  if((serial>>8)!=0x55){oldraw=0;pending[0]=pending[1]=0;return;}
  raw=serial&255;samplegun=(raw&8)?0:1;latched=(status&64)?1:0;
  bits=0;if(!latched)bits=1;if(h<40)bits=1;if(h>295)bits=1;if(v<1)bits=1;if(v>224)bits=1;if(bits){if(offSamples[samplegun]<5)offSamples[samplegun]++;}else offSamples[samplegun]=0;off[samplegun]=offSamples[samplegun]>=4;
  if(!bits){ax[samplegun]=h-40;ay[samplegun]=v-1;}
  edge=raw&~oldraw;oldraw=raw;if(edge&0x80)dialogPress097[0]++;if(edge&0x40)dialogPress097[1]++;
  if(edge&0x80){pending[0]=2;pendingOff[0]=offSamples[0]>=2;pendingSawOff[0]=pendingOff[0];}if(edge&0x40){pending[1]=2;pendingOff[1]=offSamples[1]>=2;pendingSawOff[1]=pendingOff[1];}
  /* Both IR reload buttons use the first sampled offscreen trigger; do not
     make P2 wait for four alternating offscreen samples. */
  for(j=0;j<2;j++)if(!(raw&(0x80>>j)))reloadLatch103[j]=0;
  if(bits&&offSamples[samplegun]>=2){if(raw&(0x80>>samplegun)){if(!reloadLatch103[samplegun]){queuedShot[samplegun]=2;pending[samplegun]=0;off[samplegun]=1;reloadLatch103[samplegun]=1;}}}
  if(edge&0x20)queuedStart|=1;if(edge&0x10)queuedStart|=2;
  if(pending[samplegun]&&bits&&offSamples[samplegun]>=2)pendingSawOff[samplegun]=1;
  if(pending[samplegun]&&!pendingOff[samplegun]&&!bits&&pendingSawOff[samplegun]&&!(raw&(0x80>>samplegun))){pending[samplegun]=0;}
  if(pending[samplegun]&&(!bits||offSamples[samplegun]>=4)){if(offSamples[samplegun]>=4)pendingOff[samplegun]=1;pending[samplegun]--;if(!pending[samplegun]){queuedShot[samplegun]=pendingOff[samplegun]?2:1;off[samplegun]=pendingOff[samplegun];}}
  
}

void inputs(void){
 u16 i,j,serial=0,status,h,v,bits,edge;
 mgPull088[0]=mgPull088[1]=mgHeld088[0]=mgHeld088[1]=0;
 while(REG(0x4212)&1){}
 for(i=0;i<2;i++){pad[i]=padsCurrent(i);pressed[i]=pad[i]&~prevpad[i];prevpad[i]=pad[i];fire[i]=0;}
 gun=((REG(0x421a)&15)==14);
 gunstart=0;
 if(gun){fire[0]=queuedShot[0];fire[1]=queuedShot[1];for(i=0;i<2;i++){mgPull088[i]=fire[i]==1;mgHeld088[i]=(raw&(0x80>>i))?1:0;}queuedShot[0]=queuedShot[1]=0;gunstart=queuedStart;queuedStart=0;if(gunstart&2)join097();if(players==1&&state==PLAY&&fire[1]==1){join097();fire[1]=0;}
 }else{
  for(i=0;i<players;i++){
   if(pad[i]&KEY_LEFT)ax[i]-=3;if(pad[i]&KEY_RIGHT)ax[i]+=3;if(pad[i]&KEY_UP)ay[i]-=3;if(pad[i]&KEY_DOWN)ay[i]+=3;
   if(ax[i]<0)ax[i]=0;if(ax[i]>255)ax[i]=255;if(ay[i]<0)ay[i]=0;if(ay[i]>223)ay[i]=223;
   off[i]=0;fire[i]=(pressed[i]&KEY_A)?1:0;mgPull088[i]=fire[i]==1;mgHeld088[i]=(pad[i]&KEY_A)?1:0;
   if((weapon[i]==2||weapon[i]==4)&&(pad[i]&KEY_A))fire[i]=1;
   if(pressed[i]&KEY_B)fire[i]=2;
  }
 }
 if(state==PLAY&&gun)for(i=0;i<players;i++)if((weapon[i]==2||weapon[i]==4)&&!pending[i]&&!off[i]&&(raw&(0x80>>i)))fire[i]=1;
 if(gun&&(state==PLAY||state==REVEAL))for(i=0;i<players;i++){
  if(pad[i]&KEY_A){if(!reloadHeld[i]){if(reloadPadAge104[i]){fire[i]=2;pending[i]=0;reloadHeld[i]=1;}else {reloadPadAge104[i]=1;fire[i]=0;}}else fire[i]=0;}
  else {reloadPadAge104[i]=0;if(reloadHeld[i]){reloadHeld[i]=0;pending[i]=0;fire[i]=0;}}
 }
 if(gun&&state==PLAY)for(i=0;i<players;i++)if(continueWait[i]&&(pressed[i]&KEY_A)){fire[i]=2;pending[i]=0;}
 if(gun&&state==GAMEOVER)for(i=0;i<players;i++)if(pad[i]&KEY_A)fire[i]=2;
 for(i=0;i<2;i++)if(reloadUntil[i]&&(s16)(reloadUntil[i]-videoFrames)>0){if(fire[i]==1)fire[i]=0;pending[i]=0;}
 if(tick<60){pending[0]=pending[1]=0;fire[0]=fire[1]=0;gunstart=0;pressed[0]=pressed[1]=0;}
 REG(0x4201)=0xff;
}

void prepareActor(void){u16 i,j,k,near;u8 *src;if(actorJobReady)return;for(j=0;j<3;j++){i=actorCursor062+j;if(i>=3)i-=3;if(actorPending&(1<<i)){actorCursor062=i+1;if(actorCursor062==3)actorCursor062=0;jobSlot=i;jobFrame=actorWanted[i];k=jobFrame>>5;near=(jobFrame&16)!=0;src=actorBank100(k,near);actorPalette=(u8 *)&actorPals+k*32;if(stage==5&&k==1)src=near?(u8 *)&highwayMothB:(u8 *)&highwayMoth;if(stage==5&&k==14){src=near?(u8 *)&highwaySaucerB:(u8 *)&highwaySaucer;actorPalette=(u8 *)&highwaySaucerPal;}if(entryActive098[i]&&entryStyle098[i]==2)src=entryData098(foes[i].kind,0);if(near&&!(entryActive098[i]&&entryStyle098[i]==2))actorSource=src+(jobFrame&15)*2048;else{unpackEntry098(src+((u16 *)src)[jobFrame&15]);actorSource=entryStage098;}actorTarget=0x5000+i*1024;actorJobReady=1;return;}}}
void cursors(void){u16 i;if(state==TITLE)return;for(i=0;i<2;i++){if(i<players&&!off[i]&&(state!=INITIALS108||i==initialsPlayer108)){if(sweepList102){mappedEx((24+i)*4,OBJ_SMALL,OBJ_SHOW);setObject((24+i)*4,ax[i]-8,ay[i]-8,3,0,0,i?462:460,3);}else sprite(24+i,ax[i]-16,ay[i]-16,i?12:6,0);}else mappedVisible((24+i)*4,OBJ_HIDE);}}
u16 buttonX(u16 n,u16 count){return count>3?8+((n&1))*124:8;}
u16 buttonY(u16 n,u16 count){return 152+(count>3?(n>>1):n)*24;}
u16 buttonW(u16 count){return count>3?116:240;}
void label(u16 n,u16 count,char *t){consoleDrawText((buttonX(n,count)+8)/8,(buttonY(n,count)+8)/8,"%s",t);}
u16 ui(u16 count,u16 row,u16 step){u16 i,a=0,x,y;sceneclock++;if(sceneclock<20)return 0;
if(pressed[0]&KEY_UP){menuline=(menuline+count-1)%count;textdirty=1;}if(pressed[0]&KEY_DOWN){menuline=(menuline+1)%count;textdirty=1;}
if(pressed[0]&KEY_LEFT)a=2;if(pressed[0]&KEY_RIGHT)a=3;if(!gun&&(pressed[0]&KEY_A))a=1;
for(i=0;i<players;i++)if(fire[i]&&!off[i]){u16 n;for(n=0;n<count;n++){x=buttonX(n,count);y=buttonY(n,count);if(ax[i]>=x&&ax[i]<x+buttonW(count)&&ay[i]>=y&&ay[i]<y+20){menuline=n;a=1;}}}
if((pressed[0]&KEY_START)||gunstart)a=1;if(a)textdirty=1;
mappedVisible(50*4,OBJ_HIDE);consoleDrawText(buttonX(menuline,count)/8,(buttonY(menuline,count)+8)/8,">");return a;}
void selectFile(u16 n){slot=n;difficulty=save.diff[slot];cheat=save.cheat[slot];if(save.created[slot])enter(FILEMENU);else{difficulty=1;cheat=0;enter(SETUP);}}
void menus(void){u16 a,i;char t[40];if((pressed[0]&KEY_SELECT)&&state!=SPLASH&&state!=TITLE){enter(state==SETUP?SPLASH:FILEMENU);return;}
if(state==TITLE){sceneclock++;if(textdirty){clearText();centered(26,"PRESS START");textdirty=0;}if(sceneclock%48==0)centered(26,(sceneclock/48)%2?"           ":"PRESS START");if((pressed[0]&KEY_START)||(pressed[1]&KEY_START)||gunstart){enter(SPLASH);}return;}
if(state==SPLASH){if(textdirty){clearText();consoleDrawText(5,2,"CRYPTID: NIGHTFALL");consoleDrawText(8,4,"THE CBI Z-FILES");for(i=0;i<3;i++){sprintf(t,"FILE %d  %s",i+1,save.created[i]?"CONTINUE":"NEW CASE");label(i,3,t);}consoleDrawText(24,27,"v1.0.3");textdirty=0;}a=ui(3,0,0);if(a==1)selectFile(menuline);return;}
if(state==SETUP){if(textdirty){clearText();consoleDrawText(5,2,"NEW CASE FILE %d",slot+1);sprintf(t,"%s",diffs[difficulty]);label(0,4,t);sprintf(t,"TRAINER: %s",cheat?"ON":"OFF");label(1,4,t);label(2,4,"CREATE FILE");label(3,4,"BACK");textdirty=0;}a=ui(4,0,0);if(a){if(menuline==0)difficulty=(difficulty+(a==2?2:1))%3;if(menuline==1)cheat^=1;if(menuline==2&&a==1){save.created[slot]=1;save.diff[slot]=difficulty;save.cheat[slot]=cheat;writeSave();enter(FILEMENU);}else if(menuline==3&&a==1)enter(SPLASH);}return;}
if(state==FILEMENU){if(textdirty){clearText();sprintf(t,"CASE FILE %d",slot+1);centered(2,t);sprintf(t,"%s  TRAINER: %s",diffs[difficulty],cheat?"ON":"OFF");centered(4,t);sprintf(t,"CHAPTER %d",save.next[slot]+1);centered(6,t);if(save.bossGate[slot])strcpy(t,"CONTINUE BOSS");else if(save.checkpoint[slot])sprintf(t,"CONTINUE CH%d",save.next[slot]+1);else strcpy(t,"START CHAPTER");label(0,6,t);sprintf(t,"AGENTS: %d",players);label(1,6,t);label(2,6,"CHAPTERS");label(3,6,"AUDIO");label(4,6,"MAIN MENU");label(5,6,"DELETE FILE");textdirty=0;}a=ui(6,0,0);if(a){if(menuline==1)players=3-players;else if(a!=1)return;else if(menuline==0){replayRun=0;runOrigin104=0;stage=save.next[slot];creditMode106=save.checkpoint[slot]?0:1;score=0;startChapter(save.checkpoint[slot]?(save.checkpoint[slot]-1)%2:0);}else if(menuline==2)enter(CHAPTERS);else if(menuline==3)enter(OPTIONS);else if(menuline==4)enter(SPLASH);else enter(DELETEFILE);}return;}
if(state==DELETEFILE){if(textdirty){clearText();sprintf(t,"DELETE CASE FILE %d?",slot+1);centered(3,t);centered(5,"PROGRESS WILL BE ERASED");label(0,2,"CANCEL");label(1,2,"DELETE THIS FILE");textdirty=0;}a=ui(2,0,0);if(a==1){if(menuline==1){statsStage108=99;statsClear108(slot);save.created[slot]=0;save.diff[slot]=0;save.cheat[slot]=0;save.next[slot]=0;save.clear[slot]=0;save.badges[slot]=0;save.best[slot]=0;save.checkpoint[slot]=0;save.bossGate[slot]=0;save.weaponStep[slot]=0;save.creditValid106[slot]=save.gateForm106[slot]=0;save.badgesHi[slot]=0;save.runTotal[slot*2]=save.runTotal[slot*2+1]=0;save.chapterStart[slot*2]=save.chapterStart[slot*2+1]=0;writeSave();enter(SPLASH);}else enter(FILEMENU);}return;}
if(state==CHAPTERS){u16 list[7],n=0,r,ch,x,y;for(i=0;i<7;i++)if(save.clear[slot]&(1<<i))list[n++]=i;
if(menuline>=n)menuline=0;sceneclock++;if(pressed[0]&KEY_UP){if(n)menuline=(menuline+n-1)%n;textdirty=1;}if(pressed[0]&KEY_DOWN){if(n)menuline=(menuline+1)%n;textdirty=1;}
if(textdirty){clearText();consoleDrawText(2,2,"CLOSED CASES");if(!n){consoleDrawText(1,10,"No Closed");consoleDrawText(1,12,"Cases");}chapterPage=menuline>3?menuline-3:0;for(r=0;r<4&&chapterPage+r<n;r++){ch=list[chapterPage+r];y=7+r*4;consoleDrawText(1,y,"%s%d %s",chapterPage+r==menuline?">":" ",ch+1,shortnames[ch]);for(i=0;i<3;i++){u16 got=ch<5?(save.badges[slot]&(1<<(ch*3+i))):(save.badgesHi[slot]&(1<<((ch-5)*3+i)));putMap(12+i,y,0x3c00+153+(got?1:0));}}consoleDrawText(4,25,"Select");consoleDrawText(2,26,"To Go Back");textdirty=0;}
a=0;if(sceneclock>20){if(gunstart||(pressed[0]&KEY_START)||(!gun&&(pressed[0]&KEY_A)))a=1;for(i=0;i<players;i++)if(fire[i]==1&&!off[i]&&ax[i]<128)for(r=0;r<4&&chapterPage+r<n;r++)if(ay[i]>=48+r*32&&ay[i]<80+r*32){menuline=chapterPage+r;a=1;}}
if(a&&n){stage=list[menuline];creditMode106=1;score=0;replayRun=1;runOrigin104=1;replayCheckpoint=stage*2+1;startChapter(0);}return;}
if(state==CREDITS){if(textdirty){clearText();centered(2,"CRYPTID: NIGHTFALL");centered(5,"CONCEPT / DIRECTION");centered(7,"RON LONG");centered(10,"DEVELOPED WITH CHATGPT");centered(12,"BUILT WITH PVSNESLIB");centered(14,"THANK YOU FOR PLAYING");label(0,1,"FILE MENU");textdirty=0;}a=ui(1,0,0);if(a==1)enter(FILEMENU);return;}
if(state==OPTIONS){if(textdirty){clearText();consoleDrawText(7,2,"AUDIO OPTIONS");sprintf(t,"MUSIC: %s",musicOn?"ON":"OFF");label(0,3,t);sprintf(t,"EFFECTS: %s",sfxOn?"ON":"OFF");label(1,3,t);label(2,3,"BACK");textdirty=0;}a=ui(3,0,0);if(a){if(menuline==0){musicOn^=1;if(musicOn)spcPlay(0);else spcStop();}else if(menuline==1)sfxOn^=1;else if(a==1)enter(FILEMENU);}return;}}
void setupSupplies088(void);u16 supplyChoice088(u16 t);
void continueSection(void){u16 i;resetBadge104();targetRounds104=0;worldCount101=0;resetPose098();ufoEntryValid098=0;iconPending098=0;roadStopped=0;bossFlash=0;targetState097=0;flashValid097=0;memset(supplyAge097,0,sizeof(supplyAge097));memset(supplyStarted097,0,sizeof(supplyStarted097));memset(lootStarted097,0,sizeof(lootStarted097));entrancePending096=0;entranceShown096=NO_FRAME;bossDropActive=0;bossDropLast=99;vesperChanged=0;vesperForm=0;coverLast=999;cameraNext=0;nextSpawn=60;camera=0;clockn=0;wave=0;boss=0;paused=0;memset(deathAge,0,sizeof(deathAge));memset(lungeAge,0,sizeof(lungeAge));memset(foes,0,sizeof(foes));memset(bolts,0,sizeof(bolts));memset(crate,0,sizeof(crate));memset(badgeOpen,0,sizeof(badgeOpen));memset(badgeReady,0,sizeof(badgeReady));memset(badgeAge096,0,sizeof(badgeAge096));memset(badgeStarted096,0,sizeof(badgeStarted096));memset(supplyReady,0,sizeof(supplyReady));setupSupplies088();for(i=0;i<12;i++)rewardOldY[i]=99;for(i=0;i<4;i++){actorShown[i]=actorVisible098[i]=NO_FRAME;actorDraw098[i]=0;entryActive098[i]=walkLoops098[i]=travelRemainder098[i]=0;waterEntry[i]=0;poolAge101[i]=999;}giantSlot=99;largePending=0;growFrame=99;freshPistols();initEncounter();lootKills096=lootNext096=0;memset(lootActive096,0,sizeof(lootActive096));for(i=1;i<8;i+=2)crate[i]=2;if(section)crate[6]=2;if(difficulty)crate[4]=2;tagShown[0]=tagShown[1]=hitShown[0]=hitShown[1]=99;scene(levelScene());if(stage==5){roadSetup();roadRewardsLoad();}song(stage);state=PLAY;}
void saveRunScore(void){u16 p;if(replayRun)return;for(p=0;p<2;p++){save.runTotal[slot*2+p]=scoreP[p];save.chapterStart[slot*2+p]=chapterBase[p];}}
void startChapter(u16 n){u16 p;if(initialsGate108(n))return;accuracyBegin108(n);if(n&&gateExists097()){restoreGate097=1;resumeSection=section=1;resumeBattle=1;for(p=0;p<2;p++){scoreP[p]=replayRun?replayGate097.score[p]:save.runTotal[slot*2+p];chapterBase[p]=replayRun?replayGate097.base[p]:save.chapterStart[slot*2+p];}players=replayRun?replayGate097.players:save.gatePlayers[slot];beginStage();return;}if(!n){gateClear097();if(replayRun)replayWeapon098=save.weaponStep[slot];}resumeSection=n;section=n;resumeBattle=1;for(p=0;p<2;p++){if(!advanceRun){runActive=0;scoreP[p]=replayRun?0:save.runTotal[slot*2+p];chapterBase[p]=replayRun?0:save.chapterStart[slot*2+p];if(!n){if(save.checkpoint[slot])scoreP[p]=chapterBase[p];else chapterBase[p]=scoreP[p];}}else chapterBase[p]=scoreP[p];}startDialogue(n?1:0);if(stage==0&&!n)enter(INTRO);}
void beginStage(void){u16 i;maxHP=difficulty==0?24:difficulty==1?20:16;section=resumeSection;if(!runActive){credits=creditValue106(creditAllowance());for(i=0;i<2;i++){hp[i]=i<players?maxHP:0;retired[i]=i>=players;respawnTimer[i]=0;continueWait[i]=0;continueDrawn[i]=0;continueReady[i]=0;inv[i]=0;shots[i]=0;hits[i]=0;}runActive=1;}advanceRun=0;if(replayRun)replayCheckpoint=stage*2+section+1;else{save.next[slot]=stage;save.checkpoint[slot]=stage*2+section+1;saveRunScore();writeSave();}resumeBattle=0;continueSection();for(i=0;i<2;i++)pending[i]=queuedShot[i]=fire[i]=0;dialogueReset097();if(restoreGate097){restoreGate097=0;gateLoad097();}creditStore106();creditMode106=0;}
static const char *dialogues[63]={
"MERCER: Three missing\nhikers. Last call came from\nthis cabin.",
"VALE: Great. A cabin in the\nwoods. Those always work\nout.",
"MERCER: Check the trail. And\nplease stop reviewing the\nscenery.",
"VALE: Tracks up the tree.\nWhatever it is, it climbs.",
"MERCER: So do I. With a\nladder and several\ncomplaints.",
"VALE: Logging camp ahead.\nTry to keep the complaints\nquiet.",
"MERCER: Found their radio.\nAnd about forty pounds of\nhair.",
"VALE: Bag the radio. We are\nnot opening a salon.",
"MERCER: Bridge patrol needs\nus. Apparently the night has\nsequels.",
"VALE: Abandoned cars. No\npatrol. Something on the\ncables.",
"MERCER: Please tell me those\nare regular bats.",
"VALE: Define regular. Then\nkeep moving.",
"MERCER: Windshield broke\ninward. That rules out a\nparking ticket.",
"VALE: Light ahead.\nMaintenance checkpoint,\nbeyond the bus.",
"MERCER: Next case, I am\nrequesting a haunted ground\nfloor.",
"VALE: Patrolman is alive.\nSays the thing followed a\nsignal.",
"MERCER: Same transmitter as\nthe forest. Terrible\nreception, though.",
"VALE: It leads to\nBlackwater. Bring your least\nfavorite shoes.",
"MERCER: No birds. No\ninsects. The swamp is\nholding its breath.",
"VALE: Or it smelled your\nboots. Pump station still\nhas power.",
"MERCER: Follow the bank. The\nwater does not get a vote.",
"VALE: Empty cages. Opened\nfrom outside. Someone\nreleased them.",
"MERCER: That chain is\nmoving. Please be an\nenthusiastic bicycle.",
"VALE: Pump house. Stay\nsharp. And stop encouraging\nit.",
"MERCER: A collar. Somebody\nkept that thing as a pet.",
"VALE: Remind me to decline\ntheir dinner invitation.",
"MERCER: Three sites. Same\nequipment. Let us find the\nowner.",
"MERCER: Every signal points\nhere. Desert research\noutpost.",
"VALE: No visitors. No names.\nVery welcoming brochure.",
"MERCER: Find the records.\nAvoid becoming one of the\nspecimens.",
"VALE: Shipping manifests.\nThese creatures were\ntransported.",
"MERCER: And billed to CBI.\nOur expense reports just got\nexciting.",
"VALE: Containment hangar\nahead. That alarm is not for\nus. Yet.",
"MERCER: Same collar\nhardware. Somebody funded\nall three sites.",
"VALE: The authorization came\nfrom inside our own office.",
"MERCER: Back to\nheadquarters. I would like\nto return this case.",
"VALE: Our access cards\nstopped working. Someone\nexpected us.",
"MERCER: I miss when office\npolitics only involved the\ncoffee.",
"VALE: Archives first. We\nneed the original Nightfall\norders.",
"MERCER: Here. Vesper signed\nthe transfers. The files are\nsealed.",
"VALE: Not for long. The\ncontrol room has the release\ncodes.",
"MERCER: Great. More\npasswords. Fewer people\ntrying to eat us?",
"VALE: Vesper is running\nsomething outside the chain\nof command.",
"MERCER: A signal just left\nthe forest. Fast. No flight\nnumber.",
"VALE: Get the car. We follow\nit before these records\ndisappear.",
"MERCER: That is a flying\nsaucer. I was hoping for a\nhelicopter.",
"VALE: Keep driving. I will\nask it for identification.",
"MERCER: Roadblocks ahead.\nWatch the lanes and the tree\nline.",
"VALE: We are gaining. It is\ndrawing power from those\nside ports.",
"MERCER: I can hear the\nengine complaining. Ours,\nunfortunately.",
"VALE: Clear the road. Then\ntake its shields and engines\napart.",
"MERCER: Down. And it parked\ndirectly on a secret\nentrance.",
"VALE: Concealed laboratory.\nVesper has been busy.",
"MERCER: Of course it is\nunderground. We never get a\npenthouse.",
"VALE: These tanks explain\nthe collars. Nightfall made\nthe cryptids.",
"MERCER: And those guards\nexplain why the files said\nnon-human.",
"VALE: Find Vesper. Stop the\nexperiments. Bring back the\nevidence.",
"MERCER: Reactor chamber\nahead. That is his private\nlaboratory.",
"VALE: Vesper says we cannot\ncomprehend his research.",
"MERCER: I comprehend the\nemergency shutdown button\njust fine.",
"VALE: Reactor stopped.\nSamples secured. Vesper is\nfinished.",
"MERCER: Sunrise. Finally\nsomething normal in the sky.",
"VALE: File the report. Then\nbreakfast. Somewhere without\na basement."
};
void startDialogue(u16 k){dialogueReset097();dialogKind=k;dialogPage=0;dialogShown=0;dialogPrinted=0;dialogLength=0;enter(STORY);dialogLast=videoFrames;dialogReady=videoFrames;}
static const char *opening[3]={"People are disappearing.\nStrange lights haunt roads.\nSomething stirs in the woods.","With ordinary leads gone,\nthe CBI Z-Files chose Agents\nMercer and Vale for the case.","Their first lead: Blackwood\nForest. Find the missing.\nUncover the truth."};
void story(void){u16 i,n,edge=dialogueEdge097();char c[2];const char *t=state==INTRO?opening[dialogPage]:dialogues[stage*9+dialogKind*3+dialogPage];n=strlen(t);dialogLength=n;
if(textdirty){clearText();dialoguePanel();if(state==INTRO)centered(1,"THE CBI Z-FILES");else consoleDrawText(2,1,"CH%d-%d %s",stage+1,section+1,names[stage]);textdirty=0;}
if(dialogShown<n&&(u16)(videoFrames-dialogLast)>=2){dialogLast=videoFrames;dialogShown++;if(dialogShown==n)dialogReady=videoFrames+60;}
if(edge){if(dialogShown<n){dialogShown=n;dialogReady=videoFrames+60;dialogReveals++;}else if((s16)(videoFrames-dialogReady)>=0){if(state==INTRO)introAdvances++;else dialogAdvances++;dialogPage++;dialogShown=0;dialogPrinted=0;clearText();textdirty=1;dialogLast=videoFrames;if(dialogPage==3){if(state==INTRO){startDialogue(0);return;}if(dialogKind<2){if(resumeBattle)beginStage();else{section=1;continueSection();}}else {if(stage==6&&!replayRun)startEnding();else enter(RESULTS);}return;}}}
{u16 x=2,y=20;c[1]=0;for(i=0;i<dialogShown;i++){if(t[i]=='\n'){x=2;y+=2;}else {if(i>=dialogPrinted){c[0]=t[i];putMap(x,y,0x3c00+((t[i]>=32&&t[i]<=126)?t[i]-32:31));}x++;}}dialogPrinted=dialogShown;}
}
void doReload(u16 p){if(weapon[p]||reloadUntil[p])return;flashshot[p]=0;pending[p]=0;reloadUntil[p]=videoFrames+18;if(!reloadUntil[p])reloadUntil[p]=1;cool[p]=0;mgCancel088(p);queuedShot[p]=0;sound(2);textdirty=1;}
void tag(u16 x,u16 y,u16 kind,u16 visible);
void tagReference085(u16 x,u16 y,u16 kind,u16 visible){u16 i,j,w=kind?8:6,h=kind?1:3;for(j=0;j<h;j++)for(i=0;i<w;i++)putMap(x+i,y+j,visible?0x3c00+96+(kind?24:0)+j*8+i:(coverMap[(y+j)*32+x+i]?coverMap[(y+j)*32+x+i]:0x3c00));}
void drawFeedback(void){u16 p,k,redraw,epoch=worldVersion105+hudBarGeneration105+hudTextEpoch105;for(p=0;p<players;p++){k=hp[p]&&!weapon[p]&&!ammo[p];redraw=tagShown[p]!=k;if(k){if(!perfDraw105)redraw=1;else if(feedbackReloadEpoch105[p]!=epoch)redraw=1;}if(redraw){feedbackReloadEpoch105[p]=epoch;tag(players==1?12:p?20:4,chaseActive?10:13,1,k);tagShown[p]=k;}k=!continueWait[p]&&damageUntil[p]&&(s16)(damageUntil[p]-videoFrames)>0;redraw=hitShown[p]!=k;if(k){if(!perfDraw105)redraw=1;else if(feedbackDamageEpoch105[p]!=epoch)redraw=1;}if(redraw){feedbackDamageEpoch105[p]=epoch;tag(players==1?13:p?21:5,chaseActive?7:9,0,k);hitShown[p]=k;}}}
void hurt(u16 p){damagePlayer(p,0);}
void launch(s16 x,s16 y,u16 fromBoss){u16 i,j=0,rings=0,p;for(i=0;i<6;i++)if(!bolts[i].active)break;if(i==6)return;p=chooseAttack103();if(p>=players)return;commitAttack103(p);if(fromBoss==2)rings=1;if(fromBoss==1&&stage==5)rings=1;for(i=0;i<6;i++)if(!bolts[i].active){fanBolt100[i]=0;boltOwner062[i]=launchOwner062;bolts[i].x=x;bolts[i].y=y;bolts[i].age=0;bolts[i].active=1;bolts[i].target=p;bolts[i].boss=fromBoss==1;bolts[i].sx=x;bolts[i].sy=y;bolts[i].tx=players==1?112:(p?176:48);bolts[i].ty=148;boltRing[i]=rings;boltHP[i]=rings?1:fromBoss?2:1;boltDelay[i]=rings?j*16:0;projectiles_spawned++;j++;if(!rings||j==3)break;}}
void finishChapter(void){if(replayRun){gateClear097();boss=0;completeBegin106(2);song(8);return;}gateClear097();if(!replayRun)save.checkpoint[slot]=0;save.clear[slot]|=1<<stage;if(!replayRun&&stage<6&&save.next[slot]<stage+1)save.next[slot]=stage+1;if(score>save.best[slot])save.best[slot]=score;saveRunScore();writeSave();boss=0;completeBegin106(2);song(8);}
void nextBossCycle(void){bphase=1;btimer=0;weak=bcycle%3;weakHP=2+difficulty;guardHP=2+difficulty;bdefended=0;exposure=0;textdirty=1;}
u16 enemyHit(u16 i,s16 x,s16 y){s16 tx=x-foes[i].x,ty=y-foes[i].y;u16 idx=actorShown[i];u8 *m;if(foes[i].active!=1||(waterEntry[i]&&entryAge[i]<60))return 0;
if(i==giantSlot&&growFrame!=99){u16 w=growLayout?96:64,h=growLayout?64:96;if(growFrame==99||tx<0||ty<0||tx>=w||ty>=h)return 0;if(foes[i].dir<0)tx=w-1-tx;m=growthMask(foes[i].kind)+growFrame*768+ty*(w/8)+(tx>>3);return (*m&(128>>(tx&7)))?1:0;}
if(y<HUD_BOTTOM||idx==NO_FRAME||tx<0||tx>63||ty<0||ty>63||occluded(i,x,y))return 0;
if(foes[i].dir<0)tx=63-tx;if(entryActive098[i]&&entryStyle098[i]==2)m=entryData098(foes[i].kind,1)+entryFrame098[i]*512;else if(stage==5&&idx/32==1)m=(u8 *)&highwayMothMask+(idx%32)*512;else if(stage==5&&idx/32==14)m=(u8 *)&highwaySaucerMask+(idx%32)*512;else m=maskData(idx/32)+(idx%32)*512;m+=ty*8+(tx>>3);return (*m&(128>>(tx&7)))?1:0;}
u16 boltHit085(u16 p);u16 enemyCandidates087(u16 p);
u16 shotBegin088(u16 p);
u16 shotBeginReference088(u16 p){u16 w,dmg;if(!hp[p]||respawnTimer[p]||continueWait[p])return 0;actingPlayer=p;if(fire[p]==2){doReload(p);return 0;}if(ay[p]<HUD_BOTTOM)return 0;if(off[p]||(reloadUntil[p]&&(s16)(reloadUntil[p]-videoFrames)>0))return 0;if(cool[p])return 0;
if(weapon[p]&&!rounds[p]){weapon[p]=0;ammo[p]=12;laserFlash[p]=0;}w=weapon[p];if(!w&&!ammo[p]){flashshot[p]=0;sound(8);return 0;}
if(!w)ammo[p]--;else {if(rounds[p])rounds[p]--;if(!rounds[p]){weapon[p]=0;ammo[p]=12;}}
if(w==2&&burstLeft[p])burstLeft[p]--;if(w==2&&!rounds[p])burstLeft[p]=0;cool[p]=w==2?4:w==1?15:w==4?6:w==3?22:3;dmg=w==1?3:w==4?2:w==3?6:1;shotX[p]=ax[p];shotY[p]=ay[p];flashshot[p]=4;shots[p]++;if(w==4)laserEvents[p]++;sound(w==0?0:w==1?(stage>=3?16:4):w==4?4:w==2?5:6);if(w==2){if(!burstLeft[p])textdirty=1;}else textdirty=1;return (w<<8)|dmg;}
void shootBody108(u16 p){u16 i,dmg=1,w,candidates; s16 dx,dy,x;if(boss){if(targetState097==5)return;}
i=shotBegin088(p);if(!i)return;w=i>>8;dmg=i&255;if(!boss&&badgeHit106(p))return;
if(boss&&bossDropActive&&bossDropAge>=60){dx=ax[p]-bossDropX;dy=ay[p]-bossDropY;if(dx<0)dx=-dx;if(dy<0)dy=-dy;if(dx<15&&dy<15){bossDropActive=0;bossDropsTaken++;grantSupply(bossDropType,p);return;}}
if(w==1){buckshotImpact099(p);if(!boss){if(!hitLoot096(p))hitPickup(p);return;}if(hitPickup(p))return;}
if(w==3){rocketImpact062(p);if(!boss){if(!hitLoot096(p))hitPickup(p);return;}if(hitPickup(p))return;}
if(!boss&&hitLoot096(p))return;if(hitPickup(p))return;
if(boss&&targetState097==1){if(targetHit097(p,dmg,w==3)){hits[p]++;sound(7);}return;}
i=boltHit085(p);if(i){i--;{if(boltHP[i]>dmg){boltHP[i]-=dmg;hits[p]++;sound(7);return;}if(bolts[i].boss&&!boltRing[i]){if(stage!=5)counterBoss096();guardHP=0;}bolts[i].active=0;projectiles_destroyed++;awardScore(25);hits[p]++;sound(7);return;}}
if(boss){u16 registered=bossBody063(ax[p],ay[p]),bonus=0;dx=ax[p]-partx;dy=ay[p]-party;if(dx<0)dx=-dx;if(dy<0)dy=-dy;
if(!targetState097&&bphase==1&&dx<18&&dy<18){registered=1;bonus=dmg;if(weakHP<=dmg){weakHP=0;parts_destroyed++;awardScore(100);bphase=2;btimer=0;}else weakHP-=dmg;}
if(!targetState097&&bphase==3&&stage!=5&&bossLunge()){dx=ax[p]-(bx+16);dy=ay[p]-(by+16);if(dx<0)dx=-dx;if(dy<0)dy=-dy;if(dx<34&&dy<34){registered=1;if(guardHP<=dmg){guardHP=0;counterBoss096();}else guardHP-=dmg;}}
if(registered){dmg+=bonus;hits[p]++;bossHitFlash();sound(stage==5?enemyHitSound106(14):3);damagePoints106(p,bossHP,dmg,bx,by-30);if(bossHP<=dmg){bossHP=0;startBossDeath();return;}bossHP-=dmg;}return;}

candidates=enemyCandidates087(p);for(i=0;i<4;i++)if((candidates&(1<<i))&&enemyHit(i,ax[p],ay[p])){hits[p]++;foes[i].flash=8;sound(enemyHitSound106(foes[i].kind));damagePoints106(p,foes[i].hp,dmg,foes[i].x+32,foes[i].y);if(foes[i].hp<=dmg){killEnemy(i);points106(p,100,deathCenterX[i],deathCenterY[i]-16);}else foes[i].hp-=dmg;
break;}

}
/* Body uses at most twelve 32px OBJs; frame geometry follows published art. */
void bossBody085(s16 left,s16 top,u16 buffer);
void drawBoss(void){u16 f,shownPose;
if(state==FAKEOUT||state==BOSSDEATH)f=deathFrame098;else if(state==TRANSFORM){f=31;if(morphDone)f=0;}else if(targetState097)f=targetPose100;else if(bphase==2||bphase==3)f=castPose100;else if(bphase==4)f=38+(btimer>=12);else f=idlePose098();
setBossFrame(f);shownPose=frameShown;bossFrameSize=128;if(shownPose!=NO_FRAME)bossBody085(bx-48,by-40,arenaBoss102?0:bossBuffer);arenaDrawBank102=bossBuffer;bossDrawPose063=shownPose;bossDrawReady063=shownPose!=NO_FRAME;bossDepth101();
if(state==PLAY&&!targetState097&&(bphase==1||bphase==4))sprite(16,partx-16,party-16,14,0);}
static const char *vesperTalk[3]={"VESPER: I founded Nightfall.\nThe CBI buried my research.","Human bodies fail. Alien\nbiology could change that.","The missing were my subjects.\nYou found us before the cure\nwas finished."};
static const char *bossIntro096[6]={
"VALE: Big footprints.\nMERCER: Bigger filing fee.",
"MERCER: Those are not bats.\nVALE: Your appeal is noted.",
"VALE: Keep away from the edge.\nMERCER: The edge is moving.",
"MERCER: That crab has armor.\nVALE: Aim for the attitude.",
"VALE: Containment failed.\nMERCER: I noticed the door.",
"MERCER: The Strange Saucer.\nVALE: Put that in the report."};
void reveal(void){u16 p,page,n,j,x,y,edge=dialogueEdge097();const char *t;sceneclock+=logicStep;clockn+=logicStep;for(p=0;p<players;p++)if(fire[p])intro_shots_blocked++;if(stage==5){u16 travel=sceneclock>120?120:sceneclock;bx=ufoEntryX098-16+(112-(ufoEntryX098-16))*(s16)travel/120;by=ufoEntryY098+(64-ufoEntryY098)*(s16)travel/120;}else{bx=170-sceneclock/4;if(bx<112)bx=112;by=132;}drawBoss();hud();
if(resumeForm106){drawBoss();centered(7,"VESPEROTH");centered(20,"No more human weakness!");advancePrompt107();if(sceneclock>=60&&edge){if(bossVisiblePose063!=NO_FRAME&&bossVisiblePose063/64==7){resumeForm106=0;state=PLAY;bcycle=0;nextBossCycle();clearText();}}return;}
if(stage==6){if(bossIntroPage==99){bossIntroPage=0;bossTalkShown=0;bossTalkLast=videoFrames;clearText();}centered(7,(char *)bossnames[stage]);centered(9,"HOLD YOUR FIRE");t=vesperTalk[bossIntroPage];n=strlen(t);if(bossTalkShown<n&&(u16)(videoFrames-bossTalkLast)>=2){bossTalkLast=videoFrames;bossTalkShown++;if(bossTalkShown==n)bossTalkReady=videoFrames+60;}
if(edge){if(bossTalkShown<n){bossTalkShown=n;bossTalkReady=videoFrames+60;}else if((s16)(videoFrames-bossTalkReady)>=0){bossIntroPage++;bossTalkShown=0;clearText();bossTalkLast=videoFrames;if(bossIntroPage==3){state=PLAY;bcycle=0;nextBossCycle();clearText();return;}}}
x=2;y=20;for(j=0;j<bossTalkShown;j++)if(t[j]=='\n'){x=2;y+=2;}else{putMap(x++,y,0x3c00+t[j]-32);}return;}
if(bossIntroPage==99){bossIntroPage=0;clearText();centered(7,(char *)bossnames[stage]);centered(9,"HOLD YOUR FIRE");bossTalkShown=0;}t=bossIntro096[stage];advancePrompt107();x=2;y=20;for(j=0;t[j];j++){if(t[j]=='\n'){x=2;y+=2;}else putMap(x++,y,0x3c00+t[j]-32);}if(sceneclock>=60&&edge){state=PLAY;bcycle=0;nextBossCycle();clearText();}}
void bossStep(void){u16 t,k=stage==6&&vesperForm?7:stage,low=bossHP<=bossMaxHP/2,limit=bossIdle108[k*6+difficulty*2+low];
if(targetState097){targetStep097();return;}
if(stage==6&&!vesperChanged&&bossHP<=bossMaxHP/2){vesperChanged=1;sound(3);}
if(bphase==1&&!sweepEarlyDone102&&btimer>=30){targetBegin097();targetStep097();return;}
if(bphase==1&&bcycle>=1&&(targetLastCycle097==NO_FRAME||bcycle>=targetLastCycle097+2)){targetBegin097();targetStep097();return;}
t=clockn%240;bx=64+(t<120?t:240-t);by=stage==5?64+((clockn>>5)%5):132+((clockn/24)%7)*3;
if(bphase==1){if(bossVisiblePose063!=NO_FRAME&&(bossVisiblePose063&63)<8)btimer+=logicStep;if(btimer>limit){bphase=2;btimer=0;castPose100=8;bossShotSent=0;bdefended=0;guardHP=2+difficulty;}}
else if(bphase==2||bphase==3){if(poseReady098(castPose100,castPose100==11?(difficulty==0?18:12):((stage==6&&vesperForm)?4:6))){
if(castPose100<12){castPose100++;if(castPose100==12)bphase=3;}
else if(castPose100==12){launch(handX096(0)-16,handY096(0)-16,1);bossShotSent=1;castPose100=13;}
else if(castPose100==13){if(stage!=5&&(bossHP<=bossMaxHP/2||(stage==6&&vesperForm))){launch(handX096(1)-16,handY096(1)-16,1);bossShotSent=2;}castPose100=14;}
else if(castPose100==14&&stage==6&&vesperForm&&bossHP<=bossMaxHP/2){launch(handX096(bcycle&1)-16,handY096(bcycle&1)-16,1);castPose100=15;}else if(castPose100<15)castPose100++;else{bphase=4;btimer=0;exposure=0;}}}
else if(bphase==4){if(poseReady098(38,4)||poseReady098(39,4))btimer+=logicStep;if(btimer>bossRecovery108[k*2+low]){bcycle++;boss_cycles++;nextBossCycle();}}
partx=bx-14+weak*30;party=by+(weak==1?-4:24);drawBoss();drawCharge();bossCounter105();}
void textReference085(u16 x,u16 y,char *t,u16 width){u16 j=0;for(;t[j]&&j<width;j++)putMap(x+j,y,0x3c00+t[j]-32);for(;j<width;j++)putMap(x+j,y,0x3c00);}
u16 hudRetired088[2]={65535,65535},hudJoin088=65535;
void hudAmmoDraw088(u16 p,u16 value);
void hudAmmoDrawReference088(u16 p,u16 value){char t[24];sprintf(t,"AMMO %02u",value);text062(p?24:4,25,t,8);}
void hud(void){u16 p,x,j;char t[24];if(boss&&!sweepActive102&&state!=BOSSDEATH&&state!=FAKEOUT)healthBar(4,stage==5?96:bx-16,stage==5?32:by-40+poseBounds098(frameShown==NO_FRAME?stage:frameShown>>6,frameShown==NO_FRAME?0:frameShown&63)[1]-6,8,bossHP,bossMaxHP);
if(tick%6&&clockn>3&&!textdirty&&!hudLayoutDirty)return;if(hudLayoutDirty){hudBadgesValid105=0;arenaHudForce102=1;hudLayoutDirty=0;hudRetired088[0]=hudRetired088[1]=hudJoin088=65535;hudAmmo082[0]=hudAmmo082[1]=hudWeapon082[0]=hudWeapon082[1]=hudHP082[0]=hudHP082[1]=65535;hudScore062[0]=hudScore062[1]=0xffffffff;hudCredits062=hudStage062=hudSection062=99;for(j=24;j<28;j++)for(x=0;x<32;x++)putMap(x,j,0x3c00);for(j=0;j<6;j++)for(x=0;x<32;x++)putMap(x,j,0x3c00);consoleDrawText(1,0,"P1 MERCER");if(players==2)consoleDrawText(23,0,"P2 VALE");putMap(14,1,0x3c00+159);}
if(hudCredits062!=credits){hudCredits062=credits;sprintf(t,"%02u",credits);text062(16,1,t,2);}if(hudStage062!=stage||hudSection062!=section){hudStage062=stage;hudSection062=section;sprintf(t,"%u-%u",stage+1,section+1);text062(14,0,t,3);}bossBadgeHud098();
for(p=0;p<players;p++){x=p?20:1;if(hudHP082[p]!=hp[p]){hudHP082[p]=hp[p];healthBar(5+p,x*8,8,11,hp[p],maxHP);}if(hudScore062[p]!=scoreP[p]){hudScore062[p]=scoreP[p];formatScore106(p);text062(p?23:1,2,hudScoreText106,9);}if(hudWeapon082[p]!=weapon[p]){drawHudWeapon(p);weaponLabel098(p);hudWeapon082[p]=weapon[p];hudAmmo082[p]=65535;}ammoHud101(p);if(hudRetired088[p]!=retired[p]){hudRetired088[p]=retired[p];text062(p?23:1,3,retired[p]?"OUT":"",6);}}if(players==1&&state==PLAY&&hudJoin088!=1){text062(20,25,"Pull Trigger",12);text062(20,27,"To Join",12);hudJoin088=1;}textdirty=0;}
void drawCover(void){u16 i,j,k,n,stamp=camera>>3;u16 old,v; s16 x,xx,yy;if(chaseActive)return;if(coverStamp==stamp)return;coverStamp=stamp;worldVersion105++;worldCount101=0;for(i=0;i<5;i++)barValue082[i]=65535;
for(j=6;j<27;j++)for(k=0;k<32;k++){old=coverMap[j*32+k];if(old&&((u16 *)scr_txt_font_map)[j*32+k]==old)putMap(k,j,0x3c00);coverMap[j*32+k]=0;}
if(finalBoxArea106())return;
for(i=0;i<8;i++){x=(coverWX[i]-24)/8-(s16)(camera/8);yy=coverY[i]/8-3;n=coverKind[i];worldRect101(x*8,yy*8,48,24);for(j=0;j<3;j++)for(k=0;k<6;k++){xx=x+k;if(xx>=0&&xx<32&&yy+j>=6&&yy+j<27){v=0x1c00+160+n*6+k+j*24;coverMap[(yy+j)*32+xx]=v;putMap(xx,yy+j,v);}}}
for(i=0;i<11;i++){if(i<3){if((section==0?i!=0:i==0)||i<3||badgeCollected(i)||badgeOpen[i])continue;itemPosition(0,i);n=2;}else{if(crate[i-3]>=2)continue;itemPosition(1,i-3);n=supplyType[i-3]==1?3:2;if(crate[i-3]){worldRect101(itemX+4,itemY+8,32,16);continue;}}x=(itemX-8)/8;yy=itemY/8;worldRect101(x*8,yy*8,48,24);for(j=0;j<3;j++)for(k=0;k<6;k++){xx=x+k;if(xx>=0&&xx<32&&yy+j>=6&&yy+j<27){v=0x1c00+160+n*6+k+j*24;coverMap[(yy+j)*32+xx]=v;putMap(xx,yy+j,v);}}}}
void combat(void){u16 i,p,alive=0;Enemy *e;s16 x;if(sweepActive102){sweepCombat102();return;}workPhase085=2;finalBoxes106();handleContinues();if(!hp[0]&&(players==1||!hp[1])&&(continueWait[0]||continueWait[1])){eraseBars();finishBars();hud();drawContinues();return;}
if((!gun&&(pressed[0]&KEY_START))||(gunstart&1)){paused^=1;textdirty=1;if(!paused){arenaHudForce102=1;consoleDrawText(0,12,"                                ");consoleDrawText(0,14,"                                ");coverStamp=999;tagShown[0]=tagShown[1]=99;}}
if(paused){mgCancel088(0);mgCancel088(1);hud();centered(12,"PAUSED: START TO RESUME");centered(14,"SELECT: RETURN TO FILE");if(pressed[0]&KEY_SELECT)enter(FILEMENU);return;}
eraseBars();clockn+=logicStep;if(chaseActive){roadX=384;if(!boss)ufoMark098();perspectiveFrames++;}if(notice)notice--;for(p=0;p<players;p++){if(trainerRefill[p]){trainerRefill[p]=trainerRefill[p]>logicStep?trainerRefill[p]-logicStep:0;if(!trainerRefill[p]){hp[p]=maxHP;trainerRefills++;}}if(reloadUntil[p]&&(s16)(videoFrames-reloadUntil[p])>=0){ammo[p]=12;reloadUntil[p]=0;cool[p]=0;textdirty=1;}if(damageUntil[p]&&(s16)(videoFrames-damageUntil[p])>=0)damageUntil[p]=0;if(cool[p])cool[p]=cool[p]>logicStep?cool[p]-logicStep:0;if(inv[p])inv[p]=inv[p]>logicStep?inv[p]-logicStep:0;mgStep088(p);
if(fire[p]&&hp[p])shoot(p);if(state!=PLAY)return;}
if(!boss){workPhase085=3;for(i=0;i<3;i++)if(foes[i].active)alive++;encounterStep(alive);drawCover();
workPhase085=4;for(i=0;i<4;i++){e=&foes[i];if(!e->active)continue;if(e->active==2){deathEnemy(i);continue;}if(!moveEnemyFast085(i))moveEnemy(i);if(stage>=4&&e->kind==8)guardStep108(i);if(e->active){if(giantSlot==i)drawGiant(i);else drawActor(i);}}

if(finalStarted&&clockn>=finalUntil&&wave>=sectionQuota&&!alive&&camera==256&&!badgeGrace096()){sections_completed++;if(!section){if(replayRun)replayCheckpoint=stage*2+2;else{save.checkpoint[slot]=stage*2+2;saveRunScore();writeSave();}resumeBattle=0;completeBegin106(1);return;}completeBegin106(3);return;}}

else {workPhase085=5;drawCover();bossStep();bossSupplyStep();}supplies097();badgeStep104();
workPhase085=6;drawPools101();drawItems();if(chaseActive)drawRoadside();drawRocket062();

workPhase085=7;for(i=0;i<6;i++){if(bolts[i].active){if(boltDelay[i]){boltDelay[i]=boltDelay[i]>logicStep?boltDelay[i]-logicStep:0;continue;}bolts[i].age+=logicStep;if(bolts[i].age>PROJECTILE_TIME)bolts[i].age=PROJECTILE_TIME;bolts[i].x=bolts[i].sx+(bolts[i].tx-bolts[i].sx)*(s16)bolts[i].age/PROJECTILE_TIME;bolts[i].y=bolts[i].sy+(bolts[i].ty-bolts[i].sy)*(s16)bolts[i].age/PROJECTILE_TIME;if(bolts[i].age>=PROJECTILE_TIME){if(fanBolt100[i]!=2)damagePlayer(bolts[i].target,fanBolt100[i]?3:bolts[i].boss);bolts[i].active=0;}else drawFireball(i);}}

for(p=0;p<players;p++){laserFlash[p]=0;if(flashshot[p]){flashshot[p]--;sprite(46+p,shotX[p]-16,shotY[p]-16,11,0);}else mappedVisible((46+p)*4,OBJ_HIDE);}
workPhase085=8;resolveDeaths();if(state!=PLAY)return;hud();finishBars();drawFeedback();drawContinues();popupStep106();badgeDraw106();}

/* debrief is implemented in v085.inc */
void roadVblank(void){roadCommit();}
void roadSetup(void){forestSeen096=0;signCount096=0;signSeen096[0]=signSeen096[1]=0;entrancePending096=0;entranceShown096=NO_FRAME;setScreenOff();REG_HDMAEN=0;bgInitMapTileSet7(&roadtiles,&roadmap,&roadpal,&roadtiles_end-&roadtiles,0);
dmaCopyVram(&roadside,0x4800,2048);badgeLoad108();dmaCopyCGram(&roadsidePal,128,32);dmaCopyCGram(&uiPal,160,32);dmaCopyVram(&ufobanks,0x6b00,1728);dmaCopyVram(&roadsky,0x7800,3104);dmaCopyVram(&roadskymap,0x7400,2048);dmaCopyCGram((u8 *)&roadskypal,16,32);bgSetGfxPtr(1,0x7000);bgSetMapPtr(1,0x7400,SC_32x32);bgSetScroll(1,0,-1);dmaCopyCGram((u8 *)&spal,128,128);dmaCopyCGram(&redBurst062,144,32);dmaCopyCGram(&roadsidePal,128,32);dmaCopyCGram(&uiPal,160,32);dmaCopyCGram((u8 *)&uiPal,112,32);dmaCopyCGram(&effects090,240,32);

bgSetGfxPtr(0,0x6000);bgSetMapPtr(0,0x7000,SC_32x32);bgSetScroll(0,0,-1);setMode7(0);setMode(BG_MODE1,0);REG_TM=0x13;roadHPtr.mem.p=roadH;roadVPtr.mem.p=roadV;roadModePtr.mem.p=(u8 *)&roadMode;roadXPtr.mem.p=(u8 *)&roadPX;roadYPtr.mem.p=(u8 *)&roadPY;roadY=0;roadX=384;roadFrames=0;roadCurveOffset=0;roadBend=0;chaseActive=1;setScreenOn();}
void putMap(u16 x,u16 y,u16 n);
void deleteBarReference105(u16 i){u16 j;hudBarGeneration105++;u16 *m=(u16 *)scr_txt_font_map;if(barY[i]<28&&barX[i]<32)for(j=0;j<barW[i];j++){u16 n=m[barY[i]*32+barX[i]+j]&1023;if(n>=144&&n<=152)putMap(barX[i]+j,barY[i],coverMap[barY[i]*32+barX[i]+j]?coverMap[barY[i]*32+barX[i]+j]:0x3c00);}barX[i]=barY[i]=99;barW[i]=0;}
void eraseBars(void){memset(barSeen,0,sizeof(barSeen));}
void finishBars(void){u16 i;for(i=0;i<5;i++)if(!barSeen[i]&&barW[i])deleteBar(i);}
void healthBar(u16 id,s16 x,s16 y,u16 width,u16 value,u16 maximum);
void healthBarSlow085(u16 id,s16 x,s16 y,u16 width,u16 value,u16 maximum){u16 col,row,j,fill,n;if(x<0)x=0;if(x>(32-width)*8)x=(32-width)*8;if(id<5&&y<HUD_BOTTOM)y=HUD_BOTTOM;else if(y<0)y=0;if(y>184&&id<5)y=184;if(y>208)y=208;col=(u16)x>>3;row=(u16)y>>3;if(id<5){barSeen[id]=1;if(barX[id]==col&&barY[id]==row&&barW[id]==width&&barValue082[id]==value&&barMaximum082[id]==maximum)return;if(barX[id]!=col||barY[id]!=row||barW[id]!=width)deleteBar(id);barValue082[id]=value;barMaximum082[id]=maximum;hudBarGeneration105++;}if(value>maximum)value=maximum;fill=!value||!maximum?0:value==maximum?width*8:(value*width*8)/maximum;
for(j=0;j<width;j++){n=fill>=8?8:fill;putMap(col+j,row,0x3c00+144+n);if(fill>=8)fill-=8;else fill=0;}if(id<5){barX[id]=col;barY[id]=row;barW[id]=width;}}
u16 flyingReference105(u16 k){return k==3||k==1||k>=14||(stage==5&&k==9);}
u16 coverPixelReference105(u16 j,s16 x,s16 y){s16 dx=x-(((coverWX[j]-24)/8-(s16)(camera/8)))*8,dy=y-(coverY[j]/8*8-24);u16 k,idx=0;u8 *p;if(dx<0||dx>=48||dy<0||dy>=24)return 0;p=coverData(stage)+(dy/8*24+coverKind[j]*6+dx/8)*32;for(k=0;k<4;k++)idx|=((p[(k/2)*16+(dy%8)*2+k%2]>>(7-dx%8))&1)<<k;return idx;}
u16 occludedReference105(u16 i,s16 x,s16 y){u16 j;if(chaseActive||boss||flying(foes[i].kind)||giantSlot==i)return 0;for(j=0;j<8;j++)if(foes[i].ground<coverY[j]&&coverPixel(j,x,y))return 1;return 0;}
u16 depthPriority(u16 i);
void beginGiant(u16 i){if(attackRole[foes[i].kind]==1)return;lungeTarget[i]=chooseAttack103();if(lungeTarget[i]>=players)return;commitAttack103(lungeTarget[i]);lungeFromX[i]=foes[i].wx-(s16)camera;lungeFromY[i]=foes[i].ground-32;lungeToX[i]=players==1?128:lungeTarget[i]?192:64;giantSlot=i;lungeAge[i]=0;largeReadyFrame=videoFrames+2;growthFence=2;giantAttacks++;largeShown=99;growFrame=99;largePending=0;largeChunk=0;growLayout=((u8 *)&growWide)[foes[i].kind];growBuffer=0;giantPalette=(u8 *)&actorPals+foes[i].kind*32;foes[i].lunge=1;enemy_lunges++;scaled_attacks++;requestGrowth(0);sound(foes[i].kind==3?10:3);}
void releaseGiant(void){giantSlot=99;largePending=0;largeChunk=0;largeShown=99;growFrame=99;}
void drawGiant(u16 i){u16 j=0,col,row,sourceCol,cols=growLayout?3:2,rows=growLayout?2:3,base=growLayout?growBuffer*128:growBuffer*8;if(growFrame==99){drawActor(i);return;}for(row=0;row<rows;row++){for(col=0;col<cols;col++){sourceCol=col;if(foes[i].dir<0)sourceCol=cols-1-col;mappedEx((48+j)*4,OBJ_LARGE,OBJ_SHOW);setObject((48+j)*4,foes[i].x+col*32,foes[i].y+row*32,worldDepth101(foes[i].x+col*32,foes[i].y+row*32,32,32,foes[i].ground),foes[i].dir<0,0,base+sourceCol*4+row*64,0);j++;}}healthBar(i,foes[i].x+16,foes[i].y+((u8 *)&growBounds)[(foes[i].kind*GROW_FRAMES+growFrame)*4+1]-6,3,foes[i].hp,enemyMaxHP(foes[i].kind));}

void drawFireball(u16 i){if(bolts[i].boss&&!boltRing[i]){bossFire107(i);return;}u16 a=bolts[i].age,j,count=boltRing[i]?(a<36?1:4):bolts[i].boss&&boltHP[i]>1?4:1,phase=((videoFrames>>2))&1; s16 x=bolts[i].x+8,y=bolts[i].y+8;for(j=0;j<count;j++){u16 id=j?96+i*3+j-1:32+i,n=boltRing[i]?1:0;s16 r=8;mappedEx(id*4,OBJ_SMALL,OBJ_SHOW);setObject(id*4,x+(count==1?0:((j&1)?r:-r)),y+(count==1?0:((j>>1)?r:-r)),3,(count==4?j&1:phase),(count==4?j>>1:phase),448+((n&7))*2+((n>>3))*32,7);}}
s16 handX096(u16 h){u16 f=frameShown==NO_FRAME?stage*64:frameShown;u8 *a=(u8 *)&handAnchors100+f*4;return bx-48+a[(h&1)*2];}
s16 handY096(u16 h){u16 f=frameShown==NO_FRAME?stage*64:frameShown;u8 *a=(u8 *)&handAnchors100+f*4;return by-40+a[(h&1)*2+1];}
void drawCharge(void){u16 h,j,count=stage==6?2:1;if(stage==5||targetState097||bphase!=2||castPose100<10||castPose100>11)return;if(!poseReady098(castPose100,1))return;for(h=0;h<count;h++)for(j=0;j<4;j++){u16 id=(h?26:48)+j;mappedEx(id*4,OBJ_SMALL,OBJ_SHOW);setObject(id*4,handX096(h)-16+(j&1)*16,handY096(h)-16+(j>>1)*16,3,j&1,j>>1,448,1);}}


void drawBurst(u16 i){u16 j,k=foes[i].kind,mechanical=k==8||k==10||k==14,n,pal=7,age=deathAge[i],count=mechanical?3:2; s16 x=deathCenterX[i]-8,y=deathCenterY[i]-8,dx,dy;
if(!mechanical&&k!=2&&k!=5&&k!=7&&k!=9)pal=1;
for(j=0;j<count;j++){u16 id=72+i*6+j,vflip=0;n=4;
if(mechanical){dx=j==0?0:j==1?-6:6;dy=j==0?-5:j==1?3:1;if(age>26&&j)continue;}
else{dx=3+age/5;if(j)dx=-dx;dy=(s16)(age*age/40)-(s16)(age/2);dy+=j?3:-3;n=age<9||age>23?5:10;}
if(!mechanical){if(age>17)vflip=1;}if(x+dx<=-16||x+dx>=256||y+dy<HUD_BOTTOM||y+dy>=224)continue;mappedEx(id*4,OBJ_SMALL,OBJ_SHOW);setObject(id*4,x+dx,y+dy,3,j&1,vflip,448+((n&7))*2+((n>>3))*32,pal);}}

void killEnemy(u16 i){if(foes[i].active!=1)return;deathCenterX[i]=foes[i].x+32;deathCenterY[i]=foes[i].y+32;if(actorShown[i]!=NO_FRAME){u8 *bounds=enemyBounds062(i);s16 cx=(bounds[0]+bounds[2])/2;if(foes[i].dir<0)cx=63-cx;deathCenterX[i]=foes[i].x+cx;deathCenterY[i]=foes[i].y+(bounds[1]+bounds[3])/2;}burstRadius[i]=foes[i].size==40?12:18;if(giantSlot==i&&growFrame!=99){u8 *b=(u8 *)&growBounds+(foes[i].kind*GROW_FRAMES+growFrame)*4;s16 cx=(b[0]+b[2])/2;if(foes[i].dir<0)cx=(growLayout?95:63)-cx;burstRadius[i]=28;deathCenterX[i]=foes[i].x+cx;deathCenterY[i]=foes[i].y+(b[1]+b[3])/2;}foes[i].hp=0;foes[i].active=2;deathAge[i]=0;enemyDeaths++;dropLoot096(i);sound(14);}
void deathEnemy(u16 i){Enemy *e=&foes[i];deathAge[i]+=logicStep;if(deathAge[i]<42){drawBurst(i);}else{if(giantSlot==i)releaseGiant();e->active=0;deathAge[i]=0;}}
void startBossDeath(void){u16 i;targetState097=targetDraw097=targetReady097=0;ufoDeathY063=by;if(stage==5){setScreenOff();if(arenaBoss102){dmaCopyVram(&deathIcons096,0x1c00,2048);dmaCopyVram(&deathIcons096,0x3c00,2048);}else dmaCopyVram(&deathIcons096,0x5c00,2048);dmaCopyCGram((u8 *)&bossPals+160,144,32);setScreenOn();entranceShown096=NO_FRAME;entrancePending096=0;entranceReady096=videoFrames+2;}deathFrame098=24;deathSince098=NO_FRAME;deathPoseTicks098=0;collapseReady098=0;deathX098=bx;deathY098=by;collapseStartY098=by;if(stage==6&&!vesperForm){state=FAKEOUT;sceneclock=0;bossDefeatShown=0;memset(bolts,0,sizeof(bolts));bossDropActive=0;mgCancel088(0);mgCancel088(1);pending[0]=pending[1]=queuedShot[0]=queuedShot[1]=0;clearText();return;}mgCancel088(0);mgCancel088(1);state=BOSSDEATH;deathClock=0;bossDefeatShown=0;bossDeaths++;framePending=0;bossChunk=0;memset(bolts,0,sizeof(bolts));clearText();for(i=0;i<3;i++){barX[i]=barY[i]=99;}sound(stage==5?13:14);}
void fakeoutStep(void){collapse098();}
void bossHitFlash(void){bossFlash=6;}
void counterBoss096(void){if(bdefended)return;bdefended=1;counterFlash096=30;bossFlash=12;sound(7);}
void bossDeath(void){u16 j,duration=stage>=5?600:330;char message[64];deathClock+=logicStep;if(deathClock>duration)deathClock=duration;if(deathClock>60&&deathClock<240&&deathClock%45<logicStep)sound(12);
if(stage==5){deathFrame098=24+(deathClock/40>5?5:deathClock/40);roadX=384;if(deathClock<240){by=ufoDeathY063-deathClock/20+(deathClock>140?(deathClock-140)/2:0);bx=112+deathClock/12;drawBoss();drawRoadside();}else{framePending=0;bossChunk=0;entranceStep096();drawWreck096();}}else{bx=deathX098;by=deathY098;drawBoss();}
smolder098();if(stage!=5&&poseReady098(deathFrame098,3)){if(deathSince098==NO_FRAME)deathSince098=videoFrames;else if(deathFrame098<29&&(u16)(videoFrames-deathSince098)>=40){deathFrame098++;deathSince098=NO_FRAME;}}
/* Detached armour fragments always render ahead of the live body. */
if(stage!=5&&deathClock<220&&frameShown!=NO_FRAME)for(j=0;j<3;j++){u16 id=54+j;mappedEx(id*4,OBJ_SMALL,OBJ_SHOW);setObject(id*4,bx-32+j*32,by-30+deathClock/3,3,j&1,(deathClock>>3)&1,(arenaBoss102?0:bossBuffer*256)+4+j*2,0);}
if(stage==5&&entranceShown096==6&&!entrancePending096)roadStopped=1;hud();if(deathClock>=duration&&(stage==5||poseReady098(29,10))){if(stage==5){if(entranceShown096!=6||entrancePending096)return;roadStopped=1;}finishChapter();return;}}
/* itemPosition is implemented in v085.inc */
/* drawItems is implemented in v085.inc */
/* drawUfoMark is implemented in v085.inc */
/* Reserve complete bodies as rectangles first. Eight-line bins conservatively
   include every actual scanline, without counting adjacent body rows twice. */
void reserveBody(s16 x,s16 y,u16 w,u16 h);
void budgetBatch082(void);void budgetBatch085(void);void budgetClear085(void);
void budgetOne(u16 id);
void limitSprites(void){u16 i;if(sweepList102)return;budgetClear085();if(boss){if(stage==5&&state==BOSSDEATH&&deathClock>=240){if(entranceShown096!=NO_FRAME)reserveBody(128-(entranceShown096==0?64:entranceShown096==1?96:entranceShown096<4?128:entranceShown096==4?160:entranceShown096==5?192:224)/2,88,entranceShown096==0?64:entranceShown096==1?96:entranceShown096<4?128:entranceShown096==4?160:entranceShown096==5?192:224,entranceShown096<3?32:64);}else if(frameShown!=NO_FRAME)reserveBody(bx-48,by-40,128,96);}else{for(i=0;i<3;i++)if(foes[i].active==1){if(giantSlot==i&&largeShown!=99)reserveBody(foes[i].x,foes[i].y,growLayout?96:64,growLayout?64:96);else if(actorShown[i]!=NO_FRAME)reserveBody(foes[i].x,foes[i].y,64,64);}}budgetBatch085();}

/* spawnEnemy is implemented in v085.inc */
/* moveEnemy is implemented in v085.inc */
void actorQuad082(u16 slot,s16 x,s16 y,u16 flip,u16 priority);
u16 actorVisibility085(u16 i);u16 actorBarY085;
void drawActorReference087(u16 i){Enemy *e=&foes[i];u16 j,col,depth,idx=e->kind*32+(e->size==40?0:16)+e->pose;if(e->pose>=8&&!entryActive098[i])e->dir=1;if(!(actorPending&(1<<i))&&actorShown[i]!=idx){actorWanted[i]=idx;actorPending|=1<<i;}
if(actorShown[i]!=NO_FRAME&&(!waterEntry[i]||entryAge[i]>=40)){actorRendered062[i]=1;depth=depthPriority(i);actorQuad082(i,e->x,e->y,e->dir<0,depth);if(!entryActive098[i]){if(actorVisibility085(i))healthBar(i,e->x+20,actorBarY085,3,e->hp,enemyMaxHP(e->kind));}else {u8 *b=entryActive098[i]&&entryStyle098[i]==2?entryBounds098(e->kind)+entryFrame098[i]*4:stage==5&&actorShown[i]/32==1?(u8 *)&highwayMothBounds+(actorShown[i]%32)*4:stage==5&&actorShown[i]/32==14?(u8 *)&highwaySaucerBounds+(actorShown[i]%32)*4:(u8 *)&actorBounds+actorShown[i]*4;s16 left=e->dir<0?63-b[2]:b[0],right=e->dir<0?63-b[0]:b[2];if(e->x+right>=0&&e->x+left<256&&e->y+b[3]>=HUD_BOTTOM&&e->y+b[1]<224){actorDraw098[i]=1;actorDrawFrame098[i]=actorShown[i];}if(e->x+right>=0&&e->x+left<256&&e->y+b[3]>=HUD_BOTTOM&&e->y+b[1]<224)healthBar(i,e->x+20,e->y+b[1]-6,3,e->hp,enemyMaxHP(e->kind));}}}

u16 enemyMaxHPReference105(u16 k){u16 n;if(flying(k))return 1;n=2+(difficulty==2);if(k==0||k==11)n++;if(difficulty&&(k==8||k==10||k==13))n++;return n;}
void awardScore(u16 n){u16 p;if(actingPlayer>=2){for(p=0;p<players;p++)scoreP[p]+=n;}else scoreP[actingPlayer]+=n;score=score>65000-n?65000:score+n;if(actingPlayer<players)scorePopup106(actingPlayer,n);else if(actingPlayer>=2){for(p=0;p<players;p++)scorePopup106(p,n);}}
#include "v085.inc"

/* Form frames have unique IDs 112..125; NO_FRAME cannot collide with art. */
/* Compressed form frames are selected by setBossFrame. */
void dialoguePanel(void){u16 x,y;for(y=19;y<=26;y++)for(x=0;x<32;x++)putMap(x,y,0x3c00);}

static const char *transformLines[3]={
"VESPER: You destroyed the\nshell. Not the discovery.",
"NIGHTFALL was never a cure.\nIt was an evolution.",
"VESPEROTH: No more limits.\nNo more human weakness!"};
void startTransform(void){invalidateBoss103();dialogueReset097();targetState097=0;morphStep=morphHold=morphDone=0;morphClock=0;morphPose=0;state=TRANSFORM;transformPage=0;transformShown=0;transformReady=0;transformLast=videoFrames;sceneclock=0;memset(bolts,0,sizeof(bolts));bossDropActive=0;mgCancel088(0);mgCancel088(1);pending[0]=pending[1]=queuedShot[0]=queuedShot[1]=0;clearText();textdirty=1;sound(3);}
void transformStep(void){const char *t=transformLines[transformPage];u16 n=strlen(t),j,x=2,y=20,edge=dialogueEdge097();bx=deathX098;by=deathY098;if(transformPage==1){u16 seq[16]={0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15};morphClock+=logicStep;morphPose=seq[morphStep];if(!morphDone&&bossVisiblePose063==512+morphPose&&!framePending){morphHold+=logicStep;if(morphHold>=8){morphHold=0;if(morphStep<15)morphStep++;else{morphDone=1;vesperForm=1;invalidateBoss103();spcPlay(2);}}}}

if(textdirty){clearText();centered(1,vesperForm?"VESPEROTH":"THE SHELL BREAKS");textdirty=0;}
drawBoss();if(transformShown<n&&(u16)(videoFrames-transformLast)>=2){transformLast=videoFrames;transformShown++;if(transformShown==n)transformReady=videoFrames+60;}
if(edge){if(transformShown<n){transformShown=n;transformReady=videoFrames+60;}else if((s16)(videoFrames-transformReady)>=0){if(transformPage==1&&!morphDone)return;if(transformPage==2){if((frameShown>>6)!=7||framePending)return;resetPose098();targetLastCycle097=NO_FRAME;targetState097=targetReady097=0;bossMaxHP=bossHealth063(1);bossHealthDrops063=0;bossHP=bossMaxHP;bcycle=0;targetRounds104=0;sweepEarlyDone102=0;sweepCache102=0;bossDropLast=99;bossShotSent=0;state=PLAY;nextBossCycle();clearText();hudLayoutDirty=1;for(j=0;j<players;j++)inv[j]=120;return;}transformPage++;if(transformPage==1){morphStep=morphHold=morphDone=0;morphClock=0;vesperForm=1;sound(3);}transformShown=0;transformLast=videoFrames;textdirty=1;}}
for(j=0;j<transformShown;j++){if(t[j]=='\n'){x=2;y+=2;}else if(x<30&&y<=24)putMap(x++,y,0x3c00+t[j]-32);}}

int main(void){u16 tick_dummy;mathBusy082=0;spcBoot();spcSetBank(&SOUNDBANK__2);spcSetBank(&SOUNDBANK__1);spcSetBank(&SOUNDBANK__0);song(0);consoleSetTextGfxPtr(0x6000);consoleSetTextMapPtr(0x7000);consoleInitDefaultText(7);readSave();enter(TITLE);nmiSet(bossDMA);REG(0x4201)=255;
while(1){workPhase085=12;WaitForVBlank();restoreOrder100();logicStep=(u16)(videoFrames-lastLogicFrame);lastLogicFrame=videoFrames;if(!logicStep)logicStep=1;else if(logicStep>12)logicStep=12;tick++;tick_dummy=sceneGeneration104;workPhase085=1;inputs();spcProcess();bossDrawReady063=0;arenaHudReady102=0;frameBegin085();waterDraw087=0;targetDraw097=0;memset(roadDepth101,0,sizeof(roadDepth101));memset(actorDraw098,0,sizeof(actorDraw098));if(counterFlash096)counterFlash096=counterFlash096>logicStep?counterFlash096-logicStep:0;if(bossFlash)bossFlash=bossFlash>logicStep?bossFlash-logicStep:0;if(state==INITIALS108)initialsStep108();else if(state==GAMEOVER)gameOverStep();else if(state==FAKEOUT)fakeoutStep();else if(state==TRANSFORM)transformStep();else if(state==COMPLETE106)completeStep106();else if(state==ENDING)endingStep();else if(state==BOSSDEATH)bossDeath();else if(state==STORY||state==INTRO)story();else if(state==PLAY)combat();else if(state==REVEAL)reveal();else if(state==RESULTS||state==LOST)debrief();else menus();advanceHud107();workPhase085=11;cursors();frameEnd085();if(state==PLAY||state==REVEAL||state==BOSSDEATH||state==TRANSFORM||state==FAKEOUT||state==COMPLETE106){workPhase085=9;limitSprites();}sortBodies100();workPhase085=10;prepareActor();if(growthFence)growthFence--;if(bossFence)bossFence--;if(scr_txt_dirty){if(arenaHudForce102){arenaHudBuild102();arenaHudForce102=0;}arenaHudReady102=1;}if(scenePending104==1&&tick_dummy==sceneGeneration104)scenePending104=2;}return 0;}

static const s16 roadSample096[96]={-144,-117,-92,-69,-48,-29,-12,5,20,34,48,60,72,82,93,102,112,120,128,136,144,151,157,164,170,175,181,186,191,196,201,206,210,214,218,222,226,229,233,236,239,243,246,249,252,254,257,259,262,265,267,269,271,274,276,278,280,282,284,286,288,289,291,293,294,296,297,299,300,302,303,305,306,307,309,310,311,313,314,315,316,317,319,320,321,322,323,324,325,326,327,328,329,329,330,331};
static const u16 roadScale096[96]={512,499,487,476,465,455,445,435,426,417,409,401,393,386,379,372,365,359,353,347,341,335,330,325,320,315,310,305,301,296,292,288,284,280,276,273,269,265,262,259,256,252,249,246,243,240,238,235,232,230,227,225,222,220,217,215,213,211,208,206,204,202,200,198,196,195,193,191,189,187,186,184,182,181,179,178,176,175,173,172,170,169,167,166,165,163,162,161,160,158,157,156,155,153,152,151};
void roadSprite087(u16 id,s16 x,s16 y,u16 size,u16 tile);
void roadSpriteReference087(u16 id,s16 x,s16 y,u16 size,u16 tile){mappedEx(id*4,size==32?OBJ_LARGE:OBJ_SMALL,OBJ_SHOW);setObject(id*4,x,y,2,0,0,arenaBoss102?tile:tile-64,arenaBoss102?2:0);}
void roadProp096(u16 id,s16 relative,u16 type,u16 side){u16 j=0,size,tile,cache=id>=114?id-114:id==61?6:7; s16 x,y,curve,off;if(relative<roadSample096[0]||relative>roadSample096[95])return;j=roadIndex085[relative-roadSample096[0]];size=j<38?16:32;tile=192+(size==32?type*4:type==0?12:type==1?14:44);curve=roadCurve085[(roadBend+24)*96+j];off=type==2?roadSignOff085[j]:roadTreeOff085[j];x=128+curve+(side?(s16)off:-(s16)off);y=96+j;if(x-(s16)size/2<=-32||x+(s16)size/2>=288)return;roadPropX096[cache]=x;roadPropY096[cache]=y;roadSprite087(id,x-size/2,y-size,size,tile);}
void drawRoadside(void){u16 i,age; s16 q;for(i=0;i<4;i++){q=(((roadFrames&255)*4+i*256)&1023)+roadSample096[0];roadProp096(114+i,q,(i&1),i&1);}if(section&&camera>=176&&!forestSeen096){forestSeen096=1;forestBorn096=roadFrames;}if(forestSeen096)for(i=0;i<2;i++){age=(u16)(roadFrames-forestBorn096);if(age>=i*64)roadProp096(118+i,((age-i*64)%128)*4+roadSample096[0],i,i);}for(i=0;i<2;i++){if(!signSeen096[i]&&!boss&&camera>=(i?208:88)){signSeen096[i]=1;signBorn096[i]=roadFrames;signCount096++;}if(signSeen096[i]==1){q=(s16)(roadFrames-signBorn096[i])*4+roadSample096[0];if(q>roadSample096[95])signSeen096[i]=2;else roadProp096(61+i,q,2,i&1);}}}

void drawWreck096(void){u16 j;for(j=0;j<2;j++){mappedEx((54+j)*4,OBJ_LARGE,OBJ_SHOW);setObject((54+j)*4,144+j*32,160,3,0,0,448+j*4,1);}if(deathClock<480){sprite(16,147,133-((deathClock>>3))%12,5,(deathClock>>3)&1);sprite(17,174,139-(deathClock/6)%16,5,(deathClock>>3)&1);}}
void entranceStep096(void){u16 i,w,h,cols;u8 *p;if(!entrancePending096&&(entranceShown096==NO_FRAME||entranceHold096>=18)&&entranceShown096!=6){entranceWanted096=entranceShown096==NO_FRAME?0:entranceShown096+1;entranceBank096=entranceShown096==NO_FRAME?0:1-entranceBuffer096;entranceSource096=entranceWanted096==0?(u8 *)&entrance096_0:entranceWanted096==1?(u8 *)&entrance096_1:entranceWanted096==2?(u8 *)&entrance096_2:entranceWanted096==3?(u8 *)&entrance096_3:entranceWanted096==4?(u8 *)&entrance096_4:entranceWanted096==5?(u8 *)&entrance096_5:(u8 *)&entrance096_6;entranceChunks096=entranceWanted096<3?2:entranceWanted096==3?4:entranceWanted096<6?6:8;entranceChunk096=0;entranceReady096=videoFrames+2;entrancePending096=1;}
if(entranceShown096==NO_FRAME)return;if(arenaBoss102){arenaDrawBank102=entranceBuffer096;bossDrawReady063=1;}entranceHold096+=logicStep;w=entranceShown096==0?64:entranceShown096==1?96:entranceShown096<4?128:entranceShown096==4?160:entranceShown096==5?192:224;h=entranceShown096<3?32:64;cols=w/32;for(i=0;i<cols*(h/32);i++){mappedEx(i*4,OBJ_LARGE,OBJ_SHOW);setObject(i*4,128-w/2+i%cols*32,88+i/cols*32,2,0,0,(arenaBoss102?0:entranceBuffer096*256)+i%4*4+i/4*64,0);}}



void startGameOver(void){boss=0;actorJobReady=0;actorPending=largePending=framePending=0;bossChunk=0;giantSlot=99;memset(bolts,0,sizeof(bolts));mgCancel088(0);mgCancel088(1);roadStopped=1;state=GAMEOVER;sceneclock=0;scene(44);centered(3,"CBI / CASE STATUS");centered(10,"GAME OVER");centered(12,"INVESTIGATION INTERRUPTED");gameOverReady=videoFrames+120;pending[0]=pending[1]=queuedShot[0]=queuedShot[1]=0;song(9);gameOverStopped=0;gameOverReloadDown=fire[0]==2||fire[1]==2;}
void gameOverStep(void){u16 key=fire[0]==2||fire[1]==2,edge=key&&!gameOverReloadDown;gameOverReloadDown=key;sceneclock+=logicStep;if((s16)(videoFrames-gameOverReady)>=0){centered(25,"Press Reload to Continue");if(!gameOverStopped){spcStop();gameOverStopped=1;gameOverReloadDown=key;return;}if(edge)enter(LOST);else if(!gun&&(pressed[0]&KEY_B))enter(LOST);}}

u16 bossLunge(void){return 0;}

void dropLoot096(u16 i){u16 n=lootNext096,threshold[4]={4,9,15,22};lootKills096++;if(n>=4)return;if(lootKills096<threshold[n])return;lootNext096++;lootActive096[n]=1;lootAge096[n]=0;lootType096[n]=supplyChoice088(supplyType[n*2+1]);lootStarted097[n]=0;if(lootType096[n]==2){lootActive096[n]=0;return;}lootWX096[n]=deathCenterX[i]+camera;lootY096[n]=deathCenterY[i];if(lootY096[n]<64)lootY096[n]=64;if(lootY096[n]>158)lootY096[n]=158;}
void drawLoot096(void){u16 i,n; s16 x,y;for(i=0;i<4;i++)if(lootActive096[i]){if(lootWX096[i]-(s16)camera>=0&&lootWX096[i]-(s16)camera<=240)lootStarted097[i]=1;if(lootStarted097[i])lootAge096[i]+=logicStep;if(lootAge096[i]>(difficulty==0?348:difficulty==1?240:186)){lootActive096[i]=0;continue;}if(lootAge096[i]>(difficulty==0?288:difficulty==1?180:126)&&(((clockn>>3))&1))continue;x=lootWX096[i]-camera;y=lootY096[i]+(lootAge096[i]<60?lootAge096[i]/5:12);if(lootType096[i]==0)weaponPickup063(90+i,40+i,x,y);else{n=lootType096[i]==1?15:7;sprite(90+i,x-16,y-16,n,0);}}}
u16 lootHit085(u16 p);
u16 hitLoot096(u16 p){u16 i=lootHit085(p);if(!i)return 0;i--;lootActive096[i]=0;if(shotActive108)shotTouched108=1;grantSupply(lootType096[i],p);return 1;}
u16 hitLootReference085(u16 p){u16 i;s16 dx,dy;for(i=0;i<4;i++)if(lootActive096[i]&&lootAge096[i]>=24){dx=ax[p]-(lootWX096[i]-camera);dy=ay[p]-(lootY096[i]+(lootAge096[i]<60?lootAge096[i]/5:12));if(dx<0)dx=-dx;if(dy<0)dy=-dy;if(dx<13&&dy<13){lootActive096[i]=0;if(shotActive108)shotTouched108=1;grantSupply(lootType096[i],p);return 1;}}return 0;}

static const u16 weaponPieces096[30]={128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,232,233,234,235,236,237,238,239,249,250,251,252,240,254};
u16 weaponPiece096(u16 w,u16 i){return weaponPieces096[(w>4?0:w)*6+i];}

u16 badgeGrace096(void){u16 i;for(i=0;i<3;i++)if(badgeOpen[i]==1&&!badgeCollected(i))return 1;return 0;}

u8 *enemyBounds062(u16 i){u16 idx=actorShown[i];if(entryActive098[i]&&entryStyle098[i]==2)return entryBounds098(foes[i].kind)+entryFrame098[i]*4;if(i==giantSlot&&growFrame!=99)return (u8 *)&growBounds+(foes[i].kind*GROW_FRAMES+growFrame)*4;
if(stage==5&&idx/32==1)return (u8 *)&highwayMothBounds+(idx%32)*4;
if(stage==5&&idx/32==14)return (u8 *)&highwaySaucerBounds+(idx%32)*4;
return (u8 *)&actorBounds+idx*4;}
u16 attackVisible062(u16 i){u8 *b;s16 x,y;if(actorShown[i]==NO_FRAME||!actorRendered062[i]||visibleAge062[i]<(difficulty?72:120))return 0;
b=enemyBounds062(i);x=foes[i].x+(b[0]+b[2])/2;y=foes[i].y+b[1]+(b[3]-b[1])/3;if(x<20||x>236||y<HUD_BOTTOM||y>208||occluded(i,x,y))return 0;return 1;}
void launchEnemy062(u16 i){u8 *b=enemyBounds062(i);s16 x=(b[0]+b[2])/2,y=b[1]+(b[3]-b[1])/3;if(foes[i].dir<0)x=63-x;launchOwner062=i;launch(foes[i].x+x-16,foes[i].y+y-16,chaseActive&&foes[i].kind==14?2:0);launchOwner062=99;}
void rocketImpact062(u16 p){u16 i;u8 *b;s16 left,right,top,bottom,dx,dy,w;u16 damage;
buckshotFX099[p]=0;rocketX062[p]=ax[p];rocketY062[p]=ay[p];rocketAge062[p]=0;rocketImpacts062++;sound(12);
if(boss)return;
for(i=0;i<4;i++){if(foes[i].active!=1||actorShown[i]==NO_FRAME)continue;b=enemyBounds062(i);w=i==giantSlot&&growFrame!=99?(growLayout?96:64):64;
left=foes[i].x+(foes[i].dir<0?w-1-b[2]:b[0]);right=foes[i].x+(foes[i].dir<0?w-1-b[0]:b[2]);top=foes[i].y+b[1];bottom=foes[i].y+b[3];
dx=ax[p]<left?left-ax[p]:ax[p]>right?ax[p]-right:0;dy=ay[p]<top?top-ay[p]:ay[p]>bottom?ay[p]-bottom:0;
if(dx>32||dy>32)continue;if(dx*dx+dy*dy>1024)continue;
damage=enemyHit(i,ax[p],ay[p])?6:4;hits[p]++;rocketVictims062++;foes[i].flash=8;damagePoints106(p,foes[i].hp,damage,foes[i].x+32,foes[i].y);if(foes[i].hp<=damage){killEnemy(i);points106(p,100,deathCenterX[i],deathCenterY[i]-16);}else foes[i].hp-=damage;
}}
/* Buckshot uses the existing per-player impact slots: no new actors or DMA.
   Half the rocket radius, 3 direct damage / 1 edge damage, at most four foes.
   Cover and submerged entry remain protected. Bosses retain direct-hit rules. */
void buckshotImpact099(u16 p){u16 i,damage;u8 *b;s16 left,right,top,bottom,dx,dy,w,x,y;
buckshotFX099[p]=1;rocketX062[p]=ax[p];rocketY062[p]=ay[p];rocketAge062[p]=0;buckshotImpacts099++;
if(boss)return;
for(i=0;i<4;i++){if(foes[i].active!=1||actorShown[i]==NO_FRAME||(waterEntry[i]&&entryAge[i]<60))continue;
b=enemyBounds062(i);w=i==giantSlot&&growFrame!=99?(growLayout?96:64):64;
left=foes[i].x+(foes[i].dir<0?w-1-b[2]:b[0]);right=foes[i].x+(foes[i].dir<0?w-1-b[0]:b[2]);top=foes[i].y+b[1];bottom=foes[i].y+b[3];
x=ax[p]<left?left:ax[p]>right?right:ax[p];y=ay[p]<top?top:ay[p]>bottom?bottom:ay[p];dx=ax[p]-x;dy=ay[p]-y;
if(dx>16||dx< -16||dy>16||dy< -16)continue;if(dx*dx+dy*dy>256)continue;if(y<HUD_BOTTOM||occluded(i,x,y))continue;
damage=enemyHit(i,ax[p],ay[p])?3:1;hits[p]++;buckshotVictims099++;foes[i].flash=8;damagePoints106(p,foes[i].hp,damage,foes[i].x+32,foes[i].y);
if(foes[i].hp<=damage){killEnemy(i);points106(p,100,deathCenterX[i],deathCenterY[i]-16);}else foes[i].hp-=damage;
}}
void drawRocket062(void){u16 p,j,a; s16 r;for(p=0;p<players;p++){a=rocketAge062[p];if(a>=30)continue;if(buckshotFX099[p]){if(a>=12)continue;r=1+a/2;if(r>6)r=6;}else{r=2+a/2;if(r>14)r=14;}for(j=0;j<4;j++){u16 id=120+p*4+j;s16 x=rocketX062[p]-8+(j&1?r:-r),y=rocketY062[p]-8+(j&2?r:-r);if(x<=-16||x>=256||y<HUD_BOTTOM||y>=224)continue;mappedEx(id*4,OBJ_SMALL,OBJ_SHOW);setObject(id*4,x,y,3,j&1,0,456,7);}rocketAge062[p]+=logicStep;}}

u16 pickupArt063(void){u16 w=nextWeapon098();return w-1;}
u8 *fieldAtlas062(void){u16 n=pickupArt063();if(!n)return (u8 *)&fieldIcons063_0;if(n==1)return (u8 *)&fieldIcons063_1;if(n==2)return (u8 *)&fieldIcons063_2;return (u8 *)&fieldIcons063_3;}
u8 *bossAtlas063(void){u16 n=pickupArt063();if(!n)return (u8 *)&bossIcons063_0;if(n==1)return (u8 *)&bossIcons063_1;if(n==2)return (u8 *)&bossIcons063_2;return (u8 *)&bossIcons063_3;}
void weaponPickup063(u16 left,u16 right,s16 x,s16 y){u16 j,id; s16 xx,yy=y-8;for(j=0;j<2;j++){xx=x-12+j*16;id=j?right:left;if(xx<=-16||xx>=256||yy<HUD_BOTTOM||yy>=224)continue;mappedEx(id*4,OBJ_SMALL,OBJ_SHOW);setObject(id*4,xx,yy,3,0,0,480+j*2,chaseActive?6:2);}}
u16 bossHealth063(u16 form){u16 n=form?(52+difficulty*12)*4+48:(36+difficulty*8)*4+stage*8;if(players==2)n=n*8/5;return (u16)(((u32)n*(stage==0?105:stage<5?110:115)+99)/100);}
u16 bossBody063(s16 x,s16 y){u8 *b;s16 left;if(frameShown==NO_FRAME)return 0;left=bx-48;b=poseBounds098(frameShown>>6,frameShown&63);return x>=left+b[0]&&x<=left+b[2]&&y>=by-40+b[1]&&y<=by-40+b[3];}
void waterWaveReference087(u16 i){u16 j;waterDraw087=1; s16 x=foes[i].wx-(s16)camera,y=foes[i].ground-10;for(j=0;j<3;j++){u16 id=j?26+i*2+j-1:16+i;mappedEx(id*4,OBJ_SMALL,OBJ_SHOW);setObject(id*4,x-20+j*12,y+(j==1?-2:1),3,j==2,0,454,7);}}

#include "v097.inc"

#include "v098.inc"
#include "pickups088.inc"
#include "mg088.inc"

#include "v100.inc"
#include "v101.inc"

#include "v102.inc"
#include "v103.inc"
#include "v104.inc"
#include "v105.inc"

#include "v106.inc"
#include "v107.inc"
#include "v108.inc"
