/* Selection balances actual committed attacks, independent of spawn side. */
u16 chooseAttack103(void){return activeTarget(attackNext103);}
void commitAttack103(u16 p){if(p>=players)return;attackCount103[p]++;if(players==2)attackNext103=1-p;else attackNext103=0;}
u16 floorDepthReference105(u16 i){if(giantSlot==i)return lungeDepth106(i);if(entryActive098[i])return foes[i].ground;if(flying(foes[i].kind))return pathBase[i];return foes[i].ground;}
void prepareFloor103(void);
void sortBodies100(void){if(boss)return;if(state!=PLAY)return;prepareFloor103();sortBodiesNative103();}

#include "art103.inc"
void targetReset103(void){u16 i;targetJob103=0;for(i=0;i<4;i++)targetWanted103[i]=targetHave103[i]=NO_FRAME;}
void targetMarkers103(void){u16 i,clock,hp; s16 x,y;
clock=targetClock097>=targetLimit097?0:1+(targetLimit097-targetClock097-1)*12/targetLimit097;
for(i=0;i<targetCount097;i++){x=bx;y=by-22;
if(targetCount097==2)x+=i?28:-28;
else if(targetCount097==3){if(i<2)x+=i?30:-30;else y+=42;}
else{x+=(i&1)?30:-30;if(i>=2)y+=42;}
if(stage==5){x=bx-40+i*40;y=by+26;}
if(x<17)x=17;if(x>239)x=239;if(y<65)y=65;if(y>184)y=184;
targetX097[i]=x;targetY097[i]=y;if(!targetHP097[i])continue;
hp=(targetHP097[i]*5+targetMax104-1)/targetMax104;if(hp>5)hp=5;
targetWanted103[i]=hp*13+clock;
if(targetHave103[i]!=NO_FRAME){mappedEx((54+i)*4,OBJ_LARGE,OBJ_SHOW);setObject((54+i)*4,x-16,y-16,3,0,0,256+i*4,5);}}
if(!targetJob103)for(i=0;i<targetCount097;i++)if(targetHP097[i]&&targetWanted103[i]!=targetHave103[i]){targetJobIndex103=i;targetJobKey103=targetWanted103[i];targetSource103=targetData103(targetWanted103[i]/13,clock);targetJob103=1;break;}
targetDraw097=1;}
u16 targetUIVblank103(void){if(!targetJob103)return 0;if(targetState097!=1){targetJob103=0;return 0;}uploadTarget103(targetSource103,targetJobIndex103*64);if(!(REG(0x4212)&128)){dmaLate++;dmaLateKind[3]++;}targetHave103[targetJobIndex103]=targetJobKey103;targetJob103=0;return 1;}

void targetSuccess103(void){targetJob103=0;targetState097=5;targetDraw097=targetReady097=0;targetPose100=40;recoilBonus103=(bossMaxHP*(targetTier104+1)+15)/16;damagePoints106(actingPlayer,bossHP,recoilBonus103,bx,by-30);bossHP=bossHP>recoilBonus103?bossHP-recoilBonus103:0;recoilAwards103++;bossFlash=8;counterFlash096=30;centered(5,"TARGETS CLEARED");sound(3);}
void targetRecoilStep103(void){if(!poseReady098(targetPose100,6))return;if(targetPose100<42){targetPose100++;return;}centered(5,"                                ");targetState097=0;targetDraw097=targetReady097=0;if(!bossHP){startBossDeath();return;}bphase=4;btimer=0;bdefended=1;hudLayoutDirty=1;}

u16 waterAllowed103(u16 k){if(stage!=2)return 0;if(section)return 0;if(k==2)return 1;if(k==7)return 1;if(k==5)return 1;return 0;}

/* Mode2 gives terrain<rear sprites<boxes<front sprites<UI without changing art.
   BG3 is not displayed. Its two offset-control rows are fixed to zero. */
void fieldLayers103(void){dmaCopyVram(&offsetZero103,0x7400,2048);bgSetMapPtr(2,0x7400,SC_32x32);bgSetScroll(2,0,0);setMode(BG_MODE2,0);bgSetDisable(2);REG_TM=0x13;}
