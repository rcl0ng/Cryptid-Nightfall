/* Named case files: a dynamic directory, with one checkpoint prefix per file.
 * The original three internal records remain a compatibility detail. */
#include <errno.h>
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
static u16 cn_case_focus,cn_case_aim_x[2],cn_case_aim_y[2];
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
static void cn_profile_new(void){
 if(!cn_case_root[0])return;cn_profiles_flush(1);cn_case_id=cn_case_reserve();cn_case_draft[0]=0;cn_case_key=0;sceneclock=0;state=CASE_NAME_PLUS;
}
static void cn_profile_name_finish(int cancel){
 if(cancel){cn_case_id=0;cn_case_dirty=0;cn_case_active_store();enter(SPLASH);return;}
 size_t n=strlen(cn_case_draft);while(n&&cn_case_draft[n-1]==' ')cn_case_draft[--n]=0;if(!n)snprintf(cn_case_draft,sizeof(cn_case_draft),"CASE %llu",(unsigned long long)cn_case_id);
 snprintf(cn_case_name,sizeof(cn_case_name),"%s",cn_case_draft);cn_case_loading=1;memset(native_sram,0,1024);slot=0;readSave();cn_case_loading=0;difficulty=1;cheat=0;stage=0;runActive=replayRun=0;cn_case_dirty=0;cn_case_active_store();enter(SETUP);
}
static unsigned cn_menu_pressed(void){return pressed[0]|pressed[1];}
static unsigned cn_menu_repeat(void){unsigned now=(pad[0]|pad[1])&(KEY_UP|KEY_DOWN|KEY_LEFT|KEY_RIGHT);if(!now){cn_case_nav_age=0;return cn_menu_pressed();}if(cn_menu_pressed()&now)cn_case_nav_age=0;else cn_case_nav_age++;return cn_menu_pressed()|((cn_case_nav_age>18&&cn_case_nav_age%5==0)?now:0);}
static void cn_menu_focus(unsigned p){
 for(unsigned a=0;a<2;a++)if(abs((s16)(ax[a]-cn_case_aim_x[a]))>3||abs((s16)(ay[a]-cn_case_aim_y[a]))>3){cn_case_focus=0;cn_case_aim_x[a]=ax[a];cn_case_aim_y[a]=ay[a];}
 if(p&(KEY_UP|KEY_DOWN|KEY_LEFT|KEY_RIGHT)){cn_case_focus=1;for(unsigned a=0;a<2;a++){cn_case_aim_x[a]=ax[a];cn_case_aim_y[a]=ay[a];}}
}
static void cn_profiles_step(void){
 unsigned p=cn_menu_repeat();cn_menu_focus(p);sceneclock++;if(p&(KEY_SELECT|KEY_B)){enter(TITLE);return;}
 size_t count=cn_case_count+1;if(p&KEY_UP)cn_case_selected=cn_case_selected?cn_case_selected-1:count-1;if(p&KEY_DOWN)cn_case_selected=(cn_case_selected+1)%count;if(p&KEY_LEFT)cn_case_selected=cn_case_selected>5?cn_case_selected-5:0;if(p&KEY_RIGHT)cn_case_selected=cn_case_selected+5<count?cn_case_selected+5:count-1;
 int confirm=(p&KEY_START)!=0||(cn_case_focus&&(p&KEY_A));size_t top=cn_case_selected>5?cn_case_selected-5:0;
 for(unsigned a=0;a<2;a++)if(!cn_case_focus&&fire[a]==1&&!off[a]&&sceneclock>12){int x=cn_x(ax[a]),y=cn_y(ay[a]);if(x>=170&&x<1750&&y>=225&&y<825){size_t row=(y-225)/100;if(top+row<count){cn_case_selected=top+row;confirm=1;}}}
 if(confirm&&sceneclock>12){if(!cn_case_selected)cn_profile_new();else cn_profile_load(cn_case_selected-1);}
}
static const char *cn_name_label(unsigned key,char *one){if(key<36){one[0]="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"[key];one[1]=0;return one;}return key==36?"SPACE":key==37?"-":key==38?"BACK":key==39?"DONE":key==40?"CANCEL":"";}
static void cn_profile_name_step(void){
 unsigned p=cn_menu_repeat();cn_menu_focus(p);sceneclock++;if(p&KEY_SELECT){cn_profile_name_finish(1);return;}if(p&KEY_B){size_t n=strlen(cn_case_draft);if(n)cn_case_draft[n-1]=0;}
 if(p&KEY_UP)cn_case_key=(cn_case_key+36)%42;if(p&KEY_DOWN)cn_case_key=(cn_case_key+6)%42;if(p&KEY_LEFT)cn_case_key=(cn_case_key+41)%42;if(p&KEY_RIGHT)cn_case_key=(cn_case_key+1)%42;
 unsigned confirm=p&KEY_START;if(confirm&&sceneclock>12){cn_profile_name_finish(0);return;}confirm=cn_case_focus&&(p&KEY_A)&&sceneclock>12;
 for(unsigned a=0;a<2;a++)if(!cn_case_focus&&fire[a]==1&&!off[a]&&sceneclock>12){int x=cn_x(ax[a])-400,y=cn_y(ay[a])-335;if(x>=0&&x<1120&&y>=0&&y<532){unsigned col=x/186,row=y/76;if(col<6&&row<7){cn_case_key=row*6+col;confirm=1;}}}
 if(!confirm)return;unsigned key=cn_case_key;if(key==39){cn_profile_name_finish(0);return;}if(key==40){cn_profile_name_finish(1);return;}if(key==38){size_t n=strlen(cn_case_draft);if(n)cn_case_draft[n-1]=0;return;}if(key>37)return;
 size_t n=strlen(cn_case_draft);if(n<24){cn_case_draft[n]=key<36?"ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"[key]:key==36?' ':'-';cn_case_draft[n+1]=0;}
}
static void cn_profiles_draw(void){
 cn_rect(130,100,1660,830,0x08131d,245);cn_rect(130,100,1660,3,0xa59b75,255);cn_text("CBI CASE FILES",960,125,44,0xf0e9d4,1);char text[128];snprintf(text,sizeof(text),"%zu SAVED CASES",cn_case_count);cn_text(text,1660-cn_text_width(text,24),180,24,0x9daea8,0);
 if(cn_case_selected>cn_case_count)cn_case_selected=cn_case_count;size_t top=cn_case_selected>5?cn_case_selected-5:0;
 for(size_t row=0;row<6&&top+row<=cn_case_count;row++){
  size_t index=top+row;int y=225+row*100;int selected=index==cn_case_selected;cn_rect(170,y,1580,91,selected?0x20332f:0x0c1a24,255);if(selected){cn_rect(170,y,5,91,0xe5d3a4,255);cn_rect(1745,y,5,91,0xe5d3a4,255);}
  if(!index){cn_text("+ NEW CASE",225,y+17,37,0xefdfb7,0);cn_text("CREATE A NAMED SAVE FILE",900,y+30,25,0xb9c7bc,0);continue;}
  CNCaseHeader *h=cn_cases+index-1;cn_text(h->name,225,y+12,33,0xe4e7d9,0);snprintf(text,sizeof(text),"%s / %u BADGES",h->players==2?"CO-OP":"SOLO",h->badges);cn_text(text,225,y+57,21,0x9fb4ad,0);
  if((h->clear&127)==127)strcpy(text,"CASE CLOSED");else snprintf(text,sizeof(text),"CH %u / STAGE %u",h->chapter+1,h->checkpoint?(h->checkpoint-1)%2+1:1);cn_text(text,900,y+24,28,0xd5dfd4,0);
  const char *d[3]={"ROOKIE","FIELD AGENT","VETERAN"};snprintf(text,sizeof(text),"%s%s",d[h->difficulty<3?h->difficulty:1],h->trainer?" / TRAINER":"");cn_text(text,1370,y+26,25,0xd9c58f,0);
 }
 cn_text("D-PAD: BROWSE   START / TRIGGER: OPEN   RELOAD: BACK",960,953,25,0xd6dccc,1);if(cn_case_error[0])cn_text(cn_case_error,960,1000,22,0xf2b4a0,1);
}
static void cn_profile_name_draw(void){
 cn_rect(300,120,1320,840,0x08131d,248);cn_text("NAME YOUR CASE",960,155,42,0xefe4c8,1);cn_text(cn_case_draft[0]?cn_case_draft:"_",960,246,38,0xf0f0df,1);
 for(unsigned k=0;k<42;k++){int x=400+k%6*186,y=335+k/6*76;cn_rect(x,y,170,63,k==cn_case_key?0x34483a:0x14242d,255);if(k==cn_case_key)cn_rect(x,y,170,3,0xead8a5,255);char one[2];cn_text(cn_name_label(k,one),x+85,y+12,k<36?32:23,0xe5e9dc,1);}
 cn_text("D-PAD: SELECT   TRIGGER: TYPE   START: DONE   RELOAD: BACKSPACE",960,990,23,0xcfd7c7,1);
}

static const char *cn_active_name(void){return cn_case_name[0]?cn_case_name:"CBI CASE FILE";}
