#ifndef NIGHTFALL_PLATFORM_H
#define NIGHTFALL_PLATFORM_H
#include <stdint.h>
#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>
#include <stdarg.h>
#include <string.h>
#include <math.h>
#include <stdbool.h>
#include "libretro.h"
#include "version.h"
typedef uint8_t u8;typedef int8_t s8;typedef uint16_t u16;typedef int16_t s16;typedef uint32_t u32;typedef int32_t s32;
typedef struct {u32 address;u16 bank;} dmaMemory;
static u8 native_registers[65536],native_sram[8192];
static u8 oamMemory[544],native_textmap[2048],scr_txt_dirty,vblank_flag=1,mirrorINIDISP;
static volatile u8 spc_fread,spc_fwrite;
static u8 *scr_txt_font_map=native_textmap;
static u8 tileBudget[28],objectBudget[28];
static u8 bossCache105A[43008],bossCache105B[6144];
static u16 native_pad[2],native_previous[2],native_x[2]={112,144},native_y[2]={112,112},native_off[2];
static unsigned native_scene,native_frame,native_music=99;
static uint32_t native_video[1920*1080];
static u32 native_effect_counter[24];
static int native_failed_assets;
static char native_asset_root[4096],native_save_root[4096];
static int native_initialized,native_loaded;
static retro_environment_t env_cb;static retro_video_refresh_t video_cb;
static retro_audio_sample_t audio_cb;static retro_audio_sample_batch_t audio_batch_cb;
static retro_input_poll_t input_poll_cb;static retro_input_state_t input_state_cb;
static struct retro_log_callback native_log;
static void native_music_start(unsigned n);
static void native_effect(unsigned n,unsigned player);
static void native_draw(void);
static void native_audio(void);
static void native_assets_init(void);
static void native_assets_free(void);
static void native_save_flush(void);
static u16 native_alpha_hit(u16 kind,u16 pose,s16 tx,s16 ty,u16 size,u16 flip);
static u16 cn_enemy_hit(u16 i,s16 x,s16 y);
static u16 cn_badge_crates[3],cn_reward_context;static s16 cn_badge_center[2];
static unsigned cn_sweep_elapsed;static u16 cn_boss_walk_tick=65535;
static u16 cn_initial_key,cn_barrel_used[8],cn_barrel_born[8];static s16 cn_barrel_x[8],cn_barrel_y[8];
static char cn_menu_labels[8][96];static u16 cn_menu_count;
/* Per-chapter use totals fit the unused bytes of each named case prefix. */
typedef struct {u32 magic,version,credits[3][7][2],continues[3][7],check;} CNUsage;
static CNUsage cn_usage;
static s16 cn_actor_facing[4],cn_actor_remainder[4],cn_actor_last_x[4];
static u16 cn_actor_turn[4],cn_actor_moving[4];
static u16 cn_weapon_drop_at,cn_health_drop_due,cn_health_drops,cn_scenery_visit;
static s16 cn_barrel_world[8],cn_barrel_floor[8];static u16 cn_barrel_start[8],cn_supply_start[8];
static u32 cn_walk_phase[4],cn_walk_clock[4],cn_boss_stride;
static s16 cn_ufo_visible_x;static u16 cn_ufo_visible_frame,cn_damage_kind[2],cn_damage_frame[2];
static int cn_breath_active;static double cn_breath_phase;
static int cn_enemy_stride(unsigned i);static int cn_boss_center(void);static int cn_ufo_beam_x(unsigned elapsed);
static int cn_actor_in_play(unsigned i);
static void cn_boss_badge_begin(unsigned player);
static s16 cn_lunge_x[4],cn_lunge_floor[4],cn_lunge_height[4];
static u16 cn_boss_badge[7],cn_health_serial;
static int cn_enemy_flip(unsigned i);static int cn_actor_visible(unsigned i);static int cn_water_spawn_safe(unsigned i);
static void cn_lunge_capture(unsigned i);static void cn_target_layout(void);static void cn_boss_badge_draw(void);static int cn_boss_badge_hit(unsigned p);
static int cn_scene_artwork(void);static void cn_boss_badge_step(void);static void cn_health_draw(int x,int y,int size,unsigned large);
static int cn_barrel_hit(unsigned p);static int cn_supply_visible(unsigned i);static int cn_loot_visible(unsigned i);static void cn_menu_draw(void);static void cn_menu_shell(const char *title);static void cn_initials_draw(void);
static int cn_projectile_radius(unsigned i);static int cn_x(s16 x);static int cn_y(s16 y);static void cn_feedback_draw(void);
static s16 cn_melt_w,cn_melt_h,cn_melt_x,cn_melt_floor;static void cn_melt_capture(void);
static u16 cn_desperation_active,cn_desperation_used[8];
static u16 cn_boss_hit(s16 x,s16 y);
static void cn_badge_geometry(s16 cx,s16 cy);
static void cn_badge_prepare(unsigned i);static int cn_pickup_hit(unsigned p);static int cn_world_occluded(unsigned i,s16 x,s16 y);static int cn_cover_hit(unsigned i,s16 x,s16 y);static int cn_road_occluded(unsigned i,s16 x,s16 y);static void cn_launch_enemy(unsigned i);
static void cn_loot_spawn(unsigned slot,unsigned enemy);static void cn_death_anchor(unsigned enemy);static int cn_loot_pickup(unsigned p);
static s16 cn_loot_wx[4];static u16 cn_loot_ground[4],cn_loot_lift[4];
static const char *cn_active_name(void);static int cn_attack_visible(unsigned i);static void cn_blast(unsigned p,int scatter);static s16 cn_boss_hand(unsigned hand,unsigned axis);
#define KEY_A 0x80
#define KEY_B 0x8000
#define KEY_START 0x1000
#define KEY_SELECT 0x2000
#define KEY_LEFT 0x200
#define KEY_RIGHT 0x100
#define KEY_UP 0x800
#define KEY_DOWN 0x400
#define LEADERBOARD_PLUS 25
#define CASE_NAME_PLUS 26
#define MAIN_MENU_PLUS 27
static u16 cn_audio_return=MAIN_MENU_PLUS,cn_board_return=15;
static void cn_hub_step(void);static void cn_hub_draw(void);
static void cn_profiles_init(void);static void cn_profiles_free(void);static void cn_profiles_mark_dirty(void);static void cn_profiles_flush(int force);static void cn_profiles_step(void);static void cn_profiles_draw(void);static void cn_profile_name_step(void);static void cn_profile_name_draw(void);static void cn_profiles_delete_active(void);
static void cn_board_read(void);static void cn_board_update(void);static void cn_board_open(void);static void cn_board_step(void);static void cn_board_draw(void);
#define OBJ_HIDE 0
#define OBJ_SHOW 1
#define OBJ_SMALL 0
#define OBJ_LARGE 1
#define BG_MODE1 1
#define BG_MODE2 2
#define BG_MODE7 7
#define SC_32x32 0
#define SC_64x32 1
#define SC_32x64 2
#define BG_4COLORS 0
#define BG_16COLORS 1
#define REG_HDMAEN native_registers[0x420c]
#define REG_INIDISP native_registers[0x2100]
#define REG_TM native_registers[0x212c]
#define REG_M7SEL native_registers[0x211a]
#define REG_M7A native_registers[0x211b]
#define REG_M7B native_registers[0x211c]
#define REG_M7C native_registers[0x211d]
#define REG_M7D native_registers[0x211e]
#define REG_M7X native_registers[0x211f]
#define REG_M7Y native_registers[0x2120]
#define REG_BG1HOFS native_registers[0x210d]
#define REG_BG1VOFS native_registers[0x210e]
#define setScreenOff() ((void)0)
#define bgSetMapPtr(...) ((void)0)
#define bgSetScroll(...) ((void)0)
#define bgSetDisable(...) ((void)0)
#define bgSetGfxPtr(...) ((void)0)
#define bgInitTileSet(...) ((void)0)
#define bgInitMapSet(...) ((void)0)
#define bgInitMapTileSet7(...) ((void)0)
#define setMode(...) ((void)0)
#define oamInitGfxSet(...) ((void)0)
#define dmaCopyVram(...) ((void)0)
#define dmaCopyCGram(...) ((void)0)
#define dmaClearVram(...) ((void)0)
#define consoleSetTextGfxPtr(...) ((void)0)
#define consoleSetTextMapPtr(...) ((void)0)
#define consoleInitDefaultText(...) ((void)0)
#define nmiSet(...) ((void)0)
#define WaitForVBlank() ((void)0)
#define spcBoot088(...) ((void)0)
#define spcSetBank088(...) ((void)0)
#define spcLoad088(...) ((void)0)
#define spcLoadEffect088(...) ((void)0)
#define spcProcess088(...) ((void)0)
#define spcPlay088(n) native_music_start(native_music)
#define spcStop088(...) ((void)0)
#define spcEffect088(v,n,p) native_effect(n,0)
static void consoleCopySram(u8 *p,size_t n){memcpy(native_sram,p,n);native_save_flush();}
static void consoleLoadSram(u8 *p,size_t n){memcpy(p,native_sram,n);}
static void consoleDrawText(unsigned x,unsigned y,const char *fmt,...){char s[256];va_list ap;va_start(ap,fmt);vsnprintf(s,sizeof(s),fmt,ap);va_end(ap);for(unsigned i=0;s[i]&&x+i<32&&y<28;i++)((u16 *)native_textmap)[y*32+x+i]=0x3c00+(s[i]>=32&&s[i]<=126?s[i]-32:0);}
#endif
