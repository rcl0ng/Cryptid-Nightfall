/* Reconstructed v0.9.7 mechanics; native SNES source. */
extern char bossTargets097,smokePal097,scene42,scene42_end,map42,pal42,scene43,scene43_end,map43,pal43;
typedef struct {u16 valid,stage,players,credits,hp[2],weapon[2],rounds[2],ammo[2],used,form106;u32 score[2],base[2];} ReplayGate097;
ReplayGate097 replayGate097={0};
u16 restoreGate097=0,walkWanted097[4],walkSeen097[4],walkStamp097[4];
u16 supplyAge097[8],supplyStarted097[8],lootStarted097[4];
volatile u16 dialogPress097[2]={0,0};u16 dialogSeen097[2]={0,0};
u16 targetState097=0,targetCount097=0,targetHP097[4],targetClock097=0,targetLimit097=0,targetLastCycle097=0,targetHitMask097=0;
volatile u16 targetReady097=0,targetDraw097=0;
s16 targetX097[4],targetY097[4],beamX097=0;
u16 flashCache097[12],flashValid097=0,flashPalette097=0,flashAddress097=0,flashPhase097=0;
void flashPublish097(void);void dialogueReset097(void);u16 dialogueEdge097(void);
u16 walkPose097(u16 i);u16 attackPermit097(u16 i);void supplies097(void);
void targetBegin097(void);void targetStep097(void);void targetDrawMarkers097(void);u16 targetHit097(u16 p,u16 damage,u16 rocket);
void beamDraw097(void);void drawBadge097(u16 i);void smoke097(void);void join097(void);
void startBoss097(u16 capture);void gateStore097(void);void gateLoad097(void);void gateCredits097(void);void gateHeal097(void);
u16 gateExists097(void);void gateClear097(void);
