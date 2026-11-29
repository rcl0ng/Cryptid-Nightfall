/* Independent runtime switches support measured same-ROM ablation. */
u16 perfDepth105=1,perfBudget105=1,perfDraw105=1,perfNative105=1;
u16 bossCacheKind105=65535,bossCacheFills105=0,bossCacheHits105=0;
extern u8 bossCache105A[43008],bossCache105B[6144];
u8 *bossCached105(u16 visual,u16 f);void fillBossCache105(u16 visual);
void budgetReference105(void);
u8 *bossCachePointer105(u16 f);

u16 worldVersion105=0,depthHits105=0,depthMisses105=0,occlusionHits105=0,occlusionMisses105=0;
s16 depthX105[4],depthY105[4],depthFloor105[4],occlusionX105[4],occlusionY105[4],occlusionGround105[4];
u16 depthWorld105[4],depthCount105[4],depthValue105[4],depthValid105[4],occlusionWorld105[4],occlusionCamera105[4],occlusionValue105[4],occlusionValid105[4];
u16 hudBadgesValid105=0,hudBadgesMask105=0,hudBadgesStage105=0,hudBadgesSlot105=0,counterValid105=0,counterState105=0,counterWorld105=0;
u16 hudBarGeneration105=0,feedbackReloadEpoch105[2],feedbackDamageEpoch105[2],hudSkip105=0;
u16 flyingReference105(u16 k);u16 enemyMaxHPReference105(u16 k);u16 floorDepthReference105(u16 i);u16 actorDepthReference105(u16 i);u16 occludedReference105(u16 i,s16 x,s16 y);u16 coverPixelReference105(u16 j,s16 x,s16 y);
void deleteBarReference105(u16 i);void bossBadgeHudReference105(void);void bossCounter105(void);
u16 coverPixel(u16 j,s16 x,s16 y);void deleteBar(u16 i);
u16 hudTextEpoch105=0;
