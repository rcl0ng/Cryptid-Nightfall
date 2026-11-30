/* Ten persistent individual agent results, separate from case-file saves. */
typedef struct {char initials[4];u32 score;u8 difficulty,chapter,players,agent,trainer,badges;u16 reserved;} CNScore;
typedef struct {u32 magic,version,count,serial;CNScore entries[10];u32 check;} CNLeaderboard;
static CNLeaderboard cn_board;
static u16 cn_board_submitted,cn_board_previous;
static u32 cn_board_checksum(void){u8 *b=(u8 *)&cn_board;u32 h=2166136261u;for(size_t i=0;i<offsetof(CNLeaderboard,check);i++)h=(h^b[i])*16777619u;return h;}
static void cn_board_store(void){cn_board.magic=0x424c4e43;cn_board.version=1;cn_board.check=cn_board_checksum();memcpy(native_sram+1024,&cn_board,sizeof(cn_board));cn_global_write("leaderboard.cnboard",&cn_board,sizeof(cn_board));native_save_flush();}
static void cn_board_read(void){if(!cn_global_read("leaderboard.cnboard",&cn_board,sizeof(cn_board)))memcpy(&cn_board,native_sram+1024,sizeof(cn_board));if(cn_board.magic!=0x424c4e43||cn_board.version!=1||cn_board.count>10||cn_board.check!=cn_board_checksum())memset(&cn_board,0,sizeof(cn_board));cn_board_submitted=0;cn_board_previous=TITLE;}
static void cn_board_insert(unsigned p){
 if(!scoreP[p])return;CNScore item;memset(&item,0,sizeof(item));
 for(int i=0;i<3;i++){unsigned c=stats108.initials[slot*6+p*3+i];item.initials[i]=(c>='A'&&c<='Z')||c==' '?c:'-';}item.initials[3]=0;
 item.score=scoreP[p];item.difficulty=difficulty;item.chapter=stage+1;item.players=players;item.agent=p;item.trainer=cheat;
 for(int k=0;k<7;k++)item.badges+=countBadges(k);
 for(unsigned i=0;i<cn_board.count;i++)if(!memcmp(cn_board.entries+i,&item,sizeof(item)))return;
 unsigned at=cn_board.count;for(unsigned i=0;i<cn_board.count;i++)if(item.score>cn_board.entries[i].score){at=i;break;}
 if(at>=10)return;unsigned count=cn_board.count<10?cn_board.count+1:10;for(unsigned i=count-1;i>at;i--)cn_board.entries[i]=cn_board.entries[i-1];cn_board.entries[at]=item;cn_board.count=count;cn_board.serial++;
}
static void cn_board_update(void){
 if(state==PLAY&&cn_board_previous!=PLAY)cn_board_submitted=0;
 if(!cn_board_submitted&&(state==GAMEOVER||state==LOST||(state==RESULTS&&stage==6))&&((stats108.ready[slot]&((1<<players)-1))==((1<<players)-1))){for(unsigned p=0;p<players;p++)cn_board_insert(p);cn_board_store();cn_board_submitted=1;}
 cn_board_previous=state;
}
static void cn_board_open(void){cn_board_return=state==MAIN_MENU_PLUS?MAIN_MENU_PLUS:TITLE;state=LEADERBOARD_PLUS;sceneclock=0;clearText();dialogueReset097();for(unsigned p=0;p<2;p++)fire[p]=pending[p]=queuedShot[p]=0;}
static void cn_board_step(void){sceneclock++;if(sceneclock<15)return;unsigned edges=pressed[0]|pressed[1];if((edges&(KEY_SELECT|KEY_START|KEY_B))||fire[0]==1||fire[1]==1){for(unsigned p=0;p<2;p++)fire[p]=pending[p]=queuedShot[p]=0;enter(cn_board_return);}}
static void cn_board_draw(void){
 cn_rect(170,135,1580,790,0x07111a,245);cn_rect(170,135,1580,2,0x9c9a7b,255);cn_rect(170,923,1580,2,0x9c9a7b,255);
 cn_text("CBI FIELD RECORDS",960,160,26,0xa6b4ad,1);cn_text("LEADERBOARD",960,203,48,0xf2ecd6,1);
 cn_text("RANK",230,285,23,0xb4b9aa,0);cn_text("AGENT",405,285,23,0xb4b9aa,0);cn_text("SCORE",955,285,23,0xb4b9aa,0);cn_text("CASE",1250,285,23,0xb4b9aa,0);cn_text("DIFFICULTY",1440,285,23,0xb4b9aa,0);
 if(!cn_board.count)cn_text("NO COMPLETED RUNS YET",960,480,34,0xd6d7c8,1);
 const char *level[3]={"ROOKIE","AGENT","VETERAN"};
 for(unsigned i=0;i<cn_board.count;i++){
  CNScore *e=cn_board.entries+i;int y=337+i*53;char s[96];u32 color=i==0?0xf0d78f:0xe0e6da;
  snprintf(s,sizeof(s),"%02u",i+1);cn_text(s,252,y,29,color,0);snprintf(s,sizeof(s),"%s / %s",e->initials,e->agent?"VALE":"MERCER");cn_text(s,405,y,29,color,0);
  snprintf(s,sizeof(s),"%u",e->score);cn_text(s,955,y,29,color,0);snprintf(s,sizeof(s),"CH %u %s",e->chapter,e->players==2?"CO-OP":"SOLO");cn_text(s,1250,y,24,color,0);
  snprintf(s,sizeof(s),"%s%s",level[e->difficulty<3?e->difficulty:1],e->trainer?" / TRN":"");cn_text(s,1440,y,24,color,0);
 }
 cn_text("TRIGGER / RELOAD / START: RETURN",960,971,26,0xe4dfca,1);
}
