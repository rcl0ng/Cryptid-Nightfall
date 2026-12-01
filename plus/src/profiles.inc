/* Named case files: a dynamic directory, with one checkpoint prefix per file.
 * The original three internal records remain a compatibility detail. */
#include <errno.h>
#include <time.h>
#ifdef _WIN32
#define WIN32_LEAN_AND_MEAN
#define NOMINMAX
#include <windows.h>
#include <direct.h>
#else
#include <dirent.h>
#include <sys/stat.h>
#endif
typedef struct {u32 magic,version;uint64_t id;char name[32];u32 bytes,slot,players,chapter,checkpoint,clear,difficulty,trainer,badges,score[2],check;} CNCaseHeader;
typedef struct {u32 magic,version;uint64_t next;u32 check,reserved;} CNCaseCatalog;
typedef struct {u32 magic,version;uint64_t id;u32 slot,players,check,reserved;} CNCaseActive;
static CNCaseHeader *cn_cases;static size_t cn_case_count,cn_case_selected;
static CNCaseCatalog cn_case_catalog;
static uint64_t cn_case_id;
static char cn_case_name[32],cn_case_draft[32],cn_case_root[4352],cn_case_error[160];
static u16 cn_case_dirty,cn_case_loading,cn_case_key,cn_case_nav_age;
static u16 cn_case_focus,cn_case_aim_x[2],cn_case_aim_y[2],cn_case_caps=1,cn_case_default,cn_case_suggested;
#include "case_names.inc"
static unsigned cn_case_last_flush;
static u32 cn_bytes_hash(const void *data,size_t n,u32 h){const u8 *p=data;for(size_t i=0;i<n;i++)h=(h^p[i])*16777619u;return h;}
static int cn_mkdir(const char *p){
#ifdef _WIN32
 int r=_mkdir(p);
#else
 int r=mkdir(p,0700);
#endif
 return r==0||errno==EEXIST;
}
static int cn_global_write(const char *name,const void *data,size_t n){
 if(!cn_case_root[0])return 0;char path[4608],temp[4616];snprintf(path,sizeof(path),"%s/%s",cn_case_root,name);snprintf(temp,sizeof(temp),"%s.tmp",path);
 FILE *f=fopen(temp,"wb");if(!f)return 0;int ok=fwrite(data,1,n,f)==n&&fflush(f)==0;if(fclose(f))ok=0;
 if(!ok){remove(temp);return 0;}
#ifdef _WIN32
 ok=MoveFileExA(temp,path,MOVEFILE_REPLACE_EXISTING)!=0;
#else
 ok=rename(temp,path)==0;
#endif
 if(!ok)remove(temp);return ok;
}
static int cn_global_read(const char *name,void *data,size_t n){if(!cn_case_root[0])return 0;char path[4608];snprintf(path,sizeof(path),"%s/%s",cn_case_root,name);FILE *f=fopen(path,"rb");if(!f)return 0;int ok=fread(data,1,n,f)==n&&fgetc(f)==EOF;fclose(f);return ok;}
static void cn_case_catalog_store(void){cn_case_catalog.magic=0x58494e43;cn_case_catalog.version=1;cn_case_catalog.check=cn_bytes_hash(&cn_case_catalog,offsetof(CNCaseCatalog,check),2166136261u);cn_global_write("catalog.cnindex",&cn_case_catalog,sizeof(cn_case_catalog));}
static uint64_t cn_case_reserve(void){uint64_t n=cn_case_catalog.next;if(!n)n=1;cn_case_catalog.next=n+1;cn_case_catalog_store();return n;}
static unsigned cn_case_badges(unsigned file){unsigned n=0;u32 bits=save.badges[file]|((u32)save.badgesHi[file]<<15);for(int i=0;i<21;i++)n+=(bits>>i)&1;return n;}
static void cn_case_filename(char *p,size_t n,uint64_t id){snprintf(p,n,"case-%016llx.cncase",(unsigned long long)id);}
static u32 cn_case_checksum(const CNCaseHeader *h,const u8 *prefix){u32 c=cn_bytes_hash(h,offsetof(CNCaseHeader,check),2166136261u);return cn_bytes_hash(prefix,1024,c);}
static int cn_case_write(uint64_t id,const char *name,unsigned file,unsigned agents,const u8 *prefix){
 CNCaseHeader h;memset(&h,0,sizeof(h));h.magic=0x53434e43;h.version=1;h.id=id;snprintf(h.name,sizeof(h.name),"%s",name);h.bytes=1024;h.slot=file;h.players=agents;h.chapter=save.next[file];h.checkpoint=save.checkpoint[file];h.clear=save.clear[file];h.difficulty=save.diff[file];h.trainer=save.cheat[file];h.badges=cn_case_badges(file);h.score[0]=save.runTotal[file*2];h.score[1]=save.runTotal[file*2+1];h.check=cn_case_checksum(&h,prefix);
 u8 blob[sizeof(CNCaseHeader)+1024];memcpy(blob,&h,sizeof(h));memcpy(blob+sizeof(h),prefix,1024);char filename[64];cn_case_filename(filename,sizeof(filename),id);return cn_global_write(filename,blob,sizeof(blob));
}
static int cn_case_compare(const void *a,const void *b){const CNCaseHeader *x=a,*y=b;return x->id<y->id?1:x->id>y->id?-1:0;}
static void cn_case_add_file(const char *name){
 unsigned long long id;char tail;if(sscanf(name,"case-%llx.cncase%c",&id,&tail)!=1)return;
 char path[4608];snprintf(path,sizeof(path),"%s/%s",cn_case_root,name);FILE *f=fopen(path,"rb");if(!f)return;CNCaseHeader h;int ok=fread(&h,1,sizeof(h),f)==sizeof(h);fclose(f);
 if(!ok||h.magic!=0x53434e43||h.version!=1||h.id!=id||h.bytes!=1024||h.slot>2||h.difficulty>2||h.players<1||h.players>2)return;
 h.name[31]=0;CNCaseHeader *next=realloc(cn_cases,(cn_case_count+1)*sizeof(*next));if(!next)return;cn_cases=next;cn_cases[cn_case_count++]=h;if(h.id>=cn_case_catalog.next)cn_case_catalog.next=h.id+1;
}
static void cn_profiles_scan(void){
 free(cn_cases);cn_cases=NULL;cn_case_count=0;
#ifdef _WIN32
 char pattern[4608];snprintf(pattern,sizeof(pattern),"%s/case-*.cncase",cn_case_root);WIN32_FIND_DATAA entry;HANDLE h=FindFirstFileA(pattern,&entry);if(h!=INVALID_HANDLE_VALUE){do{if(!(entry.dwFileAttributes&FILE_ATTRIBUTE_DIRECTORY))cn_case_add_file(entry.cFileName);}while(FindNextFileA(h,&entry));FindClose(h);}
#else
 DIR *d=opendir(cn_case_root);if(d){struct dirent *e;while((e=readdir(d)))cn_case_add_file(e->d_name);closedir(d);}
#endif
 qsort(cn_cases,cn_case_count,sizeof(*cn_cases),cn_case_compare);if(cn_case_selected>cn_case_count)cn_case_selected=cn_case_count;
}
static void cn_case_active_store(void){CNCaseActive a;memset(&a,0,sizeof(a));a.magic=0x41434e43;a.version=1;a.id=cn_case_id;a.slot=slot;a.players=players;a.check=cn_bytes_hash(&a,offsetof(CNCaseActive,check),2166136261u);memcpy(native_sram+2048,&a,sizeof(a));}
static void cn_profiles_mark_dirty(void){if(!cn_case_loading&&cn_case_id&&save.created[slot]){cn_case_dirty=1;cn_case_active_store();}}
static void cn_profiles_flush(int force){
 if(!cn_case_dirty||!cn_case_id||!save.created[slot])return;
 if(!force&&state==PLAY&&(unsigned)(native_frame-cn_case_last_flush)<120)return;
 if(cn_case_write(cn_case_id,cn_case_name,slot,players,native_sram)){cn_case_dirty=0;cn_case_last_flush=native_frame;cn_profiles_scan();}else snprintf(cn_case_error,sizeof(cn_case_error),"COULD NOT WRITE THE RETROARCH SAVE FOLDER");
}
static void cn_profiles_init(void){
 cn_case_root[0]=0;cn_case_error[0]=0;cn_case_id=0;cn_case_dirty=0;
 char folder[4352];snprintf(folder,sizeof(folder),"%s/CryptidNightfallPlus",native_save_root);
 if(!native_save_root[0]||!cn_mkdir(folder)){snprintf(cn_case_error,sizeof(cn_case_error),"A WRITABLE RETROARCH SAVE FOLDER IS REQUIRED");return;}
 snprintf(cn_case_root,sizeof(cn_case_root),"%s/cases",folder);if(!cn_mkdir(cn_case_root)){cn_case_root[0]=0;snprintf(cn_case_error,sizeof(cn_case_error),"COULD NOT CREATE THE CASE FILE FOLDER");return;}
 int existing=cn_global_read("catalog.cnindex",&cn_case_catalog,sizeof(cn_case_catalog));
 if(!existing||cn_case_catalog.magic!=0x58494e43||cn_case_catalog.version!=1||cn_case_catalog.check!=cn_bytes_hash(&cn_case_catalog,offsetof(CNCaseCatalog,check),2166136261u)){memset(&cn_case_catalog,0,sizeof(cn_case_catalog));cn_case_catalog.next=1;existing=0;}
 cn_profiles_scan();
 if(!existing&&!cn_case_count){u8 prefix[1024];memcpy(prefix,native_sram,sizeof(prefix));for(unsigned i=0;i<3;i++)if(save.created[i]){char name[32];snprintf(name,sizeof(name),"IMPORTED CASE %u",i+1);uint64_t id=cn_case_reserve();cn_case_write(id,name,i,save.gatePlayers[i]==2?2:1,prefix);}cn_profiles_scan();}
 cn_case_catalog_store();CNCaseActive a;memcpy(&a,native_sram+2048,sizeof(a));
 if(a.magic==0x41434e43&&a.version==1&&a.slot<3&&a.check==cn_bytes_hash(&a,offsetof(CNCaseActive,check),2166136261u))for(size_t i=0;i<cn_case_count;i++)if(cn_cases[i].id==a.id&&save.created[a.slot]){cn_case_id=a.id;slot=a.slot;players=a.players==2?2:1;snprintf(cn_case_name,sizeof(cn_case_name),"%s",cn_cases[i].name);cn_case_selected=i+1;cn_profiles_mark_dirty();break;}
}
static void cn_profiles_free(void){cn_profiles_flush(1);free(cn_cases);cn_cases=NULL;cn_case_count=0;cn_case_id=0;}
static void cn_profiles_delete_active(void){if(!cn_case_id)return;char name[64],path[4608];cn_case_filename(name,sizeof(name),cn_case_id);snprintf(path,sizeof(path),"%s/%s",cn_case_root,name);if(remove(path)&&errno!=ENOENT){snprintf(cn_case_error,sizeof(cn_case_error),"COULD NOT DELETE THIS CASE FILE");return;}cn_case_id=0;cn_case_dirty=0;cn_case_active_store();cn_profiles_scan();}
static int cn_profile_load(size_t index){
 if(index>=cn_case_count)return 0;cn_profiles_flush(1);CNCaseHeader h=cn_cases[index];char name[64];cn_case_filename(name,sizeof(name),h.id);u8 blob[sizeof(h)+1024];if(!cn_global_read(name,blob,sizeof(blob)))goto bad;
 memcpy(&h,blob,sizeof(h));if(h.magic!=0x53434e43||h.version!=1||h.slot>2||h.check!=cn_case_checksum(&h,blob+sizeof(h)))goto bad;
 u8 previous[1024];memcpy(previous,native_sram,1024);unsigned previous_slot=slot;cn_case_loading=1;memcpy(native_sram,blob+sizeof(h),1024);slot=h.slot;readSave();cn_case_loading=0;
 if(!save.created[slot]){cn_case_loading=1;memcpy(native_sram,previous,1024);slot=previous_slot;readSave();cn_case_loading=0;goto bad;}
 cn_case_id=h.id;snprintf(cn_case_name,sizeof(cn_case_name),"%s",h.name);players=h.players==2?2:1;difficulty=save.diff[slot];cheat=save.cheat[slot];stage=save.next[slot];runActive=replayRun=0;cn_case_active_store();enter(FILEMENU);return 1;
bad:snprintf(cn_case_error,sizeof(cn_case_error),"CASE FILE COULD NOT BE READ; THE FILE WAS PRESERVED");return 0;
}
static u32 cn_case_name_rng;
static unsigned cn_case_random_default(void){
 if(!cn_case_name_rng)cn_case_name_rng=(u32)time(NULL)^(u32)clock()^(u32)(uintptr_t)&cn_case_name_rng^0x9e3779b9u;
 cn_case_name_rng^=cn_case_name_rng<<13;cn_case_name_rng^=cn_case_name_rng>>17;cn_case_name_rng^=cn_case_name_rng<<5;
 unsigned n=cn_case_name_rng%50;return n==cn_case_default?(n+1)%50:n;
}
static void cn_profile_new(void){
 if(!cn_case_root[0])return;cn_profiles_flush(1);cn_case_id=cn_case_reserve();cn_case_default=cn_case_random_default();snprintf(cn_case_draft,sizeof(cn_case_draft),"%s",cn_case_defaults[cn_case_default]);cn_case_key=30;cn_case_caps=1;cn_case_suggested=1;sceneclock=0;state=CASE_NAME_PLUS;
}
static void cn_profile_name_finish(int cancel){
 if(cancel){cn_case_id=0;cn_case_dirty=0;cn_case_active_store();enter(MAIN_MENU_PLUS);return;}
 size_t n=strlen(cn_case_draft);while(n&&cn_case_draft[n-1]==' ')cn_case_draft[--n]=0;if(!n)snprintf(cn_case_draft,sizeof(cn_case_draft),"CASE %llu",(unsigned long long)cn_case_id);
 snprintf(cn_case_name,sizeof(cn_case_name),"%s",cn_case_draft);cn_case_loading=1;memset(native_sram,0,1024);slot=0;readSave();cn_case_loading=0;difficulty=1;cheat=0;stage=0;runActive=replayRun=0;cn_case_dirty=0;cn_case_active_store();enter(SETUP);
}
static unsigned cn_menu_pressed(void){return pressed[0]|pressed[1];}
static unsigned cn_menu_repeat(void){unsigned now=(pad[0]|pad[1])&(KEY_UP|KEY_DOWN|KEY_LEFT|KEY_RIGHT);if(!now){cn_case_nav_age=0;return cn_menu_pressed();}if(cn_menu_pressed()&now)cn_case_nav_age=0;else cn_case_nav_age++;return cn_menu_pressed()|((cn_case_nav_age>18&&cn_case_nav_age%5==0)?now:0);}
static void cn_menu_focus(unsigned p){
 cn_case_focus=1;
}
static void cn_profiles_step(void){
 unsigned p=cn_menu_repeat();cn_menu_focus(p);sceneclock++;if(p&(KEY_SELECT|KEY_B)){enter(MAIN_MENU_PLUS);return;}
 size_t count=cn_case_count+1;if(p&KEY_UP)cn_case_selected=cn_case_selected?cn_case_selected-1:count-1;if(p&KEY_DOWN)cn_case_selected=(cn_case_selected+1)%count;if(p&KEY_LEFT)cn_case_selected=cn_case_selected>5?cn_case_selected-5:0;if(p&KEY_RIGHT)cn_case_selected=cn_case_selected+5<count?cn_case_selected+5:count-1;
 int confirm=(p&(KEY_START|KEY_A))!=0;size_t top=cn_case_selected>5?cn_case_selected-5:0;

 if(confirm&&sceneclock>12){if(!cn_case_selected)cn_profile_new();else cn_profile_load(cn_case_selected-1);}
}
static const char *cn_name_label(unsigned key,char *one){if(key<36){one[0]="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"[key];one[1]=0;return one;}return key==36?"SPACE":key==37?"-":key==38?"BACK":key==39?"DONE":key==40?"CANCEL":"";}
static void cn_profile_name_step(void){
 unsigned p=cn_menu_repeat();sceneclock++;if(p&KEY_SELECT){cn_profile_name_finish(1);return;}
 if(p&KEY_B){size_t n=strlen(cn_case_draft);if(n)cn_case_draft[n-1]=0;cn_case_suggested=0;}
 if(cn_case_key==30){
  if(p&(KEY_LEFT|KEY_RIGHT)){cn_case_default=(cn_case_default+((p&KEY_LEFT)?49:1))%50;snprintf(cn_case_draft,sizeof(cn_case_draft),"%s",cn_case_defaults[cn_case_default]);cn_case_suggested=1;}
  if(p&KEY_DOWN)cn_case_key=0;else if(p&KEY_UP)cn_case_key=24;
  if((p&(KEY_A|KEY_START))&&sceneclock>12){cn_profile_name_finish(0);return;}return;
 }
 if(p&KEY_UP){if(cn_case_key<6)cn_case_key=30;else cn_case_key-=6;}
 if(p&KEY_DOWN){if(cn_case_key>=24)cn_case_key=30;else cn_case_key+=6;}
 if(p&KEY_LEFT)cn_case_key=cn_case_key/6*6+(cn_case_key%6+5)%6;if(p&KEY_RIGHT)cn_case_key=cn_case_key/6*6+(cn_case_key%6+1)%6;
 if((p&KEY_START)&&sceneclock>12){cn_profile_name_finish(0);return;}
 if(!(p&KEY_A)||sceneclock<12)return;unsigned key=cn_case_key;if(key==30)return;
 if(key==28){cn_profile_name_finish(0);return;}if(key==29){cn_case_caps^=1;return;}
 if(key==26){size_t n=strlen(cn_case_draft);if(n)cn_case_draft[n-1]=0;cn_case_suggested=0;return;}
 if(cn_case_suggested){cn_case_draft[0]=0;cn_case_suggested=0;}
 size_t n=strlen(cn_case_draft);if(n<24){cn_case_draft[n]=key<26?(cn_case_caps?'A':'a')+key:' ';cn_case_draft[n+1]=0;}
}
static void cn_profiles_draw(void){
 cn_menu_shell("CBI CASE FILES");char text[128];snprintf(text,sizeof(text),"%zu SAVED CASES",cn_case_count);cn_text(text,960,395,30,0xdfd2b0,1);
 if(cn_case_selected>cn_case_count)cn_case_selected=cn_case_count;size_t top=cn_case_selected>5?cn_case_selected-5:0;
 for(size_t row=0;row<6&&top+row<=cn_case_count;row++){
  size_t index=top+row;int y=485+row*76;int selected=index==cn_case_selected;cn_rect(230,y,1460,69,selected?0x304239:0x0d1b25,245);if(selected)cn_rect(230,y,5,69,0xe5d3a4,255);
  if(!index){cn_text("+ NEW CASE",960,y+13,31,0xefdfb7,1);continue;}
  CNCaseHeader *h=cn_cases+index-1;cn_text(h->name,270,y+12,28,0xe4e7d9,0);
  snprintf(text,sizeof(text),"CH %u / STAGE %u / %s",h->chapter+1,h->checkpoint?(h->checkpoint-1)%2+1:1,h->players==2?"CO-OP":"SOLO");cn_text(text,820,y+15,24,0xc8d2c9,0);
  const char *d[3]={"ROOKIE","AGENT","VETERAN"};cn_text(d[h->difficulty<3?h->difficulty:1],1470,y+15,24,0xd9c58f,1);
 }
 cn_text("D-PAD: BROWSE    TRIGGER / START: OPEN    RELOAD: BACK",960,974,23,0xd6dccc,1);if(cn_case_error[0])cn_text(cn_case_error,960,1038,20,0xf2b4a0,1);
}
static void cn_profile_name_draw(void){
 cn_menu_shell("NAME YOUR CASE");char t[80];if(cn_case_suggested)snprintf(t,sizeof(t),"SUGGESTED CASE");else snprintf(t,sizeof(t),"CUSTOM CASE / 24 CHARACTER LIMIT");cn_text(t,960,292,23,0xd2c5a6,1);
 if(cn_case_key==30){cn_rect(315,335,1290,69,0x37483d,210);cn_text("<",275,346,42,0xefdcad,1);cn_text(">",1645,346,42,0xefdcad,1);}
 cn_text(cn_case_draft[0]?cn_case_draft:"_",960,346,46,0xf0e5c8,1);cn_text("LEFT / RIGHT: SUGGESTIONS    TRIGGER: USE NAME    DOWN: TYPE YOUR OWN",960,425,19,0xd5d5bf,1);
 for(unsigned key=0;key<30;key++){char label[8];if(key<26){label[0]=(cn_case_caps?'A':'a')+key;label[1]=0;}else snprintf(label,sizeof(label),"%s",key==26?"BKSP":key==27?"SPACE":key==28?"DONE":"CAP");int x=430+key%6*210,y=525+key/6*84;
  cn_rect(x-85,y,170,65,key==cn_case_key?0x52624f:0x14232b,245);cn_text(label,x,y+10,32,key==29&&cn_case_caps?0xeed39a:0xeee6d4,1);
 }
 cn_text("D-PAD: SELECT    TRIGGER: KEY    START: SAVE    SELECT: CANCEL",960,974,22,0xd7dfd0,1);
}
static const char *cn_active_name(void){return cn_case_name[0]?cn_case_name:"CBI CASE FILE";}

static void cn_hub_step(void){
 unsigned keys=cn_menu_repeat();sceneclock++;if(sceneclock<12)return;
 if(keys&(KEY_B|KEY_SELECT)){enter(TITLE);return;}
 if(keys&KEY_UP)menuline=(menuline+3)%4;if(keys&KEY_DOWN)menuline=(menuline+1)%4;
 if(!(keys&(KEY_A|KEY_START)))return;
 if(menuline==0)cn_profile_new();else if(menuline==1)enter(SPLASH);else if(menuline==2){cn_audio_return=MAIN_MENU_PLUS;enter(OPTIONS);}else cn_board_open();
}
static void cn_hub_draw(void){
 cn_menu_shell("MAIN MENU");cn_text("CBI / CRYPTID NIGHTFALL PLUS",960,390,28,0xdfd2b0,1);const char *labels[4]={"NEW CASE","LOAD CASE","AUDIO","LEADERBOARD"};
 for(unsigned n=0;n<4;n++){int y=510+n*100;cn_rect(360,y,1200,80,n==menuline?0x34433d:0x111e27,245);cn_rect(360,y,n==menuline?5:2,80,n==menuline?0xe5d0a1:0x5b6b64,255);cn_text(labels[n],960,y+17,34,0xfff0cc,1);}
 cn_text("D-PAD: SELECT    TRIGGER / START: OPEN    RELOAD: TITLE",960,974,22,0xcbd3c9,1);
}
