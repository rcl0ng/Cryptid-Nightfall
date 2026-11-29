#include "sweepData102.h"
extern u8 sweepBackground102[2048],sweepStage102[16384];
u16 sweepActive102=0,sweepCache102=0,sweepUpload102=0,sweepChunk102=0,sweepUploadFrame102=0,sweepUploadBank102=0,sweepLoaded102=65535,sweepLoadedBank102=0,sweepDisplay102=0,sweepShown102=65535,sweepSince102=0,sweepDrawFrame102=0,sweepDrawBank102=0,sweepDrawReady102=0,sweepList102=0,sweepRestore102=0,sweepEarlyDone102=0,sweepEarlyNow102=0,sweepCycles102=0,sweepFrames102=0,sweepLength102=16384,sweepCursor102=0;
u8 *sweepData102(u16 k,u16 f);u8 *sweepMeta102(u16 k);
void unpackSweep102(u8 *source,u8 *dest);void readSweep102(u8 *dest,u16 address,u16 size);void markSweep102(void);
void sweepStart102(void);void sweepCombat102(void);void sweepStep102(void);void sweepDraw102(void);u16 sweepVblank102(u16 busy);
#include "arenaData102.h"
u16 arenaBoss102=0,arenaDrawBank102=0,arenaDisplay102=65535,arenaHudReady102=0,arenaRoadLast102=65535,arenaRoadBytes102=0,sweepRestoreBank102=0;
void arenaSetup102(void);void arenaHudBuild102(void);u16 arenaRoadVblank102(void);u16 arenaFree102(u16 bank);
u8 *arenaTiles102(u16 k);u8 *arenaMap102(u16 k);u8 *arenaFont102(u16 k);u16 arenaBytes102(u16 k);

u16 audioLoad102=0,audioSample102=0;

u16 arenaHudForce102=1;
