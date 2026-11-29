/* The v10 battery-save prefix is unchanged. New data lives at SRAM byte512. */
u16 statsChecksum108(void){u16 i,c=0x184d,*p=(u16 *)&stats108;for(i=0;i<48;i++)c^=p[i]+i*43;return c;}
void statsStore108(void){u16 i,*p=(u16 *)&stats108;volatile u16 *s=(volatile u16 *)0x700200;stats108.magic=0x584e;stats108.version=1;stats108.check=statsChecksum108();for(i=0;i<sizeof(Stats108)/2;i++)s[i]=p[i];}
void statsClear108(u16 file){u16 i,j;if(file>=3)return;stats108.ready[file]=stats108.accuracyValid[file]=stats108.partial[file]=0;stats108.accuracyStage[file]=99;for(i=0;i<6;i++)stats108.initials[file*6+i]=' ';for(i=0;i<2;i++){j=file*2+i;stats108.shots[j]=stats108.hits[j]=0;}}
void statsRead108(void){u16 i,*p=(u16 *)&stats108;volatile u16 *s=(volatile u16 *)0x700200;for(i=0;i<sizeof(Stats108)/2;i++)p[i]=s[i];
if(stats108.magic!=0x584e||stats108.version!=1||stats108.check!=statsChecksum108()){memset(&stats108,0,sizeof(Stats108));for(i=0;i<3;i++)statsClear108(i);}else{for(i=0;i<18;i++)if(stats108.initials[i]!=' '&&(stats108.initials[i]<'A'||stats108.initials[i]>'Z'))stats108.initials[i]=' ';}
statsLoaded108=1;statsStage108=99;statsPending108=shotActive108=shotTouched108=0;initialsBypass108=initialsMask108=initialsPlayer108=initialsNext108=initialsSection108=initialsLen108=initialsSince108=0;chapterShots108[0]=chapterShots108[1]=chapterHits108[0]=chapterHits108[1]=0;statsStore108();}
void readSave(void){statsLoaded108=0;readSaveBody108();statsRead108();}
void statsWrite108(void){u16 p,j;if(!statsLoaded108)return;if(shotActive108){statsPending108=1;return;}if(!replayRun&&statsStage108==stage){stats108.accuracyValid[slot]=1;stats108.accuracyStage[slot]=stage;stats108.partial[slot]=statsPartial108;for(p=0;p<2;p++){j=slot*2+p;stats108.shots[j]=chapterShots108[p];stats108.hits[j]=chapterHits108[p];}}statsPending108=0;statsStore108();}
void accuracyBegin108(u16 resume){u16 p,j,retain=creditMode106!=1&&!advanceRun&&!replayRun&&stats108.accuracyValid[slot]&&stats108.accuracyStage[slot]==stage;
if(replayRun&&creditMode106==2&&statsStage108==stage)return;
statsStage108=stage;statsPartial108=retain?stats108.partial[slot]:(resume?1:0);for(p=0;p<2;p++){j=slot*2+p;chapterShots108[p]=retain?stats108.shots[j]:0;chapterHits108[p]=retain?stats108.hits[j]:0;}
encounterPhase108=(videoFrames+stage*13+(u16)scoreP[0])%6;}
u16 accuracyPercent108(u16 p){u32 n;if(!chapterShots108[p])return 0;n=(chapterHits108[p]*100+chapterShots108[p]/2)/chapterShots108[p];return (u16)n;}
void accuracyCard108(void){char t[40],a[4],b[4];u16 p,j;for(p=0;p<3;p++){j=slot*6+p;a[p]=stats108.initials[j];b[p]=stats108.initials[j+3];}a[3]=b[3]=0;centered(16,"ACCURACY");
if(players==1){if(chapterShots108[0])sprintf(t,"P1 %s %u%%",a,accuracyPercent108(0));else sprintf(t,"P1 %s N/A",a);}
else{if(chapterShots108[0]&&chapterShots108[1])sprintf(t,"P1 %s %u%%  P2 %s %u%%",a,accuracyPercent108(0),b,accuracyPercent108(1));else if(!chapterShots108[0]&&!chapterShots108[1])sprintf(t,"P1 %s N/A  P2 %s N/A",a,b);else if(!chapterShots108[0])sprintf(t,"P1 %s N/A  P2 %s %u%%",a,b,accuracyPercent108(1));else sprintf(t,"P1 %s %u%%  P2 %s N/A",a,accuracyPercent108(0),b);}centered(17,t);if(statsPartial108)centered(3,"ACCURACY SINCE RESUME");}
/* Existing hit counters include splash victims. A fired shot succeeds at most once. */
void shoot(u16 p){u16 before=shots[p],hit=hits[p],drop=bossDropsTaken;shotActive108=1;shotTouched108=0;shootBody108(p);
/* Early guards avoid a mixed-width && branch in the 816 compiler. */
if(shots[p]==before){shotActive108=0;if(statsPending108)statsWrite108();return;}
if(chapterShots108[p]==0x00ffffff){shotActive108=0;if(statsPending108)statsWrite108();return;}
chapterShots108[p]++;if(hits[p]!=hit||bossDropsTaken!=drop||shotTouched108)chapterHits108[p]++;shotActive108=0;if(statsPending108)statsWrite108();}

u16 hitPickup(u16 p){return hitPickupBody108(p);}

/* Thirty cells: A-Z, BKSP, SPC, END, and a deliberately inactive final cell. */
void initialsShow108(void){u16 i,j;char t[40],c[4];clearText();sprintf(t,"AGENT %u INITIALS",initialsPlayer108+1);centered(2,t);sprintf(t,"%c %c %c",initialsLen108>0?initialsEntry108[0]:'_',initialsLen108>1?initialsEntry108[1]:'_',initialsLen108>2?initialsEntry108[2]:'_');centered(5,t);
for(i=0;i<30;i++){j=1+(i%6)*5;if(i<26){c[0]='[';c[1]='A'+i;c[2]=']';c[3]=0;text062(j+1,9+(i/6)*3,c,3);}else if(i==26)text062(j,9+(i/6)*3,"BKSP",4);else if(i==27)text062(j+1,9+(i/6)*3,"SPC",3);else if(i==28)text062(j+1,9+(i/6)*3,"END",3);}
centered(25,"SHOOT LETTERS / END TO ACCEPT");centered(27,"RELOAD: BACKSPACE");textdirty=0;}
void initialsLoad108(void){u16 i,j;initialsLen108=0;for(i=0;i<3;i++){j=slot*6+initialsPlayer108*3+i;initialsEntry108[i]=stats108.initials[j];if(initialsEntry108[i]!=' ')initialsLen108=i+1;}initialsEntry108[3]=0;initialsSince108=videoFrames+15;textdirty=1;dialogueReset097();}
void initialsOpen108(u16 mask,u16 section,u16 next){u16 p;initialsMask108=mask;initialsSection108=section;initialsNext108=next;initialsPlayer108=(mask&1)?0:1;scene(44);state=INITIALS108;initialsLoad108();for(p=0;p<2;p++)pending[p]=queuedShot[p]=fire[p]=0;}
u16 initialsGate108(u16 section){u16 mask=(1<<players)-1;if(initialsBypass108)return 0;mask&=~stats108.ready[slot];if(stage==0&&!section&&creditMode106==1&&!advanceRun)mask=(1<<players)-1;if(!mask)return 0;initialsOpen108(mask,section,0);return 1;}
void initialsStep108(void){u16 p=initialsPlayer108,n,i,letter=0;char c;if(textdirty)initialsShow108();if((s16)(videoFrames-initialsSince108)<0)return;
if(fire[p]==2){if(initialsLen108)initialsEntry108[--initialsLen108]=' ';textdirty=1;return;}if(fire[p]!=1)return;if(ax[p]<8||ax[p]>=248||ay[p]<64||ay[p]>=184)return;n=(ay[p]-64)/24*6+(ax[p]-8)/40;if(n>=29)return;
if(n<26){if(initialsLen108<3)initialsEntry108[initialsLen108++]='A'+n;}
else if(n==26){if(initialsLen108)initialsEntry108[--initialsLen108]=' ';}
else if(n==27){if(initialsLen108<3)initialsEntry108[initialsLen108++]=' ';}
else{for(i=0;i<initialsLen108;i++)if(initialsEntry108[i]>='A'&&initialsEntry108[i]<='Z')letter=1;if(!letter)return;for(i=0;i<3;i++)stats108.initials[slot*6+p*3+i]=i<initialsLen108?initialsEntry108[i]:' ';stats108.ready[slot]|=1<<p;statsStore108();initialsMask108&=~(1<<p);
if(initialsMask108){initialsPlayer108=1;initialsLoad108();return;}for(i=0;i<2;i++)pending[i]=queuedShot[i]=fire[i]=0;dialogueReset097();if(initialsNext108){enter(initialsNext108);return;}initialsBypass108=1;startChapter(initialsSection108);initialsBypass108=0;return;}textdirty=1;}

/* Chapter3-7 pacing; entrance, visibility and attack windups are retained. */
u16 stageWait108(u16 n){u16 percent=stage<2?100:stage==2?95:stage==3?92:stage==4?90:stage==5?88:85;return (n*percent+99)/100;}
u16 spawnLane108(u16 n){u16 k;if(stage<2)return n%3;k=(n+encounterPhase108)%3;if(stage==5){if(k==1)k=2;else if(k==2)k=1;}if(encounterPhase108&1)k=2-k;return k;}
void guardStep108(u16 i){Enemy *e=&foes[i];s16 x;if(stage<4||e->kind!=8||e->active!=1||giantSlot==i||attackSent[i]||!actorRendered062[i])return;
if(guardUntil108[i]){if((s16)(videoFrames-guardUntil108[i])>=0){guardUntil108[i]=0;guardNext108[i]=clockn+stageWait108(180);return;}}
else{if(clockn<guardNext108[i]||visibleAge062[i]<80)return;guardDir108[i]=e->wx-(s16)camera<128?1:-1;guardUntil108[i]=videoFrames+12;}
x=e->wx+guardDir108[i]*(s16)(logicStep*2);if(x<camera+32)x=camera+32;if(x>camera+224)x=camera+224;e->wx=x;e->x=x-(s16)camera-32;depthValid105[i]=occlusionValid105[i]=0;}

/* Full 32px shield occupies padding outside every giant body. */
void badgeLoad108(void){u16 r;for(r=0;r<4;r++)dmaCopyVram((u8 *)&badgeFull108+r*128,0x4cc0+r*0x100,128);}
