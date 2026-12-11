/* Original-style artwork above centered controller-operated controls. */
static void cn_menu_shell(const char *title){
 cn_rect(0,0,CN_W,105,0x060d13,150);cn_text(title,960,28,48,0xf0e7cf,1);
 int top=state==FILEMENU?660:465;cn_rect(170,top,1580,state==FILEMENU?400:555,0x07121c,220);cn_rect(170,top,1580,3,0xa39165,220);
}
static void cn_menu_draw(void){
 if(state==RESULTS){
  char t[128];cn_rect(0,0,CN_W,105,0x060d13,150);cn_text("CHAPTER COMPLETE",960,28,48,0xf0e7cf,1);
  cn_text(names[stage],960,345,36,0xe7ddc3,1);
  cn_rect(170,420,1580,640,0x07121c,220);cn_rect(170,420,1580,3,0xa39165,220);
  snprintf(t,sizeof(t),"BADGES %u/3",countBadges(stage));cn_text(t,960,447,30,0xe5dfce,1);
  const char *rows[]={"CHAPTER SCORE","GAME TOTAL","ACCURACY","HITS / SHOTS","CREDITS USED"};
  for(unsigned r=0;r<5;r++)cn_text(rows[r],380,574+r*52,25,0xc8cbbd,0);
  for(unsigned p=0;p<players;p++){
   int x=players==1?1130:1040+p*440;char initials[4];memcpy(initials,stats108.initials+slot*6+p*3,3);initials[3]=0;
   snprintf(t,sizeof(t),"P%u  %s",p+1,initials);cn_text(t,x,515,31,0xfff0cc,1);
   snprintf(t,sizeof(t),"%u",scoreP[p]-chapterBase[p]);cn_text(t,x,574,28,0xe5dfce,1);
   snprintf(t,sizeof(t),"%u",scoreP[p]);cn_text(t,x,626,28,0xe5dfce,1);
   if(chapterShots108[p])snprintf(t,sizeof(t),"%u%%",accuracyPercent108(p));else snprintf(t,sizeof(t),"N/A");cn_text(t,x,678,28,0xe5dfce,1);
   snprintf(t,sizeof(t),"%u / %u",chapterHits108[p],chapterShots108[p]);cn_text(t,x,730,28,0xe5dfce,1);
   snprintf(t,sizeof(t),"%u",cn_usage.credits[slot][stage][p]);cn_text(t,x,782,28,0xe5dfce,1);
  }
  snprintf(t,sizeof(t),"COMBINED CHAPTER %u     GAME TOTAL %u",scoreP[0]+(players==2?scoreP[1]:0)-chapterBase[0]-(players==2?chapterBase[1]:0),scoreP[0]+(players==2?scoreP[1]:0));cn_text(t,960,849,25,0xc8cbbd,1);
  snprintf(t,sizeof(t),"CONTINUES USED %u",cn_usage.continues[slot][stage]);cn_text(t,960,903,28,0xe5dfce,1);
  cn_text("PULL TRIGGER TO CONTINUE",960,1015,28,0xfff0cc,1);return;
 }
 const char *title=state==FILEMENU?cn_active_name():state==SETUP?"NEW CASE":state==OPTIONS?"AUDIO OPTIONS":state==DELETEFILE?"DELETE CASE?":state==LOST?"MISSION FAILED":state==RESULTS?"CHAPTER COMPLETE":state==CREDITS?"CREDITS":"CBI CASE FILES";
 cn_menu_shell(title);char line[128];
 if(state==FILEMENU){snprintf(line,sizeof(line),"%s  /  %u AGENT%s",diffs[difficulty],players,players==1?"":"S");cn_text(line,960,700,30,0xdfd2b0,1);}
 if(state==RESULTS||state==LOST){cn_text(names[stage],960,390,31,0xe7ddc3,1);snprintf(line,sizeof(line),"BADGES %u/3     SCORE %u",countBadges(stage),scoreP[0]+scoreP[1]);cn_text(line,960,495,30,0xe5dfce,1);}
 if(state==CREDITS){
  const char *lines[]={"CONCEPT / DIRECTION / GAME DESIGN",CN_CREATOR_CREDIT,"DEVELOPMENT","Codex/ GPT","SFX: freesound.org","THANK YOU FOR PLAYING"};
  for(int i=0;i<6;i++)cn_text(lines[i],960,490+i*67,i==1||i==3?42:27,0xe8dfc8,1);
  cn_text("TRIGGER / START: TITLE",960,968,24,0xc8cbbd,1);return;
 }
 if(state==SETUP){
  cn_text(cn_active_name(),960,300,36,0xe5d9b8,1);
  const char *items[4]={cn_menu_labels[0],cn_menu_labels[1],cn_menu_labels[2],cn_menu_labels[3]};
  for(int n=0;n<4;n++){int y=510+n*100;cn_rect(360,y,1200,80,n==menuline?0x34433d:0x111e27,245);cn_rect(360,y,n==menuline?5:2,80,n==menuline?0xe5d0a1:0x5b6b64,255);cn_text(items[n],960,y+17,34,0xfff0cc,1);}

  cn_text("D-PAD: SELECT / CHANGE    TRIGGER / START: ACCEPT    RELOAD: BACK",960,974,22,0xcbd3c9,1);return;
 }
 unsigned count=cn_menu_count>8?8:cn_menu_count;
 for(unsigned n=0;n<count;n++){int cols=count>3?2:1,x=cols==2?520+(n%2)*880:960,y=(state==FILEMENU?775:580)+(n/cols)*112,w=cols==2?740:1080;
  cn_rect(x-w/2,y-8,w,84,n==menuline?0x34433d:0x111e27,240);cn_rect(x-w/2,y-8,n==menuline?5:2,84,n==menuline?0xe5d0a1:0x5b6b64,255);const char *label=cn_menu_labels[n];char chapter_label[96];if(state==FILEMENU&&n==0){unsigned ch=save.next[slot]<7?save.next[slot]:stage;snprintf(chapter_label,sizeof(chapter_label),"%s %s",save.checkpoint[slot]||save.bossGate[slot]?"CONTINUE":"START",names[ch]);label=chapter_label;}
  int size=32;while(size>20&&cn_text_width(label,size)>w-42)size--;cn_text(label,x,y+11,size,n==menuline?0xfff0cc:0xc4cec5,1);
 }
 cn_text("D-PAD: SELECT    TRIGGER / START: ACCEPT    RELOAD: BACK",960,state==FILEMENU?1015:974,23,0xcbd3c9,1);
}
static void cn_initials_draw(void){
 char title[96],entry[8];snprintf(title,sizeof(title),"AGENT %u INITIALS",initialsPlayer108+1);cn_menu_shell(title);
 snprintf(entry,sizeof(entry),"%c %c %c",initialsLen108?initialsEntry108[0]:'_',initialsLen108>1?initialsEntry108[1]:'_',initialsLen108>2?initialsEntry108[2]:'_');cn_text(entry,960,360,72,0xf2e5c0,1);
 for(unsigned n=0;n<29;n++){int x=430+n%6*210,y=525+n/6*84;char t[8];if(n<26){t[0]='A'+n;t[1]=0;}else snprintf(t,sizeof(t),"%s",n==26?"BKSP":n==27?"SPACE":"DONE");cn_rect(x-85,y,170,65,n==cn_initial_key?0x5a6756:0x14222b,245);cn_text(t,x,y+10,32,0xf3ead2,1);}
 cn_text("D-PAD: SELECT    TRIGGER: LETTER    START: DONE    RELOAD: ERASE",960,974,22,0xcbd3c9,1);
}
static void cn_feedback_draw(void){
 if(state!=PLAY)return;
 for(unsigned p=0;p<players;p++){
  int lost=continueWait[p],out=players==2&&retired[p]&&!hp[p],hurt=damageUntil[p]&&(s16)(damageUntil[p]-videoFrames)>0;
  if(!lost&&!hurt&&!out)continue;int x=players==1?960:p?1440:480;
  if(lost||out){
   const char *title=out?"OUT OF CREDITS":"LOST A CREDIT";
   int y=490,w=cn_text_width(title,39)+64,h=out?132:178;
   cn_rect(x-w/2,y-16,w,h,0x110b10,180);cn_rect(x-w/2,y-16,5,h,0xcf7461,240);
   cn_text(title,x,y,39,0xffdbc4,1);
   cn_text(out?"PLEASE WAIT":"PRESS RELOAD",x,y+62,32,0xe9e5d8,1);
   if(!out)cn_text("TO CONTINUE",x,y+108,32,0xe9e5d8,1);
  }else cn_frame("feedback-damaged",0,x-280,340,560,200,0,255,0);
 }
}
static void cn_dialogue_draw(void){
 const char *t=NULL;unsigned shown=0;
 if(state==STORY||state==INTRO){t=state==INTRO?opening[dialogPage]:dialogues[stage*9+dialogKind*3+dialogPage];shown=dialogShown;}
 else if(state==ENDING){t=endings[endingOffsets097[endingKind]+endingPage];shown=endingShown;}
 else if(state==TRANSFORM){t=transformLines[transformPage];shown=transformShown;}
 else if(state==REVEAL){t=resumeForm106?"VESPEROTH: No more human weakness!":stage==6?vesperTalk[bossIntroPage<3?bossIntroPage:0]:bossIntro096[stage];shown=stage==6&&!resumeForm106?bossTalkShown:strlen(t);}
 if(!t)return;char text[512];snprintf(text,sizeof(text),"%.*s",(int)shown,t);
 /* Original hard breaks are composed for a 256px display; reflow at HD width. */
 for(char *p=text;*p;p++)if(*p=='\n'){const char *next=t+(p-text)+1;while(*next==' ')next++;if(strncmp(next,"MERCER:",7)&&strncmp(next,"VALE:",5)&&strncmp(next,"VESPER:",7)&&strncmp(next,"VESPEROTH:",10))*p=' ';}
 int x=320,y=state==TRANSFORM||state==REVEAL?735:763,width=1280,height=state==TRANSFORM||state==REVEAL?43:50;char line[256]="",word[128];char *p=text;
 while(*p){if(*p=='\n'){if(line[0])cn_text(line,x,y,height,0xf1e8d3,0);line[0]=0;y+=height+14;p++;continue;}int n=0;while(*p&&*p!=' '&&*p!='\n'&&n<126)word[n++]=*p++;word[n]=0;while(*p==' ')p++;char candidate[384];snprintf(candidate,sizeof(candidate),"%s%s%s",line,line[0]?" ":"",word);
  if(line[0]&&cn_text_width(candidate,height)>width){cn_text(line,x,y,height,0xf1e8d3,0);y+=height+14;snprintf(line,sizeof(line),"%s",word);}else snprintf(line,sizeof(line),"%s",candidate);
 }
 if(line[0])cn_text(line,x,y,height,0xf1e8d3,0);
}
