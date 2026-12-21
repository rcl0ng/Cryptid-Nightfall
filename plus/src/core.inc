/* Native content marker supplies the asset directory; save RAM is owned by
 * the frontend through the standard libretro memory interface. */
/* Version is shared through version.h. */
#define CN_HYBRID RETRO_DEVICE_SUBCLASS(RETRO_DEVICE_JOYPAD,20)
#define CN_RELATIVE RETRO_DEVICE_SUBCLASS(RETRO_DEVICE_JOYPAD,21)
static unsigned native_devices[2]={CN_HYBRID,CN_HYBRID};
static void *native_initial_state;
static size_t native_state_payload(void){size_t n=0;for(size_t i=0;i<sizeof(state_objects)/sizeof(state_objects[0]);i++)n+=state_objects[i].n;return n;}
static void native_state_copy(void *data,int restore){u8 *b=data;for(size_t i=0;i<sizeof(state_objects)/sizeof(state_objects[0]);i++){if(restore)memcpy(state_objects[i].p,b,state_objects[i].n);else memcpy(b,state_objects[i].p,state_objects[i].n);b+=state_objects[i].n;}}
static u32 native_hash(const u8 *b,size_t n){u32 h=2166136261u;for(size_t i=0;i<n;i++)h=(h^b[i])*16777619u;return h;}
static void native_save_flush(void){cn_profiles_mark_dirty();}
static void native_boot(void){readSave();cn_profiles_init();cn_board_read();statsStage108=99;track=99;enter(TITLE);native_initialized=1;}
static void native_poll(void){
 if(input_poll_cb)input_poll_cb();
 for(unsigned p=0;p<2;p++){
  u16 bits=0;if(!input_state_cb){native_pad[p]=0;continue;}
  const unsigned ids[8]={RETRO_DEVICE_ID_JOYPAD_B,RETRO_DEVICE_ID_JOYPAD_A,RETRO_DEVICE_ID_JOYPAD_START,RETRO_DEVICE_ID_JOYPAD_SELECT,RETRO_DEVICE_ID_JOYPAD_LEFT,RETRO_DEVICE_ID_JOYPAD_RIGHT,RETRO_DEVICE_ID_JOYPAD_UP,RETRO_DEVICE_ID_JOYPAD_DOWN};
  const u16 masks[8]={KEY_A,KEY_B,KEY_START,KEY_SELECT,KEY_LEFT,KEY_RIGHT,KEY_UP,KEY_DOWN};
  for(unsigned i=0;i<8;i++)if(input_state_cb(p,RETRO_DEVICE_JOYPAD,0,ids[i]))bits|=masks[i];
  s32 x=input_state_cb(p,RETRO_DEVICE_ANALOG,RETRO_DEVICE_INDEX_ANALOG_LEFT,RETRO_DEVICE_ID_ANALOG_X),y=input_state_cb(p,RETRO_DEVICE_ANALOG,RETRO_DEVICE_INDEX_ANALOG_LEFT,RETRO_DEVICE_ID_ANALOG_Y);
  native_off[p]=0;
  if(native_devices[p]==RETRO_DEVICE_LIGHTGUN){
   x=input_state_cb(p,RETRO_DEVICE_LIGHTGUN,0,RETRO_DEVICE_ID_LIGHTGUN_SCREEN_X);y=input_state_cb(p,RETRO_DEVICE_LIGHTGUN,0,RETRO_DEVICE_ID_LIGHTGUN_SCREEN_Y);
   native_off[p]=input_state_cb(p,RETRO_DEVICE_LIGHTGUN,0,RETRO_DEVICE_ID_LIGHTGUN_IS_OFFSCREEN)!=0;
   if(input_state_cb(p,RETRO_DEVICE_LIGHTGUN,0,RETRO_DEVICE_ID_LIGHTGUN_TRIGGER))bits|=KEY_A;
   if(input_state_cb(p,RETRO_DEVICE_LIGHTGUN,0,RETRO_DEVICE_ID_LIGHTGUN_RELOAD))bits|=KEY_B;
  }
  if(native_devices[p]==CN_RELATIVE){
   s32 nx=native_x[p]+((x>6000)?3:(x< -6000)?-3:0)+((bits&KEY_RIGHT)?3:0)-((bits&KEY_LEFT)?3:0);
   s32 ny=native_y[p]+((y>6000)?3:(y< -6000)?-3:0)+((bits&KEY_DOWN)?3:0)-((bits&KEY_UP)?3:0);
   native_x[p]=nx<0?0:nx>255?255:nx;native_y[p]=ny<0?0:ny>223?223:ny;
  }else{native_x[p]=(u16)(((u32)(x+32768)*255+32767)/65535);native_y[p]=(u16)(((u32)(y+32768)*223+32767)/65535);}
  native_pad[p]=bits;
 }
}
RETRO_API void retro_set_environment(retro_environment_t cb){env_cb=cb;bool no=false;cb(RETRO_ENVIRONMENT_SET_SUPPORT_NO_GAME,&no);
 static const struct retro_controller_description types[]={{"Wiimote IR Hybrid (left analog + buttons)",CN_HYBRID},{"RetroPad (relative aim)",CN_RELATIVE},{"Light Gun",RETRO_DEVICE_LIGHTGUN}};
 static const struct retro_controller_info ports[]={{types,3},{types,3},{NULL,0}};cb(RETRO_ENVIRONMENT_SET_CONTROLLER_INFO,(void *)ports);
 static const struct retro_input_descriptor desc[]={
  {0,RETRO_DEVICE_JOYPAD,0,RETRO_DEVICE_ID_JOYPAD_B,"P1 Trigger"},{0,RETRO_DEVICE_JOYPAD,0,RETRO_DEVICE_ID_JOYPAD_A,"P1 Reload / Back"},{0,RETRO_DEVICE_JOYPAD,0,RETRO_DEVICE_ID_JOYPAD_START,"P1 Start / Pause"},{0,RETRO_DEVICE_JOYPAD,0,RETRO_DEVICE_ID_JOYPAD_SELECT,"P1 Leaderboard / Menu"},
  {1,RETRO_DEVICE_JOYPAD,0,RETRO_DEVICE_ID_JOYPAD_B,"P2 Trigger"},{1,RETRO_DEVICE_JOYPAD,0,RETRO_DEVICE_ID_JOYPAD_A,"P2 Reload / Back"},{1,RETRO_DEVICE_JOYPAD,0,RETRO_DEVICE_ID_JOYPAD_START,"P2 Join / Pause"},{1,RETRO_DEVICE_JOYPAD,0,RETRO_DEVICE_ID_JOYPAD_SELECT,"P2 Leaderboard / Menu"},{0,0,0,0,NULL}};cb(RETRO_ENVIRONMENT_SET_INPUT_DESCRIPTORS,(void *)desc);
 cb(RETRO_ENVIRONMENT_GET_LOG_INTERFACE,&native_log);
}
RETRO_API void retro_set_video_refresh(retro_video_refresh_t cb){video_cb=cb;}
RETRO_API void retro_set_audio_sample(retro_audio_sample_t cb){audio_cb=cb;}
RETRO_API void retro_set_audio_sample_batch(retro_audio_sample_batch_t cb){audio_batch_cb=cb;}
RETRO_API void retro_set_input_poll(retro_input_poll_t cb){input_poll_cb=cb;}
RETRO_API void retro_set_input_state(retro_input_state_t cb){input_state_cb=cb;}
RETRO_API void retro_set_controller_port_device(unsigned port,unsigned device){if(port<2)native_devices[port]=device;}
RETRO_API unsigned retro_api_version(void){return RETRO_API_VERSION;}
RETRO_API void retro_get_system_info(struct retro_system_info *i){memset(i,0,sizeof(*i));i->library_name="Cryptid Nightfall Plus";i->library_version=CN_VERSION;i->valid_extensions="game";i->need_fullpath=true;i->block_extract=false;}
RETRO_API void retro_get_system_av_info(struct retro_system_av_info *i){memset(i,0,sizeof(*i));i->geometry=(struct retro_game_geometry){1920,1080,1920,1080,16.0f/9.0f};i->timing=(struct retro_system_timing){60.0,48000.0};}
RETRO_API unsigned retro_get_region(void){return RETRO_REGION_NTSC;}
RETRO_API void retro_init(void){if(!native_initial_state){native_initial_state=malloc(native_state_payload());if(native_initial_state)native_state_copy(native_initial_state,0);}}
RETRO_API void retro_deinit(void){cn_profiles_free();native_assets_free();cn_audio_free();if(native_initial_state)native_state_copy(native_initial_state,1);free(native_initial_state);native_initial_state=NULL;native_loaded=0;native_initialized=0;}
RETRO_API bool retro_load_game(const struct retro_game_info *info){
 if(!info||!info->path)return false;
 FILE *marker=fopen(info->path,"rb");char magic[4];if(!marker)return false;int marker_ok=fread(magic,1,4,marker)==4&&!memcmp(magic,"CNPL",4);fclose(marker);if(!marker_ok)return false;
 size_t len=strlen(info->path);if(len>=sizeof(native_asset_root)-16)return false;
 memcpy(native_asset_root,info->path,len+1);char *slash=strrchr(native_asset_root,'/'),*back=strrchr(native_asset_root,'\\');if(back&&(!slash||back>slash))slash=back;if(slash)slash[1]=0;else native_asset_root[0]=0;strcat(native_asset_root,"assets/");
 const char *savedir=NULL;if(env_cb&&env_cb(RETRO_ENVIRONMENT_GET_SAVE_DIRECTORY,&savedir)&&savedir)snprintf(native_save_root,sizeof(native_save_root),"%s",savedir);else snprintf(native_save_root,sizeof(native_save_root),"%s",native_asset_root);
 enum retro_pixel_format format=RETRO_PIXEL_FORMAT_XRGB8888;if(env_cb&&!env_cb(RETRO_ENVIRONMENT_SET_PIXEL_FORMAT,&format))return false;
 native_assets_init();cn_audio_init();if(native_failed_assets){native_assets_free();cn_audio_free();return false;}
 native_loaded=1;native_initialized=0;return true;
}
RETRO_API bool retro_load_game_special(unsigned type,const struct retro_game_info *info,size_t n){return false;}
RETRO_API void retro_unload_game(void){native_save_flush();cn_profiles_flush(1);native_assets_free();cn_audio_free();native_loaded=0;native_initialized=0;}
RETRO_API void retro_reset(void){u8 saved[8192];memcpy(saved,native_sram,sizeof(saved));if(native_initial_state)native_state_copy(native_initial_state,1);memcpy(native_sram,saved,sizeof(saved));native_initialized=0;}
RETRO_API void retro_run(void){if(!native_loaded)return;if(!native_initialized)native_boot();native_poll();native_step();native_draw();if(video_cb)video_cb(native_video,1920,1080,1920*4);native_audio();cn_profiles_flush(0);}
RETRO_API void *retro_get_memory_data(unsigned id){return id==RETRO_MEMORY_SAVE_RAM?native_sram:NULL;}
RETRO_API size_t retro_get_memory_size(unsigned id){return id==RETRO_MEMORY_SAVE_RAM?sizeof(native_sram):0;}
RETRO_API size_t retro_serialize_size(void){return 32+native_state_payload();}
RETRO_API bool retro_serialize(void *data,size_t size){if(!data||size<retro_serialize_size())return false;u32 *h=data;memset(data,0,32);h[0]=0x31504e43;h[1]=1;h[2]=(u32)native_state_payload();native_state_copy((u8 *)data+32,0);h[3]=native_hash((u8 *)data+32,h[2]);return true;}
RETRO_API bool retro_unserialize(const void *data,size_t size){if(!data||size<32)return false;const u32 *h=data;if(h[0]!=0x31504e43||h[1]!=1||h[2]!=native_state_payload()||size<32+h[2]||h[3]!=native_hash((const u8 *)data+32,h[2]))return false;native_state_copy((u8 *)data+32,1);memcpy(native_sram+1024,&cn_board,sizeof(cn_board));native_initialized=1;native_draw();return true;}
RETRO_API void retro_cheat_reset(void){}
RETRO_API void retro_cheat_set(unsigned i,bool enabled,const char *code){}

#ifdef CN_TEST
RETRO_API void cn_test_start(unsigned chapter,unsigned sec,unsigned fight,unsigned coop,unsigned diff){
 if(!native_initialized)native_boot();slot=0;stage=chapter%7;difficulty=diff%3;players=coop?2:1;cheat=0;
 save.created[0]=1;save.diff[0]=difficulty;save.cheat[0]=0;save.next[0]=stage;save.bossGate[0]=0;save.checkpoint[0]=0;save.gateForm106[0]=0;save.creditValid106[0]=0;
 stats108.ready[0]=(1<<players)-1;memcpy(stats108.initials,"AAABBB",6);initialsBypass108=1;creditMode106=1;runActive=0;advanceRun=0;replayRun=0;
 startChapter(sec?1:0);if(state==STORY||state==INTRO)beginStage();if(fight){section=1;startBoss097(0);if(fight>1&&stage==6){vesperForm=1;bossHP=bossMaxHP=bossHealth063(1);}bx=112;by=stage==5?68:132;state=PLAY;bcycle=0;nextBossCycle();drawBoss();}tick=120;
}
RETRO_API u32 cn_test_value(unsigned id){switch(id){case 0:return state;case 1:return stage;case 2:return section;case 3:return boss;case 4:return hp[0];case 5:return hp[1];case 6:return ammo[0];case 7:return ammo[1];case 8:return weapon[0];case 9:return weapon[1];case 10:return rounds[0];case 11:return rounds[1];case 12:return credits;case 13:return clockn;case 14:return bossHP;case 15:return bossMaxHP;case 16:return enemyDeaths;case 17:return targetState097;case 18:return targetCount097;case 19:return sweepActive102;case 20:return videoFrames;case 21:return camera;case 22:return wave;case 23:return sectionQuota;case 24:return finalStarted;case 25:return ax[0];case 26:return ay[0];case 27:return ax[1];case 28:return ay[1];case 29:return chapterShots108[0];case 30:return chapterShots108[1];case 31:return chapterHits108[0];case 32:return chapterHits108[1];case 33:return badgeActive106;case 34:return countBadges(stage);case 35:return targetClock097;case 36:return targetLimit097;case 37:return frameShown;case 38:return native_frame;case 39:return paused;case 40:return bphase;case 41:return bcycle;case 42:return native_failed_assets;case 43:return targetTier104;case 44:return bossVisiblePose063;case 45:return vesperForm;case 46:return morphDone;case 47:return transformPage;case 48:return endingKind;case 49:return bossDefeatShown;case 50:return collapseReady098;case 51:return sceneclock;case 52:return completeNext106;case 53:return endingPage;case 54:return scoreP[0];case 55:return scoreP[1];case 56:return cn_case_count;case 57:return cn_case_key;case 58:return cn_case_selected;case 59:return native_music;case 60:return cn_sweep_elapsed;case 61:return cn_case_id;case 62:return players;case 63:return badgeClock106;case 64:return badgeLimit106;case 65:return badgeMask106;case 66:return badgePublished106;case 67:return cn_board.count;default:return 0;}}
RETRO_API void cn_test_weapon(unsigned p,unsigned w,unsigned count){if(p<2){weapon[p]=w;rounds[p]=count;ammo[p]=12;cool[p]=0;reloadUntil[p]=0;mgCancel088(p);}}
RETRO_API void cn_test_target(unsigned tier){targetRounds104=3;targetTier104=tier%3;targetBegin097();}
RETRO_API int cn_test_enemy(unsigned i,unsigned field){if(i>=4)return -1;Enemy *e=&foes[i];switch(field){case 0:return e->active;case 1:return e->kind;case 2:return e->x;case 3:return e->y;case 4:return e->hp;case 5:return e->pose;case 6:return e->ground;case 7:return e->age;case 8:return attackAt[i];case 9:return actorShown[i];case 10:return walkLoops098[i];default:return 0;}}
#include "test_api.inc"
#endif
