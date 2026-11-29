/* v0.9.8: screen-published animation clocks and consistent boss pose geometry. */
extern char bossBridge0,bossBridge1,bossBridge2,bossBridge3,bossBridge4,bossBridge5,bossBridge6,bossBridge7,roadRewards3;
extern char entry098_1,entry098_3,entry098_14,entry098_16,entryMask098_1,entryMask098_3,entryMask098_14,entryMask098_16,entryBounds098_1,entryBounds098_3,entryBounds098_14,entryBounds098_16;
volatile u16 actorVisible098[4]={65535,65535,65535,65535},actorVisibleSince098[4],actorDraw098[4],actorDrawFrame098[4];
u16 walkLoops098[4],travelRemainder098[4],entryActive098[4],entryStyle098[4],entryFrame098[4],entryHold098[4],entrySeen098[4];
s16 entryFromX098[4],entryToX098[4],entryToY098[4];
u16 poseKey098=0,poseGoal098=0,poseQueue098[16],poseLength098=0,poseIndex098=0,bossIdleKey098=0;
u16 deathFrame098=8,deathSince098=65535,collapseReady098=0,deathPoseTicks098=0,targetPending098=0;
s16 deathX098=112,deathY098=132,collapseStartY098=132,ufoEntryX098=128,ufoEntryY098=80;
u16 ufoEntryValid098=0,iconPending098=0,replayWeapon098=0;
u16 targetFramesVisible098=0,completedWalks098=0;
void publish098(void);u16 pose098(u16 goal);u16 idlePose098(void);u8 *bridge098(u16 family);u8 *poseBounds098(u16 family,u16 pose);
void resetPose098(void);u16 poseReady098(u16 key,u16 hold);void smolder098(void);void collapse098(void);
void spawnEntry098(u16 i);u16 moveEntry098(u16 i);u8 *entryData098(u16 kind,u16 mask);u8 *entryBounds098(u16 kind);
u16 nextWeapon098(void);void giveWeapon098(void);u8 *roadAtlas098(void);void migrateWeapons098(void);
void weaponLabel098(u16 p);void bossBadgeHud098(void);void ufoMark098(void);

u8 entryStage098[2048];void unpackEntry098(u8 *src);
