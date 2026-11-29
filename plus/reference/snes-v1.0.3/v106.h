/* v1.0.1b: explicit attempt intent, completion gate, damage awards and bounded UI. */
#define COMPLETE106 23
u16 creditMode106=0,resumeForm106=0,completeNext106=0,completeReady106=0;
u16 popupValue106[2],popupSince106[2],popupLen106[2],popupMapX106[2],popupMapY106[2];
s16 popupX106[2],popupY106[2];u16 popupCells106[12];
u16 badgeActive106=99,badgeClock106=0,badgeLimit106=360,badgeMask106=0,badgeTexture106=65535,badgePending106=65535,badgePublished106=65535;
s16 badgeTargetX106[3],badgeTargetY106[3];u16 badgeMapShown106=0,badgeMapEpoch106=65535;
extern char badgeRings106;
void creditStore106(void);u16 creditValue106(u16 fallback);
void completeBegin106(u16 next);void completeStep106(void);
void points106(u16 p,u16 amount,s16 x,s16 y);void damagePoints106(u16 p,u16 hp,u16 damage,s16 x,s16 y);u16 enemyHitSound106(u16 k);
void popupStep106(void);void overlayReset106(void);void badgeDraw106(void);u16 badgeVblank106(void);
u16 badgeHit106(u16 p);void badgeErase106(void);void finalBoxes106(void);u16 finalBoxArea106(void);

u16 finalCleared106=0,pointsAnchor106=0;s16 pointsX106=0,pointsY106=0;
void scorePopup106(u16 p,u16 amount);void itemPositionNative106(u16 kind,u16 i);s16 lungeDepth106(u16 i);

void badgeAward106(u16 p,u16 i);

u16 popupUnder106[12];

char popupText106[12];u16 popupCached106[2],popupDigits106[2],popupEpoch106[2];
void popupPaint106(u16 p,u16 col,u16 row,u16 len,u16 oldLen);

char hudScoreText106[12];void formatScore106(u16 p);void formatPopup106(u16 p);
