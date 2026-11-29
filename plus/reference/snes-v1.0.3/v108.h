/* v1.0.3: chapter accuracy and lightgun initials; independent SRAM extension.
   Keep these uninitialised so their storage stays in the lower-bank C bss. */
#define INITIALS108 24
typedef struct {u16 magic,version;u8 initials[18];u16 ready[3],accuracyValid[3],accuracyStage[3],partial[3];u32 shots[6],hits[6];u16 check;} Stats108;
Stats108 stats108;
u32 chapterShots108[2],chapterHits108[2];
u16 statsLoaded108,statsPending108,shotActive108,shotTouched108,statsStage108,statsPartial108;
u16 initialsPlayer108,initialsMask108,initialsNext108,initialsSection108,initialsLen108,initialsBypass108,initialsSince108;
char initialsEntry108[4];
u16 encounterPhase108,threatReady108,guardUntil108[4],guardNext108[4];s16 guardDir108[4];
void statsRead108(void);void statsWrite108(void);void statsClear108(u16 file);void accuracyBegin108(u16 resume);u16 accuracyPercent108(u16 p);void accuracyCard108(void);
u16 initialsGate108(u16 section);void initialsStep108(void);void initialsShow108(void);void initialsOpen108(u16 mask,u16 section,u16 next);
void shootBody108(u16 p);u16 hitPickupBody108(u16 p);void readSaveBody108(void);void readSave(void);
u16 stageWait108(u16 n);u16 spawnLane108(u16 wave);void guardStep108(u16 i);

static const u16 bossIdle108[48]={104,92,84,72,64,52,94,82,75,63,56,44,86,75,67,56,48,37,80,69,61,50,42,31,75,63,56,44,37,25,67,56,48,37,30,19,61,50,43,32,24,13,41,30,23,12,17,10};
static const u16 bossRecovery108[16]={48,36,46,35,46,35,46,35,46,35,45,34,45,34,23,17};

extern char badgeFull108;void badgeLoad108(void);
