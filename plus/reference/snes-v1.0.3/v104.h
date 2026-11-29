/* Scene publication, playtest balance and challenge state. */
volatile u16 scenePending104=0;u16 sceneGeneration104=0,sceneCommits104=0;
u16 runOrigin104=0,targetTier104=0,targetRounds104=0,targetMax104=2,targetRng104=46621;
u16 badgeStage104[3],badgeDeadline104[3],badgeProgress104[3],badgeGuard104[3],badgeSerial104[3],spawnSerial104[4];
u16 badgeCue104=65535,badgeTick104=65535,badgeWins104=0,badgeMiss104=0;
void screenOn104(void);void sceneCommit104(void);void resetBadge104(void);void badgeStep104(void);void drawBadges104(void);u16 badgeTouch104(u16 p,u16 i);u16 badgePaused104(void);
u16 endingChoice104(void);u16 endingScene104(void);void healthBarEntry104(u16 i);void clearFinalBoxes104(void);
u16 roleWait104(u16 k);
void badgeCueText104(u16 i,u16 action);void badgeUnlock104(u16 i);
u16 chooseTier104(void);
u16 reloadPadAge104[2]={0,0};
