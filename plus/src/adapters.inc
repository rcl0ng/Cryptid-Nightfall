/* Native hardware adapters. Mechanics remain in the preserved source. */
void main(void){}
void inputs(void){
 gun=1;gunstart=0;
 for(u16 p=0;p<2;p++){
  pad[p]=native_pad[p];pressed[p]=pad[p]&~prevpad[p];prevpad[p]=pad[p];
  ax[p]=native_x[p];ay[p]=native_y[p];off[p]=native_off[p];fire[p]=0;
  mgHeld088[p]=(pad[p]&KEY_A)&&!off[p];mgPull088[p]=(pressed[p]&KEY_A)&&!off[p];
  if(mgPull088[p]){fire[p]=1;dialogPress097[p]++;}
  if((weapon[p]==2||weapon[p]==4)&&mgHeld088[p]&&state==PLAY)fire[p]=1;
  if((pad[p]&KEY_B)||((pressed[p]&KEY_A)&&off[p]))fire[p]=2;
  if(pressed[p]&KEY_START)gunstart|=1;
  if(reloadUntil[p]&&(s16)(reloadUntil[p]-videoFrames)>0&&fire[p]==1)fire[p]=0;
 }
 if(players==1&&state==PLAY&&((pressed[1]&KEY_START)||fire[1]==1)){join097();fire[1]=0;if(!(pressed[0]&KEY_START))gunstart=0;}
 if(tick<30){fire[0]=fire[1]=gunstart=pressed[0]=pressed[1]=0;}
}
void song(u16 n){u16 actual=n==8&&state!=ENDING&&state!=CREDITS?13:n;if(track==actual)return;track=actual;native_music_start(actual);}
void sound(u16 kind){if(!sfxOn)return;if(kind>16)kind=3;lastSound=kind;soundCounts[kind]++;soundQueued++;native_effect(kind,kind==9?1:kind==1?0:actingPlayer<2?actingPlayer:0);}
void spcBurst088(u16 p,u16 count){}
void mgBulletSound088(void){sound(5);}
void mgStep088(u16 p){mgStepReference088(p);}
u16 shotBegin088(u16 p){return shotBeginReference088(p);}
void statsStore108(void){stats108.magic=0x584e;stats108.version=1;stats108.check=statsChecksum108();memcpy(native_sram+512,&stats108,sizeof(stats108));native_save_flush();}
/* Damage starts the input delay; repeated drawing must never extend it. */
void drawContinues(void){for(u16 p=0;p<players;p++)continueDrawn[p]=continueWait[p]?1:(players==2&&retired[p]&&!hp[p]?2:0);}
void handleContinues(void){for(u16 p=0;p<players;p++)if(continueWait[p]){u16 key=fire[p]==2,edge=(pressed[p]&KEY_B)||(key&&(pressed[p]&KEY_A));continueReloadDown[p]=key;fire[p]=0;if(edge&&(s16)(videoFrames-continueReady[p])>=0){continueWait[p]=0;pending[p]=queuedShot[p]=0;hp[p]=maxHP;weapon[p]=rounds[p]=0;ammo[p]=12;reloadUntil[p]=cool[p]=0;inv[p]=120;continueReloadDown[p]=0;textdirty=1;}}}
u32 usageChecksumPlus(void){u32 h=2166136261u;u8 *p=(u8 *)&cn_usage;for(unsigned i=0;i<offsetof(CNUsage,check);i++)h=(h^p[i])*16777619u;return h;}
void usageStorePlus(void){cn_usage.magic=0x53554e43;cn_usage.version=1;cn_usage.check=usageChecksumPlus();memcpy(native_sram+640,&cn_usage,sizeof(cn_usage));native_save_flush();}
void readSave(void){readSaveOriginalPlus();memcpy(&cn_usage,native_sram+640,sizeof(cn_usage));if(cn_usage.magic!=0x53554e43||cn_usage.version!=1||cn_usage.check!=usageChecksumPlus())memset(&cn_usage,0,sizeof(cn_usage));}
void scene(u16 s){
 native_scene=s;worldVersion105++;sceneGeneration104++;scenePending104=0;
 overlayReset106();resetPose098();mgCancel088(0);mgCancel088(1);
 waterDraw087=waterPhase087=waterClock087=0;waterLast087=65535;
 rocketAge062[0]=rocketAge062[1]=99;giantSlot=99;growFrame=99;
 chaseActive=0;actorPending=actorJobReady=largePending=framePending=columnPending=scrollPending=0;
 frameShown=bossVisiblePose063=NO_FRAME;bossDrawReady063=0;
 arenaBoss102=sweepActive102=sweepList102=0;
 memset(coverMap,0,sizeof(coverMap));memset(cn_barrel_used,0,sizeof(cn_barrel_used));memset(cn_barrel_born,0,sizeof(cn_barrel_born));memset(cn_menu_labels,0,sizeof(cn_menu_labels));cn_menu_count=0;coverStamp=999;hideAll();clearText();
}
void screenOn104(void){}
void sceneCommit104(void){}
void bossDMA(void){}
void prepareActor(void){}
void hideAll(void){memset(oamMemory,0,sizeof(oamMemory));}
void frameBegin085(void){memset(barSeen,0,sizeof(barSeen));}
void frameEnd085(void){}
void frameReset085(void){}
void restoreOrder100(void){}
void sortBodies100(void){}
void limitSprites(void){}
void fieldLayers103(void){}
void arenaSetup102(void){cn_boss_walk_tick=65535;cn_boss_stride=0;cn_ufo_visible_x=-100;cn_ufo_visible_frame=0;memset(cn_damage_kind,0,sizeof(cn_damage_kind));memset(cn_damage_frame,0,sizeof(cn_damage_frame));cn_boss_badge[stage]=0;arenaBoss102=boss?1:0;cn_desperation_active=0;cn_desperation_used[stage]=0;if(stage==6)cn_desperation_used[7]=0;}
void arenaHudBuild102(void){}
u16 arenaRoadVblank102(void){return 0;}
void roadSetup(void){forestSeen096=0;signCount096=0;signSeen096[0]=signSeen096[1]=0;entrancePending096=0;entranceShown096=NO_FRAME;roadY=0;roadX=384;roadFrames=0;roadCurveOffset=0;roadBend=0;chaseActive=1;native_scene=levelScene();}
void roadTick092(void){if(roadStopped||paused)return;roadY=(roadY-4)&1023;roadFrames++;if(!arenaBoss102&&!(roadFrames&15)){u16 i=(roadFrames>>4)&63;roadBend=((s8 *)&roadBends086)[i];roadCurveOffset=((u16 *)&roadOffsets092)[i];}}
void roadCommit(void){}
void roadRewardsLoad(void){}
void drawRoadside(void){}
void drawCover(void){}
void drawPools101(void){if(stage==2&&!section&&!boss)for(u16 i=0;i<4;i++)if(poolAge101[i]<180)poolAge101[i]+=logicStep;}
void drawFeedback(void){}
void drawHudWeapon(u16 p){}
void drawCharge(void){}
void drawFireball(u16 i){}
void drawBurst(u16 i){}
void drawWreck096(void){}
void smoke097(void){}
void smolder098(void){}
void bossHitFlash(void){bossFlash=8;}
void flashPublish097(void){}
void badgeLoad108(void){}
void waterVblank087(void){}
void waterWave087(u16 i){}
void drawActor(u16 i){
 Enemy *e=&foes[i];u16 idx=e->kind*32+(e->size==40?0:16)+e->pose;
 if(actorShown[i]!=idx){actorShown[i]=idx;actorVisible098[i]=idx;actorVisibleSince098[i]=videoFrames;}
 actorRendered062[i]=cn_actor_visible(i);actorDraw098[i]=actorRendered062[i];actorDrawFrame098[i]=idx;
}
void drawGiant(u16 i){drawActor(i);}
void setBossFrame(u16 f){
 u16 k=stage==6&&vesperForm?7:stage,key=k*64+f;
 if(state==TRANSFORM&&transformPage==1&&!morphDone)key=512+morphPose;
 if(frameShown!=key){frameShown=key;bossVisiblePose063=key;bossVisibleSince063=videoFrames;}
 framePending=0;bossDrawReady063=1;
}
void drawBoss(void){
 u16 f;if(state==FAKEOUT||state==BOSSDEATH)f=deathFrame098;
 else if(state==TRANSFORM)f=morphDone?0:31;
 else if(targetState097)f=targetPose100;
 else if(bphase==2||bphase==3)f=castPose100;
 else if(bphase==4)f=38+(btimer>=12);else f=idlePose098();
 setBossFrame(f);bossFrameSize=128;
}
void publish098(void){
 targetReady097=targetState097==1&&targetDraw097&&bossVisiblePose063!=NO_FRAME&&bossVisiblePose063%64==32;
 if(targetReady097)targetFramesVisible098++;
 badgeReady107=badgeActive106<3&&badgeMapShown106;
}
void targetMarkers103(void){cn_target_layout();targetDraw097=1;}
u16 targetUIVblank103(void){return 0;}
void sweepRequest102(u16 f){sweepLoaded102=f;sweepUpload102=0;}


u16 sweepVblank102(u16 busy){return 0;}


u16 moveEnemyFast085(u16 i){return 0;}
u16 enemyMaxHP(u16 k){return k==14?2+difficulty:enemyMaxHPReference105(k);}
u16 flying(u16 k){return flyingReference105(k);}
u16 floorDepth103(u16 i){u16 span=7*8,q=lungeAge[i]>span?span:lungeAge[i];return giantSlot==i?pathBase[i]+(220-pathBase[i])*q/span:pathBase[i];}
u16 actorDepth101(u16 i){return actorDepthReference105(i);}
u16 depthPriority(u16 i){return 2;}
u16 occluded(u16 i,s16 x,s16 y){return cn_world_occluded(i,x,y);}
u16 coverPixel(u16 i,s16 x,s16 y){if(finalBoxArea106())return 0;s16 left=coverWX[i]-(s16)camera;return x>=left&&x<left+32&&y>=coverY[i]-24&&y<coverY[i];}
u16 pickupDistance087(u16 p,u16 kind,u16 i){return pickupDistanceReference087(p,kind,i);}
u16 lootHit085(u16 p){for(u16 i=0;i<4;i++)if(lootActive096[i]&&lootAge096[i]>=24){s16 dx=ax[p]-(lootWX096[i]-camera),dy=ay[p]-(lootY096[i]+(lootAge096[i]<60?lootAge096[i]/5:12));if(abs(dx)<13&&abs(dy)<13)return i+1;}return 0;}
u16 enemyCandidates087(u16 p){return 15;}
u16 boltHit085(u16 p){for(u16 i=0;i<6;i++)if(bolts[i].active&&!boltDelay[i]){int dx=cn_x(ax[p]-bolts[i].x-16),dy=cn_y(ay[p]-bolts[i].y-16),r=cn_projectile_radius(i);if(dx*dx+dy*dy<r*r)return i+1;}return 0;}

void itemPositionNative106(u16 kind,u16 i){
 static const s16 badgeX[7][3]={{144,90,382},{164,110,394},{152,96,376},{174,104,402},{148,88,388},{144,96,388},{162,112,396}};
 static const s16 badgeY[7][3]={{114,110,122},{118,116,126},{112,108,120},{116,112,122},{120,114,126},{114,110,122},{118,112,124}};
 if(chaseActive&&!kind){u16 old=i==0?0:i==1?72:184,start=i==0?12:i==1?24:152,actual=camera;if(actual<start||actual-start>64){itemSize=0;return;}camera=old+actual-start;itemPositionReference085(kind,i);camera=actual;return;}
 if(chaseActive&&kind){
 static const u16 starts[2][8]={{8,36,64,95,126,158,190,218},{16,48,82,116,146,178,208,232}};
 u16 start=starts[section][i],actual=camera;if(actual<start||actual-start>64){itemSize=0;return;}camera=i*28+actual-start;itemPositionReference085(kind,i);itemSize=itemSize085[actual-start];camera=actual;return;
 }
 itemPositionReference085(kind,i);if(!kind){s16 wx=i==2?90:i==1?70+(stage%3)*5:badgeX[stage][i];itemX=wx-(s16)camera;itemY=badgeY[stage][i];if(i==2&&camera<152)itemSize=0;}
}
void itemPosition(u16 kind,u16 i){itemPositionNative106(kind,i);if(itemSize){if(itemY+(itemSize<24?24:32)>192)itemY=192-(itemSize<24?24:32);if(itemY<HUD_BOTTOM)itemY=HUD_BOTTOM;}}
void eraseBars(void){memset(barSeen,0,sizeof(barSeen));}
void finishBars(void){}
void healthBar(u16 i,s16 x,s16 y,u16 w,u16 value,u16 maximum){if(i<5){barSeen[i]=1;barValue082[i]=value;barMaximum082[i]=maximum;barX[i]=x;barY[i]=y;barW[i]=w;}}
void deleteBar(u16 i){if(i<5)barSeen[i]=0;}
void text062(u16 x,u16 y,char *t,u16 width){textReference085(x,y,t,width);}
void putMap(u16 x,u16 y,u16 n){if(x<32&&y<28)((u16 *)native_textmap)[y*32+x]=n;}
void mappedEx(u16 id,u8 size,u8 show){}
void mappedVisible(u16 id,u8 show){}
void setObject(u16 id,s16 x,s16 y,u16 priority,u16 hflip,u16 vflip,u16 tile,u16 pal){}
void actorQuad082(u16 i,s16 x,s16 y,u16 flip,u16 priority){}
void bossBody085(s16 x,s16 y,u16 buffer){}
void tag(u16 x,u16 y,u16 kind,u16 visible){}
void hudAmmoDraw088(u16 p,u16 value){}
void popupDraw107(void){}
void popupVblank107(void){}
void flameVblank107(void){}
void flameDraw107(u16 i){}
void packScore107(u16 p){}
void prepareFloor103(void){}
void sortBodiesNative103(void){}
void beamShadowLatch087(void){}
void beamShadowDraw087(void){}
void beamOamCommit087(void){}
void beamDraw097(void){beamDrawReference087();}
void roadSprite087(u16 id,s16 x,s16 y,u16 size,u16 tile){}
void waterWave063(u16 i){}
u16 bossBufferFree(u16 b){return 1;}
u16 growthBufferFree(u16 l,u16 b){return 1;}
u16 uploadActor64(u8 *s,u16 t,u8 *p,u16 d){return 0;}
u16 uploadTallChunk(u8 *s,u16 t,u8 *p,u16 d){return 0;}
void unpackEntry098(u8 *src){}
void unpackBoss096(u8 *s,u8 *d){}
void unpackGrowth100(u8 *s,u8 *d){}
void unpackSweep102(u8 *s,u8 *d){}
void badgeErase106(void){badgeMapShown106=0;}
void badgeDraw106(void){if(badgeActive106<3){if(boss){cn_badge_geometry(35,157);badgeMapShown106=badgeReady107=1;badgePublished106=12;return;}badgeRender107();cn_badge_prepare(badgeActive106);badgeMapShown106=1;badgePublished106=badgeTexture106;badgeReady107=1;}}
u16 badgeVblank106(void){return 0;}
void badgeRender106(void){}
void badgeTexture106_fn(void){}
void native_step(void){
 videoFrames++;native_frame++;logicStep=1;tick++;inputs();
 if(!paused)for(u16 p=0;p<2;p++)if(rocketAge062[p]<99){if(rocketAge062[p]<30)rocketAge062[p]++;else rocketAge062[p]=99;}frameBegin085();waterDraw087=0;targetDraw097=0;
 if(counterFlash096)counterFlash096--;if(bossFlash)bossFlash--;
 if(state==TITLE&&((pressed[0]|pressed[1])&KEY_SELECT))cn_board_open();
 if(state==MAIN_MENU_PLUS)cn_hub_step();else if(state==LEADERBOARD_PLUS)cn_board_step();else if(state==CASE_NAME_PLUS)cn_profile_name_step();else if(state==INITIALS108)initialsStep108();else if(state==GAMEOVER)gameOverStep();else if(state==FAKEOUT)fakeoutStep();else if(state==TRANSFORM)transformStep();
 else if(state==COMPLETE106)completeStep106();else if(state==ENDING)endingStep();else if(state==BOSSDEATH)bossDeath();else if(state==STORY||state==INTRO)story();
 else if(state==PLAY)combat();else if(state==REVEAL)reveal();else if(state==RESULTS||state==LOST)debrief();else menus();
 if(cn_desperation_active&&!targetState097&&!sweepActive102)cn_desperation_active=0;
 if(stage==5&&state==BOSSDEATH&&deathClock>=480)roadStopped=1;
 if(chaseActive&&!paused)roadTick092();advanceHud107();cursors();publish098();cn_board_update();
 if(growthFence)growthFence--;if(bossFence)bossFence--;
 scr_txt_dirty=0;scenePending104=0;columnPending=scrollPending=0;
}
u16 actorVisibility085(u16 i){u8 *b=enemyBounds062(i);actorBarY085=foes[i].y+b[1]-6;return foes[i].x+b[2]>=0&&foes[i].x+b[0]<256&&foes[i].y+b[3]>=HUD_BOTTOM&&foes[i].y+b[1]<198;}
void invalidateBoss103(void){frameShown=bossVisiblePose063=NO_FRAME;}
u16 worldDepth101(s16 x,s16 y,u16 w,u16 h,s16 ground){return 2;}
void applyBossDepth101(s16 ground){}
u16 gunSerial082(void){return 0;}
void formatScore106(u16 p){snprintf(hudScoreText106,sizeof(hudScoreText106),"%06u",scoreP[p]);}
u8 *recoilData103(u16 k){return NULL;}
u16 enemyHit(u16 i,s16 x,s16 y){if(foes[i].active!=1||(waterEntry[i]&&entryAge[i]<60)||actorShown[i]==NO_FRAME||occluded(i,x,y))return 0;return cn_enemy_hit(i,x,y);}

/* Plus chapter crate layouts, badge crates and reward admission. */
void setupSupplies088(void){
 setupSuppliesOriginalPlus();unsigned row=stage*2+section,seed=(row*13+cn_scenery_visit++*7)%29;
 cn_weapon_drop_at=3;cn_health_drop_due=0;cn_health_drops=0;
 for(unsigned i=0;i<8;i++){
  crate[i]=i==0?0:2;supplyType[i]=2;supplyReady[i]=supplyStarted097[i]=supplyAge097[i]=0;
  /* One early score cache; weapons/health now come from enemies. Its
   * world anchor leaves the panorama before the final approach. */
  supplyWX[i]=64+seed%18;
  supplyWY[i]=112+(row*17+i*29+seed)%62;cn_supply_start[i]=i*20;
  cn_barrel_world[i]=i==0?76+seed*3:300+i*27+seed;
  cn_barrel_floor[i]=118+(row*23+i*31+seed)%67;cn_barrel_start[i]=i*11;
 }
}
void resetBadge104(void){resetBadgeOriginalPlus();memset(cn_badge_crates,0,sizeof(cn_badge_crates));}
u16 badgeTouch104(u16 p,u16 i){
 if(boss||i==2||badgeCollected(i)||badgeOpen[i]==2)return 0;
 if(!cn_badge_crates[i]){cn_badge_crates[i]=1;if(shotActive108)shotTouched108=1;sound(7);if(i)return badgeTouchOriginalPlus(p,i);return 1;}
 return badgeTouchOriginalPlus(p,i);
}
u16 weaponWaitingPlus(void){
 u16 waiting=bossDropActive&&bossDropType==0&&cn_reward_context!=1;
 s16 oldx=itemX,oldy=itemY;u16 oldsize=itemSize,olddepth=itemDepth;
 for(u16 i=0;i<8&&!waiting;i++)if(crate[i]==1&&supplyType[i]==0&&supplyReady[i]){itemPosition(1,i);if(cn_supply_visible(i))waiting=1;}
 for(u16 i=0;i<4&&!waiting;i++)if(cn_reward_context!=2+i&&lootActive096[i]&&lootType096[i]==0)waiting=1;
 itemX=oldx;itemY=oldy;itemSize=oldsize;itemDepth=olddepth;return waiting;
}
u16 supplyChoice088(u16 t){
 if(!t){t=supplyChoiceOriginalPlus(t);if(t||weaponWaitingPlus())return 2;}
 if((t==1||t==3||t==4)&&stage<2)t=2;return t;
}
void grantSupply(u16 t,u16 p){
 t=supplyChoice088(t);
 if(t==1||t==3||t==4){u16 divisor=t==3?2:t==4?4:3,amount=(maxHP+divisor-1)/divisor;
  for(u16 j=0;j<players;j++)if(hp[j]&&!retired[j]){hp[j]+=amount;if(hp[j]>maxHP)hp[j]=maxHP;}
  actingPlayer=2;awardScore(100);actingPlayer=p;sound(7);textdirty=1;return;
 }
 if(t==2){actingPlayer=2;awardScore(100);actingPlayer=p;sound(7);return;}grantSupplyOriginalPlus(t,p);
}
void bossSupplyStep(void){bossDropActive=0;}
void dropLoot096(u16 i){
 lootKills096++;u16 health=healthNeededPlus(),pendingHealth=0,type=2,slot=4;
 for(unsigned j=0;j<4;j++)if(lootActive096[j]&&(lootType096[j]==1||lootType096[j]==3||lootType096[j]==4))pendingHealth=1;
 if(health&&!pendingHealth&&cn_health_drops<2&&clockn>=cn_health_drop_due){
  type=healthChoicePlus(1);
 }else if(lootKills096>=cn_weapon_drop_at&&!weaponWaitingPlus()&&supplyChoice088(0)==0)type=0;
 if(type==2)return;
 for(unsigned j=0;j<4;j++){unsigned n=(lootNext096+j)%4;if(!lootActive096[n]){slot=n;break;}}
 if(slot>=4)return;
 if(!type)cn_weapon_drop_at=lootKills096+5;
 else{cn_health_drops++;cn_health_drop_due=clockn+600;}
 lootNext096=(slot+1)%4;lootActive096[slot]=1;lootAge096[slot]=0;lootType096[slot]=type;lootStarted097[slot]=1;
 lootWX096[slot]=deathCenterX[i]+camera;lootY096[slot]=deathCenterY[i]<64?64:deathCenterY[i]>158?158:deathCenterY[i];cn_loot_spawn(slot,i);
}

void menus(void){if(state==FILEMENU){cn_file_step();return;}if(state==SETUP){cn_setup_step();return;}u16 before=state;if((pressed[0]|pressed[1])&KEY_B){if(state==CREDITS)enter(TITLE);else if(state==SETUP)enter(SPLASH);else if(state==FILEMENU)enter(MAIN_MENU_PLUS);else if(state==OPTIONS)enter(cn_audio_return);else if(state==CHAPTERS||state==DELETEFILE)enter(FILEMENU);else if(state==SPLASH)enter(MAIN_MENU_PLUS);return;}u16 oldgun=gun;gun=0;fire[0]=fire[1]=0;if(state==SPLASH){cn_profiles_step();return;}u16 oldpress=pressed[0];pressed[0]|=pressed[1];menusOriginalPlus();pressed[0]=oldpress;gun=oldgun;if(before==CREDITS&&state==FILEMENU)enter(TITLE);if(before==TITLE&&state==SPLASH)enter(MAIN_MENU_PLUS);if(before==FILEMENU&&state==SPLASH)enter(MAIN_MENU_PLUS);if(before==FILEMENU&&state==OPTIONS)cn_audio_return=FILEMENU;if(before==OPTIONS&&state==FILEMENU&&cn_audio_return==MAIN_MENU_PLUS)enter(MAIN_MENU_PLUS);if(before==CHAPTERS&&(state==STORY||state==INTRO||state==PLAY)){creditMode106=0;}if(before==DELETEFILE&&state==SPLASH&&!save.created[slot])cn_profiles_delete_active();}

/* These clocks replace upload fences: authored art is already resident. */

void sweepDraw102(void){targetPose100=32;drawBoss();sweepList102=0;sweepDrawReady102=1;}
void sweepStep102(void){
 if(sweepActive102==1){cn_sweep_elapsed=0;cn_ufo_visible_x=-100;cn_ufo_visible_frame=0;sweepActive102=2;sweepDisplay102=sweepShown102=0;}
 cn_sweep_elapsed++;sweepDisplay102=sweepShown102=cn_sweep_elapsed/4>23?23:cn_sweep_elapsed/4;sweepSince102=videoFrames-cn_sweep_elapsed%4;
 for(u16 p=0;p<players;p++){u16 hitframe=players==1?13:p?16:11;int reached=stage==5?((u16)(videoFrames-cn_ufo_visible_frame)<=2&&cn_ufo_visible_frame&&cn_ufo_visible_x>=cn_x(players==1?128:p?192:64)):sweepShown102>=hitframe;if(reached&&!(targetHitMask097&(1<<p))){targetHitMask097|=1<<p;damagePlayer(p,4+targetTier104);}}
 if(cn_sweep_elapsed>=100){sweepActive102=sweepList102=targetState097=0;bphase=4;btimer=0;counterFlash096=0;centered(5,"                                ");hudLayoutDirty=1;drawBoss();return;}
 sweepDraw102();
}
void entranceStep096(void){entrancePending096=0;entranceShown096=deathClock>=600?6:deathClock<240?0:(deathClock-240)*6/360;}
u16 bossBody063(s16 x,s16 y){return cn_boss_hit(x,y);}



void requestGrowth(u16 f){if(giantSlot>=4||growFrame==f)return;growFrame=largeShown=growWanted=f>7?7:f;largePending=largeChunk=0;largeReadyFrame=videoFrames;}

u16 hitPickup(u16 p){return boss?cn_boss_badge_hit(p):cn_pickup_hit(p);}
void launchEnemy062(u16 i){cn_launch_enemy(i);}

/* One deliberate, low-damage late-fight display challenge per boss/form. */
void damagePlayer(u16 p,u16 heavy){u16 amount;if(p>=players||!hp[p]||inv[p]||retired[p]||respawnTimer[p])return;if(heavy==3){if(targetHitMask097&(1<<p))return;targetHitMask097|=1<<p;heavy=2;}amount=(cn_desperation_active&&sweepActive102)?1:heavy>=4?(maxHP*(heavy-3)+5)/10:heavy==2?maxHP/4:heavy?(difficulty==0?4:5):(difficulty==0?2:3);cn_damage_kind[p]=0;if(stage==5&&boss){if(sweepActive102)cn_damage_kind[p]=2;else for(unsigned i=0;i<6;i++)if(bolts[i].active&&boltRing[i]&&bolts[i].target==p&&bolts[i].age>=PROJECTILE_TIME)cn_damage_kind[p]=1;}cn_damage_frame[p]=videoFrames;hitDamage=amount;hp[p]=hp[p]>amount?hp[p]-amount:0;damageUntil[p]=videoFrames+(chaseActive?90:60);inv[p]=difficulty==0?95:difficulty==1?65:45;sound(p?9:1);textdirty=1;if(!hp[p]){weapon[p]=0;rounds[p]=0;ammo[p]=12;if(cheat){respawnTimer[p]=60;trainerRefills++;}else if(credits){credits--;spentCredits++;if(stage<7&&cn_usage.credits[slot][stage][p]!=UINT32_MAX)cn_usage.credits[slot][stage][p]++;usageStorePlus();gateCredits097();continueWait[p]=1;continueReady[p]=videoFrames+60;continueReloadDown[p]=fire[p]==2;}else retired[p]=1;}}
void bossStep(void){
 u16 k=stage==6&&vesperForm?7:stage;cn_boss_badge_step();
 if(badgeActive106>=3&&cn_boss_badge[stage]!=4&&!cn_desperation_used[k]&&bossHP&&bossHP<=bossMaxHP/5&&!targetState097&&!sweepActive102){
  cn_desperation_used[k]=1;cn_desperation_active=1;targetBegin097();targetLimit097=18;targetClock097=0;targetMax104=8;for(u16 i=0;i<targetCount097;i++)targetHP097[i]=8;targetStep097();return;
 }
 if(cn_boss_walk_tick==65535)cn_boss_walk_tick=cn_clamp_logical(bx-64,0,120)*3;
 s16 oldx=bx,oldy=by;u16 oldphase=bphase,oldtarget=targetState097;
 u16 keepCycle=targetLastCycle097,keepEarly=sweepEarlyDone102,hold=badgeActive106==2;
 if(hold){targetLastCycle097=bcycle;sweepEarlyDone102=1;}
 if((bphase==1||bphase==4)&&videoFrames%(difficulty==0?4:stage<3?3:2)==0)btimer++;
 bossStepOriginalPlus();
 if(hold){targetLastCycle097=keepCycle;sweepEarlyDone102=keepEarly;}
 if(!oldtarget&&!targetState097&&oldphase==1&&bphase==1&&state==PLAY){
  cn_boss_walk_tick=(cn_boss_walk_tick+1)%720;u16 t=cn_boss_walk_tick;bx=64+(t<360?t:720-t)/3;
  cn_boss_stride=(cn_boss_stride+512)&65535;
 }else{bx=oldx;by=oldy;}
 by=stage==5?64:132;
}
void targetStep097(void){s16 x=bx,y=by;targetStepOriginalPlus();bx=x;by=y;}
u16 poseReady098(u16 key,u16 hold){
 if(state==PLAY&&boss&&key>=8&&key<16&&hold<8)hold=8;
 if(key>=40&&key<=42&&hold<10)hold=10;
 return bossVisiblePose063!=NO_FRAME&&bossVisiblePose063%64==key&&!poseLength098&&(u16)(videoFrames-bossVisibleSince063)>=hold;
}
void targetSuccess103(void){u16 base=bossHealthOriginalPlus(stage==6&&vesperForm);targetJob103=0;targetState097=5;targetDraw097=targetReady097=0;targetPose100=40;recoilBonus103=cn_desperation_active?(base+31)/32:(base*(targetTier104+1)+15)/16;damagePoints106(actingPlayer,bossHP,recoilBonus103,bx,by-30);bossHP=bossHP>recoilBonus103?bossHP-recoilBonus103:0;recoilAwards103++;bossFlash=8;counterFlash096=30;sound(3);}

u16 attackVisible062(u16 i){return cn_attack_visible(i);}
void rocketImpact062(u16 p){cn_blast(p,0);}
void buckshotImpact099(u16 p){cn_blast(p,1);}
void damagePoints106(u16 p,u16 life,u16 damage,s16 x,s16 y){if(damage>life)damage=life;if(damage&&p<players)points106(p,damage*25,ax[p],ay[p]);}

s16 handX096(u16 h){return cn_boss_hand(h,0);}
s16 handY096(u16 h){return cn_boss_hand(h,1);}

void killEnemy(u16 i){killEnemyOriginalPlus(i);cn_death_anchor(i);}
u16 lootHit085(u16 p){return cn_loot_pickup(p);}

void startBossDeath(void){cn_melt_capture();startBossDeathOriginalPlus();}

void label(u16 n,u16 count,char *t){if(n<8){cn_menu_count=count;snprintf(cn_menu_labels[n],sizeof(cn_menu_labels[n]),"%s",t);}}
u16 ui(u16 count,u16 row,u16 step){sceneclock++;if(sceneclock<20||!count)return 0;u16 p=pressed[0]|pressed[1],a=0;if(p&KEY_UP)menuline=(menuline+count-1)%count;if(p&KEY_DOWN)menuline=(menuline+1)%count;if(p&KEY_LEFT)a=2;if(p&KEY_RIGHT)a=3;if(p&(KEY_A|KEY_START))a=1;if(p&(KEY_UP|KEY_DOWN|KEY_LEFT|KEY_RIGHT|KEY_A|KEY_START))textdirty=1;return a;}
void enter(u16 next){enterOriginalPlus(next);textdirty=1;if(next==MAIN_MENU_PLUS||next==TITLE||next==SPLASH||next==FILEMENU||next==SETUP||next==CHAPTERS||next==OPTIONS){song(12);}if(next==ENDING||next==CREDITS)song(8);}
void initialsStep108(void){
 if((s16)(videoFrames-initialsSince108)<0){cn_initial_key=0;return;}u16 p=initialsPlayer108,keys=pressed[p],oldax=ax[p],olday=ay[p];
 if(keys&KEY_LEFT)cn_initial_key=(cn_initial_key+28)%29;if(keys&KEY_RIGHT)cn_initial_key=(cn_initial_key+1)%29;if(keys&KEY_UP){u16 row=(cn_initial_key/6+4)%5;cn_initial_key=row*6+cn_initial_key%6;if(cn_initial_key>28)cn_initial_key=28;}if(keys&KEY_DOWN){u16 row=(cn_initial_key/6+1)%5;cn_initial_key=row*6+cn_initial_key%6;if(cn_initial_key>28)cn_initial_key=28;}
 fire[p]=keys&KEY_B?2:keys&(KEY_A|KEY_START)?1:0;
 if(keys&KEY_START)cn_initial_key=28;
 ax[p]=8+(cn_initial_key%6)*40+20;ay[p]=64+(cn_initial_key/6)*24+12;
 initialsStepOriginalPlus();ax[p]=oldax;ay[p]=olday;fire[p]=0;
}
void spawnEnemy(u16 i){
 spawnEnemyOriginalPlus(i);Enemy *e=foes+i;static const u16 first[3][7]={{80,72,64,56,48,44,40},{60,54,48,40,30,28,26},{48,42,36,30,22,20,18}};if(attackAt[i]>first[difficulty][stage])attackAt[i]=first[difficulty][stage];cn_actor_remainder[i]=0;cn_actor_turn[i]=0;cn_walk_phase[i]=cn_walk_clock[i]=0;
 if(waterEntry[i])e->dir=((wave-1)&1)?-1:1;
 if(waterEntry[i]&&!cn_water_spawn_safe(i)){waterEntry[i]=0;poolAge101[i]=999;}
 if(!chaseActive&&!waterEntry[i]){e->dir=players==2?(((wave-1)&1)?-1:1):e->dir;e->wx=camera/2+(e->dir<0?484:-100);e->x=e->wx-camera-32;}
 cn_actor_facing[i]=e->dir;cn_actor_last_x[i]=e->wx-camera;
 if(e->kind==8)guardNext108[i]=clockn+55;
 if(players==2&&(wave&1))nextSpawn=clockn+8;
}
void encounterStep(u16 alive){
 u16 before=wave;encounterStepOriginalPlus(alive);
 if(players==2&&!boss&&wave>before&&(wave&1)&&wave<sectionQuota){for(u16 i=0;i<nativeEnemyCapPlus();i++)if(!foes[i].active){spawnEnemy(i);sectorSpawns++;break;}}
}
void guardStep108(u16 i){Enemy *e=foes+i;if(stage<4||e->kind!=8||e->active!=1||giantSlot==i||attackSent[i]||!actorRendered062[i])return;
 if(guardUntil108[i]){if((s16)(guardUntil108[i]-videoFrames)<=0){guardUntil108[i]=0;guardNext108[i]=clockn+180;return;}}
 else{if(clockn<guardNext108[i]||visibleAge062[i]<40)return;guardDir108[i]=e->wx-camera/2<192?1:-1;guardUntil108[i]=videoFrames+32;}
 e->wx=cn_clamp_logical(e->wx+guardDir108[i]*2,camera/2+40,camera/2+344);e->x=e->wx-camera-32;cn_actor_facing[i]=guardDir108[i];depthValid105[i]=occlusionValid105[i]=0;
}
s16 cn_clamp_logical(s16 n,s16 lo,s16 hi){return n<lo?lo:n>hi?hi:n;}


void debrief(void){
 if(state==RESULTS){
  cn_menu_count=0;
  if(stage==6){enter(CREDITS);return;}
  u16 missing=((1<<players)-1)&~stats108.ready[slot];
  if(missing){initialsOpen108(missing,0,RESULTS);return;}
  sceneclock++;
  if(sceneclock>=20&&((pressed[0]|pressed[1])&KEY_A)){stage++;section=0;advanceRun=1;startChapter(0);}
  return;
 }
 u16 ready=!(((1<<players)-1)&~stats108.ready[slot]),ch=stage;
 debriefOriginalPlus();
 if(ready&&state!=LOST&&state!=FILEMENU&&ch<7){if(cn_usage.continues[slot][ch]!=UINT32_MAX)cn_usage.continues[slot][ch]++;usageStorePlus();}
}

u16 creditValue106(u16 fallback){if(creditMode106==1)return creditAllowance();if(creditMode106==2)return players*2;if(save.creditValid106[slot])return save.creditBalance106[slot];return fallback;}

void cn_setup_step(void){
 if((pressed[0]|pressed[1])&KEY_B){enter(MAIN_MENU_PLUS);return;}
 if(textdirty){label(0,4,(char *)diffs[difficulty]);label(1,4,cheat?"TRAINER: ON":"TRAINER: OFF");label(2,4,players==2?"PLAYERS: 2 (CO-OP)":"PLAYERS: 1 (SOLO)");label(3,4,"CREATE FILE");textdirty=0;}
 u16 action=ui(4,0,0);if(!action)return;
 if(menuline==0)difficulty=(difficulty+(action==2?2:1))%3;
 else if(menuline==1)cheat^=1;else if(menuline==2)players=3-players;
 else if(action==1&&menuline==3){save.created[slot]=1;save.diff[slot]=difficulty;save.cheat[slot]=cheat;writeSave();enter(FILEMENU);return;}
 textdirty=1;
}

void cn_file_step(void){
 if((pressed[0]|pressed[1])&(KEY_B|KEY_SELECT)){enter(MAIN_MENU_PLUS);return;}
 if(textdirty){label(0,4,"CONTINUE");label(1,4,players==2?"PLAYERS: 2 (CO-OP)":"PLAYERS: 1 (SOLO)");label(2,4,"CHAPTERS");label(3,4,"DELETE FILE");textdirty=0;}
 u16 action=ui(4,0,0);if(!action)return;
 if(menuline==1){players=3-players;native_save_flush();textdirty=1;return;}if(action!=1)return;
 if(menuline==0){replayRun=0;runOrigin104=0;stage=save.next[slot];creditMode106=0;score=0;startChapter(save.checkpoint[slot]?(save.checkpoint[slot]-1)%2:0);}
 else if(menuline==2)enter(CHAPTERS);else if(menuline==3)enter(DELETEFILE);
}

/* Original attack pacing runs in its logical viewport; field travel remains in painted-world coordinates. */
void moveEnemy(u16 i){
 Enemy *e=foes+i;s16 before=e->wx,oldFace=cn_actor_facing[i],fake=before;u16 oldAttack=attackSent[i];
 if(!chaseActive){fake=camera+(s16)((before*5-(s16)camera*5/2)*2/15);e->wx=fake;}
 moveEnemyOriginalPlus(i);
 if(!chaseActive){
  s16 delta=e->wx-fake;int divisor=flying(e->kind)?2:600;
  int factor=flying(e->kind)?3:cn_enemy_stride(i)*135/85;
  int n=delta*factor+cn_actor_remainder[i];e->wx=before+n/divisor;cn_actor_remainder[i]=n%divisor;
  if(!attackSent[i]&&e->wx!=before)cn_actor_facing[i]=e->wx>before?1:-1;
 }else{s16 x=e->wx-camera;if(e->pose<8&&x!=cn_actor_last_x[i])cn_actor_facing[i]=x>cn_actor_last_x[i]?1:-1;cn_actor_last_x[i]=x;}
 cn_actor_moving[i]=e->active==1&&giantSlot!=i&&e->age<attackAt[i]&&!attackSent[i]&&(!waterEntry[i]||entryAge[i]>=60)&&!entryActive098[i];
 if(cn_actor_moving[i]){
  unsigned hold=flying(e->kind)?4:difficulty==0?5:4,cycle=16*hold;
  if(oldAttack)cn_walk_clock[i]=0;
  cn_walk_clock[i]=(cn_walk_clock[i]+1)%cycle;
  if(!cn_walk_clock[i]){walkLoops098[i]++;completedWalks098++;}
  cn_walk_phase[i]=cn_walk_clock[i]*65536/cycle;
  e->pose=walkWanted097[i]=(cn_walk_phase[i]>>13)&7;
 }
 if(!cn_actor_facing[i])cn_actor_facing[i]=e->dir;
 if(flying(e->kind)&&e->pose<8&&oldFace&&oldFace!=cn_actor_facing[i])cn_actor_turn[i]=videoFrames+3;
}
u16 walkPose097(u16 i){return (cn_walk_phase[i]>>13)&7;}
void beginGiant(u16 i){beginGiantOriginalPlus(i);if(giantSlot==i)cn_lunge_capture(i);}
void launch(s16 x,s16 y,u16 fromBoss){
 u16 previous=0;for(u16 i=0;i<6;i++)if(bolts[i].active)previous|=1<<i;
 launchOriginalPlus(x,y,fromBoss);
 /* Keep three distinct OG rings together as an overlapping volley in HD. */
 for(u16 i=0;i<6;i++)if(!(previous&(1<<i))&&bolts[i].active&&boltRing[i])boltDelay[i]=boltDelay[i]/16*6;
 if(fromBoss==1&&stage!=5&&!bossShotSent&&(stage||bossHP<=bossMaxHP/2)){u16 n=0;for(u16 i=0;i<6;i++)n+=bolts[i].active!=0;if(n<6)launchOriginalPlus(x+18,y,fromBoss);}
}

void spawnEntry098(u16 i){spawnEntryOriginalPlus(i);Enemy *e=foes+i;entryStyle098[i]=wave&1;entryFromX098[i]=entryStyle098[i]?336:-80;e->wx=camera+entryFromX098[i];e->ground=entryToY098[i];e->x=e->wx-camera-32;e->y=e->ground-64;e->dir=entryStyle098[i]?-1:1;}

u16 healthChoicePlus(u16 t){
 if(t!=1)return t;unsigned n=cn_health_serial++;u16 low=healthNeededPlus();
 return low<=15&&!(n%3)?3:n%3==2?1:4;
}

/* Chapter pressure is applied in all three modes, with the original rosters. */
u16 nativeEnemyCapPlus(void){return chaseActive||stage<3?2:3;}
u16 pressurePercentPlus(void){static const u16 p[7]={90,100,110,125,150,170,185};return p[stage%7];}
void initEncounter(void){initEncounterOriginalPlus();sectionQuota=(sectionQuota*pressurePercentPlus()+99)/100;travelQuota=sectionQuota*2/3;}
void join097(void){u16 before=players;joinOriginalPlus();if(before==1&&players==2){sectionQuota=(sectionQuota*pressurePercentPlus()+99)/100;travelQuota=sectionQuota*2/3;}}
u16 stageWait108(u16 n){static const u16 percent[7]={100,95,88,78,65,58,50};return (n*percent[stage%7]+99)/100;}
u16 attackPermit097(u16 i){u16 n=0,cap=stage<3?(difficulty==2?2:1):stage==3?(difficulty==0?1:difficulty==1?2:3):(difficulty==0?2:3);if(stage>=2&&!attackSent[i]&&(s16)(clockn-threatReady108)<0)return 0;for(u16 j=0;j<3;j++)if(j!=i&&foes[j].active==1&&foes[j].age>=attackAt[j])n++;return n<cap;}
u16 bossHealth063(u16 form){static const u16 scale[7]={135,140,150,165,180,195,210};return ((u32)bossHealthOriginalPlus(form)*scale[stage%7]+99)/100;}

/* v0.4 drops are earned from kills. No ordinary box or boss phase gifts. */
u16 healthNeededPlus(void){u16 low=101;if(stage<2)return 0;for(unsigned p=0;p<players;p++)if(hp[p]&&!retired[p]){u16 percent=(hp[p]*100+maxHP-1)/maxHP;if(percent<low)low=percent;}return low<=35?low:0;}
void drawLoot096(void){for(unsigned i=0;i<4;i++)if(lootActive096[i]){lootStarted097[i]=1;lootAge096[i]+=logicStep;if(lootAge096[i]>(difficulty==0?348:difficulty==1?240:186))lootActive096[i]=0;}}
/* Sweeps retain their damage/choreography, but badge shots, ammo and reloads run. */
void sweepCombat102(void){
 if((!gun&&(pressed[0]&KEY_START))||(gunstart&1)){paused^=1;textdirty=1;if(!paused)centered(12,"                                ");}
 if(paused){sweepDraw102();hud();centered(12,"PAUSED: START TO RESUME");return;}
 handleContinues();clockn+=logicStep;
 for(unsigned p=0;p<players;p++){
  if(inv[p])inv[p]--;if(damageUntil[p]&&(s16)(videoFrames-damageUntil[p])>=0)damageUntil[p]=0;
  if(reloadUntil[p]&&(s16)(videoFrames-reloadUntil[p])>=0){ammo[p]=12;reloadUntil[p]=cool[p]=0;textdirty=1;}
  if(cool[p])cool[p]--;mgStep088(p);if(fire[p]&&hp[p])shoot(p);
 }
 cn_boss_badge_step();sweepStep102();if(hp[0]||(players==2&&hp[1]))badgeStep104();badgeDraw106();
 resolveDeaths();hud();finishBars();drawFeedback();drawContinues();popupStep106();
}

u16 nativeWalkReadyPlus(u16 i){return walkLoops098[i]||walkWanted097[i]>=(difficulty==0?6:stage<3?3:2);}
