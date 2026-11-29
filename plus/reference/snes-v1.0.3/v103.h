u16 attackNext103=0,attackCount103[2]={0,0},hudOffset103=0;
s16 floorY103[4];
u16 floorDepth103(u16 i);void prepareFloor103(void);void sortBodiesNative103(void);void invalidateBoss103(void);
u16 chooseAttack103(void);void commitAttack103(u16 p);

#include "art103.h"
u16 targetWanted103[4]={65535,65535,65535,65535},targetHave103[4]={65535,65535,65535,65535};
volatile u16 targetJob103=0;u16 targetJobIndex103=0,targetJobKey103=0;
u16 recoilBonus103=0,recoilAwards103=0;
u8 *recoilData103(u16 k);u8 *targetData103(u16 hp,u16 clock);
void targetReset103(void);void targetMarkers103(void);u16 targetUIVblank103(void);
void targetSuccess103(void);void targetRecoilStep103(void);

u16 waterAllowed103(u16 k);

u8 *targetSource103;void uploadTarget103(u8 *source,u16 column);

u16 reloadLatch103[2]={0,0};

extern char offsetZero103;void fieldLayers103(void);
