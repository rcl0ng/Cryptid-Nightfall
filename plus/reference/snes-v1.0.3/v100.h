/* Approved native v1.0 art:32 actor poses per kind,64-slot boss IDs. */
extern char bossBounds100,bossTargets100,handAnchors100,ufoCrashPal100;
extern char highwayMothB,highwaySaucerB;
void unpackGrowth100(u8 *source,u8 *dest);
u8 growthStage100[4096],sortBackup100[130],sortPair100[30];
u16 sortKey100[13],sortGroup100[13],sortSource100[30],sortOn100=0,sortMap100[4],sortGiant100=57;
void sortNative100(void);void restoreNative100(void);void restoreOrder100(void);void sortBodies100(void);
u16 targetPose100=32,targetAttack100=0,castPose100=8;
u16 enemyAttackPose100[4],fanBolt100[6];
u8 *actorBank100(u16 k,u16 near);u8 *bossData100(u16 k,u16 f);
void enemyAttack100(u16 i,u16 role,u16 wait,u16 wind);
u16 enemyReady100(u16 i,u16 pose,u16 hold);void fanLaunch100(u16 n);
extern char actorB0,actorB1,actorB2,actorB3,actorB4,actorB5,actorB6,actorB7,actorB8,actorB9,actorB10,actorB11,actorB12,actorB13,actorB14,actorB15,actorB16,actorB17;
extern char boss100_0_0,boss100_0_1,boss100_0_2,boss100_0_3,boss100_0_4,boss100_0_5,boss100_0_6,boss100_0_7,boss100_0_8,boss100_0_9,boss100_1_0,boss100_1_1,boss100_1_2,boss100_1_3,boss100_1_4,boss100_1_5,boss100_1_6,boss100_1_7,boss100_1_8,boss100_1_9,boss100_2_0,boss100_2_1,boss100_2_2,boss100_2_3,boss100_2_4,boss100_2_5,boss100_2_6,boss100_2_7,boss100_2_8,boss100_2_9,boss100_3_0,boss100_3_1,boss100_3_2,boss100_3_3,boss100_3_4,boss100_3_5,boss100_3_6,boss100_3_7,boss100_3_8,boss100_3_9,boss100_4_0,boss100_4_1,boss100_4_2,boss100_4_3,boss100_4_4,boss100_4_5,boss100_4_6,boss100_4_7,boss100_4_8,boss100_4_9,boss100_5_0,boss100_5_1,boss100_5_2,boss100_5_3,boss100_5_4,boss100_5_5,boss100_5_6,boss100_5_7,boss100_5_8,boss100_5_9,boss100_6_0,boss100_6_1,boss100_6_2,boss100_6_3,boss100_6_4,boss100_6_5,boss100_6_6,boss100_6_7,boss100_6_8,boss100_6_9,boss100_7_0,boss100_7_1,boss100_7_2,boss100_7_3,boss100_7_4,boss100_7_5,boss100_7_6,boss100_7_7,boss100_7_8,boss100_7_9;
