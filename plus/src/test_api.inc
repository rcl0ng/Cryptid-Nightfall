/* Compiled only into the QA core. Release binaries contain no fixture API. */
RETRO_API void cn_test_scene(unsigned n){enter(n);tick=120;}
RETRO_API void cn_test_resume(unsigned mode){creditMode106=mode;runActive=0;resumeSection=section;beginStage();}
RETRO_API void cn_test_gate(void){gateStore097();}
RETRO_API unsigned cn_test_credit_allowance(void){return creditAllowance();}
RETRO_API unsigned cn_test_ending_scene(void){return endingScene104();}
RETRO_API void cn_test_complete(unsigned next){completeBegin106(next);}
RETRO_API unsigned cn_test_hit(unsigned i,int x,int y){return cn_enemy_hit(i,x,y);}
RETRO_API void cn_test_enemy_ground(unsigned g){foes[0].ground=pathBase[0]=g;native_draw();}
RETRO_API void cn_test_area(unsigned scatter,int x,int y){ax[0]=x;ay[0]=y;cn_blast(0,scatter);}
RETRO_API void cn_test_flush(void){writeSave();cn_profiles_flush(1);}
RETRO_API void cn_test_camera(unsigned x){camera=cameraWanted=x;cameraNext=clockn+1000;}
RETRO_API unsigned cn_test_item(unsigned kind,unsigned index,unsigned f){
 if(kind<2){itemPosition(kind,index);switch(f){case 0:return (u32)(s32)itemX;case 1:return (u32)(s32)itemY;case 2:return itemSize;case 3:return kind?crate[index]:badgeOpen[index];case 4:return kind?supplyType[index]:cn_badge_crates[index];case 5:return kind?supplyReady[index]:badgeCollected(index);}}
 if(kind==2){switch(f){case 0:return targetX097[index];case 1:return targetY097[index];case 2:return targetHP097[index];case 3:return targetReady097;}}
 if(kind==3){switch(f){case 0:return badgeTargetX106[index];case 1:return badgeTargetY106[index];case 2:return badgeMask106;case 3:return badgeClock106;case 4:return badgeReady107;}}
 return 0;
}
RETRO_API void cn_test_badge(unsigned index){badgeTouch104(0,index);badgeDraw106();}
RETRO_API void cn_test_bonus(unsigned type,unsigned p){grantSupply(type,p);}
RETRO_API unsigned cn_test_choice(unsigned type){return supplyChoice088(type);}
RETRO_API unsigned cn_test_extra(unsigned id){switch(id){case 0:return cn_case_count;case 1:return cn_case_selected;case 2:return cn_case_key;case 3:return cn_board.count;case 4:return cn_sweep_elapsed;case 5:return ranged_attacks;case 6:return enemy_lunges;case 7:return roadFrames;case 8:return sectionQuota;case 9:return badgeMiss104;case 10:return targetHitMask097;case 11:return cn_case_id;case 12:return native_music;case 13:return morphStep;case 14:return targetRng104;case 15:return cn_case_dirty;case 16:return roadY;case 17:return finalBoxArea106();case 18:return cn_music_pos;case 19:return cn_desperation_active;case 20:return cn_desperation_used[stage==6&&vesperForm?7:stage];case 21:return attackCount103[0];case 22:return attackCount103[1];default:return 0;}}
RETRO_API void cn_test_action(unsigned op,unsigned value){
 switch(op){
 case 0:hp[0]=hp[1]=maxHP;inv[0]=inv[1]=120;break;
 case 1:for(int i=0;i<4;i++)if(foes[i].active==1)killEnemy(i);break;
 case 2:bossHP=0;startBossDeath();break;
 case 3:credits=value;creditStore106();break;
 case 4:cn_profile_new();break;
 case 5:snprintf(cn_case_draft,sizeof(cn_case_draft),"QA CASE %u",value);cn_profile_name_finish(0);break;
 case 6:players=value==2?2:1;save.created[0]=1;save.next[0]=stage;save.diff[0]=difficulty;writeSave();cn_profiles_flush(1);break;
 case 7:cn_profiles_scan();break;
 case 8:cn_profile_load(value);break;
 case 9:cn_profiles_delete_active();break;
 case 10:scoreP[0]=value;stats108.ready[slot]=3;memcpy(stats108.initials+slot*6,"AAABBB",6);state=GAMEOVER;cn_board_submitted=0;cn_board_update();break;
 case 11:targetState097=2;targetHitMask097=0;sweepStart102();break;
 case 12:for(int i=0;i<4;i++)foes[i].active=0;break;
 case 13:for(int i=0;i<8;i++){crate[i]=2;supplyReady[i]=0;}crate[0]=1;supplyType[0]=0;supplyWX[0]=camera+100;supplyWY[0]=110;supplyReady[0]=clockn+45;native_draw();break;
 case 14:hp[0]=hp[1]=10;break;
 case 15:section=1;finalCleared106=0;camera=256;finalBoxes106();break;
 case 16:save.badges[slot]=value&32767;save.badgesHi[slot]=value>>15;break;
 case 17:cheat=value==0;difficulty=value==1?0:value==4?2:1;endingKind=endingChoice104();state=ENDING;endingPage=0;endingShown=0;endingLast=videoFrames;textdirty=1;break;
 case 18:startTransform();break;
 case 19:transformPage=1;vesperForm=1;morphStep=morphHold=morphDone=0;break;
 case 20:clockn=value;break;case 21:credits=value;creditStore106();break;case 22:grantSupply(value,0);break;case 23:inv[0]=inv[1]=60000;break;case 24:bossHP=1;break;case 25:nextSpawn=value;break;case 26:hp[0]=hp[1]=maxHP;break;case 27:case 28:targetHP097[value%4]=0;break;case 29:cn_case_selected=value;break;case 30:targetState097=0;bossHP=0;startBossDeath();break;case 36:bossHP=bossMaxHP/5;break;case 32:inv[0]=inv[1]=0;break;case 31:for(unsigned i=0;i<4;i++)if(foes[i].active==1){actingPlayer=0;killEnemy(i);}break;
 }
}
RETRO_API int cn_test_body(unsigned index,unsigned field){NativeBody *b=index<4?cn_bodies+index:index>=8&&index<16?cn_supplies+index-8:index>=16&&index<19?cn_badges+index-16:index>=20&&index<24?cn_loot+index-20:&cn_boss_body;switch(field){case 0:return b->valid;case 1:return b->x;case 2:return b->y;case 3:return b->w;case 4:return b->h;case 5:return b->frame;default:return 0;}}

RETRO_API void cn_test_single_enemy(unsigned kind){memset(foes,0,sizeof(foes));Enemy *e=foes;e->active=1;e->kind=kind%18;e->hp=enemyMaxHP(e->kind);e->ground=pathBase[0]=170;e->wx=camera+128;e->x=96;e->y=106;e->size=56;e->dir=1;e->pose=0;e->age=0;waterEntry[0]=0;entryAge[0]=0;entryActive098[0]=0;guardUntil108[0]=0;cn_actor_facing[0]=1;cn_actor_turn[0]=cn_actor_remainder[0]=0;cn_walk_phase[0]=cn_walk_clock[0]=walkWanted097[0]=walkLoops098[0]=0;cn_actor_moving[0]=1;attackSent[0]=enemyAttackPose100[0]=0;walkSeen097[0]=NO_FRAME;cn_actor_last_x[0]=e->wx-camera;attackAt[0]=60000;actorShown[0]=NO_FRAME;drawActor(0);native_draw();}
RETRO_API void cn_test_initials(unsigned mask,unsigned next){stats108.ready[slot]&=~mask;memset(stats108.initials+slot*6,32,6);initialsOpen108(mask,0,next);tick=120;}
RETRO_API void cn_test_begin(void){beginStage();}
RETRO_API void cn_test_unlock(void){save.clear[slot]=127;writeSave();}
RETRO_API void cn_test_spawn(unsigned i){spawnEnemy(i%4);}
RETRO_API void cn_test_projectiles(unsigned bossFlag){memset(bolts,0,sizeof(bolts));launch(110,90,bossFlag);}
RETRO_API void cn_test_guard(void){guardNext108[0]=0;visibleAge062[0]=80;attackSent[0]=0;guardStep108(0);}
RETRO_API void cn_test_damage(unsigned p){inv[p]=0;damagePlayer(p,0);}
RETRO_API void cn_test_water(unsigned age){cn_test_single_enemy(2);waterEntry[0]=1;entryAge[0]=age;poolAge101[0]=age;poolWX101[0]=foes[0].wx;poolWY101[0]=pathBase[0];native_draw();}
RETRO_API unsigned cn_test_detail(unsigned kind,unsigned i){switch(kind){case 0:return cn_initial_key;case 1:return stats108.ready[slot];case 2:return guardUntil108[i];case 3:return boltRing[i];case 4:return bolts[i].active;case 5:return boltDelay[i];case 6:return cn_barrel_used[i];case 7:return cn_road_count;case 8:return cn_road_bodies[i].frame;case 9:return credits;case 10:return creditMode106;case 11:return cn_menu_count;case 12:return foes[i].dir<0;case 13:return cn_desperation_active;case 14:return cn_textures[0].reference_h;case 15:return cn_case_key;case 16:return stats108.initials[slot*6+i];default:return 0;}}
RETRO_API void cn_test_static_pose(unsigned f,unsigned age){frameShown=(stage==6&&vesperForm?7:stage)*64+f;bossVisiblePose063=frameShown;bossVisibleSince063=videoFrames-age;native_draw();}
RETRO_API int cn_test_barrel(unsigned i,unsigned f){NativeBody *b=cn_covers+i;switch(f){case 0:return b->valid;case 1:return b->x;case 2:return b->y;case 3:return b->w;case 4:return b->h;default:return 0;}}
RETRO_API unsigned cn_test_barrel_shot(int x,int y){ax[0]=x;ay[0]=y;return cn_barrel_hit(0);}
RETRO_API void cn_test_drop_near_barrel(unsigned i){cn_test_single_enemy(8);NativeBody *b=cn_covers+i;foes[0].wx=cn_barrel_world[i];foes[0].ground=pathBase[0]=cn_barrel_floor[i];native_draw();}
RETRO_API void cn_test_loss_menu(void){enter(LOST);tick=120;}
RETRO_API void cn_test_chapters(void){enter(CHAPTERS);tick=120;}
RETRO_API void cn_test_win_result(unsigned kind){endingKind=kind%5;state=RESULTS;stage=6;}
RETRO_API unsigned cn_test_credits_state(void){return CREDITS;}
RETRO_API void cn_test_lost_credit(unsigned p){hp[p]=1;inv[p]=0;damagePlayer(p,0);}
RETRO_API void cn_test_story(void){startDialogue(0);}

RETRO_API void cn_test_finish(void){finishChapter();}
RETRO_API const char *cn_test_case_text(void){return cn_case_draft;}
RETRO_API unsigned cn_test_case_setting(unsigned kind){return kind==0?cn_case_caps:kind==1?cn_case_default:cn_case_suggested;}
RETRO_API int cn_test_boss_position(unsigned axis){return axis?by:bx;}
RETRO_API void cn_test_result_stats(unsigned p,unsigned total,unsigned base,unsigned fired,unsigned hit){if(p>1)return;scoreP[p]=total;chapterBase[p]=base;chapterShots108[p]=fired;chapterHits108[p]=hit;}
RETRO_API unsigned cn_test_usage(unsigned kind,unsigned p){return kind?cn_usage.continues[slot][stage]:cn_usage.credits[slot][stage][p%2];}
RETRO_API int cn_test_feedback(unsigned p,unsigned kind){if(p>1)return -1;switch(kind){case 0:return continueWait[p];case 1:return (s16)(continueReady[p]-videoFrames);case 2:return continueDrawn[p];case 3:return retired[p];case 4:return damageUntil[p]&&(s16)(damageUntil[p]-videoFrames)>0;default:return 0;}}
RETRO_API unsigned cn_test_legacy_credit_text(void){unsigned n=0;for(unsigned row=0;row<28;row++){char line[33];for(unsigned x=0;x<32;x++){unsigned c=((u16 *)native_textmap)[row*32+x]&1023;line[x]=c<95?c+32:' ';}line[32]=0;if(strstr(line,"Lost A Credit")||strstr(line,"Press Reload"))n++;}return n;}
RETRO_API int cn_test_actor_v02(unsigned i,unsigned f){if(i>=4)return -1;switch(f){case 0:return cn_actor_facing[i];case 1:return cn_enemy_flip(i);case 2:return entryAge[i];case 3:return waterEntry[i];case 4:return cn_bodies[i].clip_y;case 5:return cn_lunge_x[i];case 6:return cn_lunge_floor[i];case 7:return guardDir108[i];case 8:return entryActive098[i];case 9:return foes[i].wx;case 10:return actorRendered062[i];default:return 0;}}
RETRO_API unsigned cn_test_badge_v02(unsigned f){return f==0?cn_boss_badge[stage]:f==1?badgeActive106:f==2?cn_badges[2].valid:badgeClock106;}
RETRO_API void cn_test_water_start(unsigned kind){cn_test_single_enemy(kind);waterEntry[0]=1;entryAge[0]=0;poolAge101[0]=0;poolWX101[0]=foes[0].wx;poolWY101[0]=pathBase[0];cn_actor_facing[0]=foes[0].dir=1;attackAt[0]=90;}
RETRO_API void cn_test_lunge_start(unsigned kind){cn_test_single_enemy(kind);cn_actor_facing[0]=foes[0].dir=1;native_draw();attackAt[0]=1;foes[0].age=32;foes[0].pose=enemyAttackPose100[0]=11;attackSent[0]=1;walkLoops098[0]=1;drawActor(0);beginGiant(0);}
RETRO_API void cn_test_badge_half(void){bossHP=bossMaxHP/2;targetState097=sweepActive102=0;sweepEarlyDone102=1;targetLastCycle097=60000;bphase=1;btimer=0;cn_boss_badge_step();native_draw();}

RETRO_API unsigned cn_test_scene_v02(unsigned kind){if(kind<3){startDialogue(kind);dialogShown=500;native_draw();}return cn_scene_artwork();}
RETRO_API unsigned cn_test_boss_badge_box(unsigned f){NativeBody *b=cn_badges+2;return f==0?b->x:f==1?b->y:f==2?b->w:b->h;}
RETRO_API void cn_test_v02_wardrobe(unsigned i,unsigned kind){cn_test_single_enemy(kind);foes[0].dir=cn_actor_facing[0]=i?1:-1;native_draw();}
RETRO_API unsigned cn_test_v02_info(unsigned f,unsigned i){switch(f){case 0:return maxHP;case 1:return native_effect_counter[i%24];case 2:return cn_health_serial;case 3:return giantSlot;case 4:return lungeAge[i%4];case 5:return attackSent[i%4];case 6:return targetState097;case 7:return waterAllowed103(i%18);default:return 0;}}
RETRO_API void cn_test_v02_motion(unsigned dir,unsigned kind){cn_test_single_enemy(kind);foes[0].wx=camera/2+192;foes[0].dir=cn_actor_facing[0]=dir?1:-1;foes[0].age=0;attackAt[0]=60000;native_draw();}
RETRO_API void cn_test_v02_step(void){moveEnemy(0);drawActor(0);native_draw();}
RETRO_API const char *cn_test_v02_texture(unsigned i){return i<4?cn_bodies[i].texture:cn_boss_body.texture;}

RETRO_API int cn_test_v02_ring(unsigned i,unsigned f){if(i>=6)return -1;return f==0?cn_x(bolts[i].x+16):f==1?cn_y(bolts[i].y+16):cn_projectile_radius(i);}

RETRO_API const char *cn_test_version(void){return CN_VERSION;}
RETRO_API int cn_test_v03(unsigned f,unsigned i){i%=4;switch(f){case 0:return cn_walk_phase[i];case 1:return cn_enemy_stride(i);case 2:return cn_boss_walk_tick;case 3:return cn_boss_stride;case 4:return cn_boss_center();case 5:return cn_ufo_visible_x;case 6:return cn_ufo_visible_frame;case 7:return cn_damage_kind[i%2];case 8:return cn_damage_frame[i%2];case 9:return bossHealthOriginalPlus(stage==6&&vesperForm);case 10:return nativeEnemyCapPlus();case 11:return pressurePercentPlus();case 12:return stageWait108(100);default:return 0;}}
RETRO_API void cn_test_half_v03(void){bossHP=bossMaxHP/2;cn_boss_badge_step();native_draw();}
RETRO_API u32 cn_test_texture_pixel(unsigned kind,unsigned extra,unsigned frame,unsigned x,unsigned y){char id[40];snprintf(id,sizeof(id),"enemy-%02u%s",kind,extra?"-extra":"");NativeTexture *t=cn_image(id);int cw=t->w/4,ch=t->h/4;return t->pixels[(frame/4*ch+y%ch)*t->w+frame%4*cw+x%cw];}
RETRO_API unsigned cn_test_boss_bonus(unsigned tier){targetTier104=tier%3;cn_desperation_active=0;actingPlayer=0;targetSuccess103();return recoilBonus103;}
RETRO_API void cn_test_ufo_latch_clear(void){cn_ufo_visible_frame=0;cn_ufo_visible_x=-100;}
RETRO_API const char *cn_test_credit_name(void){return CN_CREATOR_CREDIT;}
RETRO_API const void *cn_test_pixels(void){return native_video;}
RETRO_API void cn_test_v04_hp(unsigned p,unsigned value){if(p<2)hp[p]=value>maxHP?maxHP:value;}
RETRO_API void cn_test_v04_clear_props(void){for(unsigned i=0;i<8;i++){crate[i]=2;cn_barrel_used[i]=1;cn_barrel_born[i]=videoFrames-60;}native_draw();}
RETRO_API void cn_test_v04_clear_drops(void){memset(lootActive096,0,sizeof(lootActive096));}
RETRO_API void cn_test_v04_trainer(unsigned enabled){cheat=!!enabled;}
RETRO_API void cn_test_v04_attack(void){attackAt[0]=20;foes[0].age=20;walkLoops098[0]=1;visibleAge062[0]=200;attackSent[0]=0;enemyAttackPose100[0]=8;}
RETRO_API void cn_test_v04_flash(void){foes[0].flash=8;}
RETRO_API void cn_test_v04_intro(void){u16 form=vesperForm;startBoss097(0);if(stage==6&&form){vesperForm=resumeForm106=1;bossHP=bossMaxHP=bossHealth063(1);}drawBoss();}
RETRO_API void cn_test_v04_progress(unsigned percent){wave=sectionQuota*percent/100;native_draw();}
RETRO_API void cn_test_v04_entrance(unsigned t){state=BOSSDEATH;deathClock=t;native_draw();}
RETRO_API int cn_test_v04(unsigned f,unsigned i){i%=8;switch(f){case 0:return cn_actor_moving[i%4];case 1:return cn_weapon_drop_at;case 2:return cn_health_drop_due;case 3:return cn_health_drops;case 4:return healthNeededPlus();case 5:return lootActive096[i%4];case 6:return lootType096[i%4];case 7:return lootAge096[i%4];case 8:return cn_barrel_world[i];case 9:return cn_barrel_floor[i];case 10:return cn_barrel_start[i];case 11:return cn_supply_start[i];case 12:return cn_entrance_geometry[i%6];case 13:return cn_road_width_at(cn_entrance_geometry[4]);case 14:return cn_actor_turn[i%4];case 15:return enemyAttackPose100[i%4];case 16:return bossIdleKey098;default:return 0;}}
