static void cn_badge_size(int *w,int *h){NativeTexture *t=cn_image("props");*h=154;*w=133;if(t){int *b=t->bounds[3];*w=*h*(b[2]-b[0])/(b[3]-b[1]);}}
static void cn_badge_geometry(s16 cx,s16 cy){
 cn_badge_center[0]=cx;cn_badge_center[1]=cy;int w,h;cn_badge_size(&w,&h);int centerx=cn_x(cx),centery=cn_y(cy),left=centerx-w/2,right=left+w,top=centery-h/2;
 NativeTexture *t=cn_image("props");if(t){int *b=t->bounds[3],cw=t->w/t->cols,ch=t->h/t->rows,ox=3*cw,oy=0;int row=(b[1]+b[3])/2,l=b[0],r=b[2]-1;
  while(l<r&&(t->pixels[(oy+row)*t->w+ox+l]>>24)<96)l++;while(r>l&&(t->pixels[(oy+row)*t->w+ox+r]>>24)<96)r--;
  left=centerx-w/2+(l-b[0])*w/(b[2]-b[0]);right=centerx-w/2+(r+1-b[0])*w/(b[2]-b[0]);
  int col=(b[0]+b[2])/2,y=b[1];while(y<b[3]-1&&(t->pixels[(oy+y)*t->w+ox+col]>>24)<96)y++;top=centery-h/2+(y-b[1])*h/(b[3]-b[1]);
 }
 badgeTargetX106[0]=(s16)lrint((left-29)*2.0/15);badgeTargetY106[0]=cy;
 badgeTargetX106[1]=(s16)lrint((right+29)*2.0/15);badgeTargetY106[1]=cy;
 badgeTargetX106[2]=cx;badgeTargetY106[2]=(s16)lrint((top-29)*28.0/135);
}
static void cn_badge_mini(int x,int y,int h,int collected){int w,bh;cn_badge_size(&w,&bh);w=w*h/bh;cn_frame("props",3,x-w/2,y-h/2,w,h,0,collected?255:75,collected?0:0x90070d13);}
static void cn_badge_draw(unsigned i){
 itemPosition(0,i);NativeBody *q=cn_badges+i;q->valid=0;if((chaseActive&&!itemSize)||(!chaseActive&&i==2&&camera<152))return;cn_badge_depth[i]=itemY+32;int x,y;double scale;cn_badge_location(i,&x,&y,&scale);
 if(!cn_badge_crates[i]){NativeTexture *t=cn_image("props");int *a=t?t->bounds[0]:NULL;int w=168*scale,h=a?w*(a[3]-a[1])/(a[2]-a[0]):175*scale;cn_body_frame(q,"props",0,x,y+(int)(105*scale),w,h,0);return;}
 if(badgeActive106==i){x=cn_x(cn_badge_center[0]);y=cn_y(cn_badge_center[1]);scale=1;}
 int w,h;cn_badge_size(&w,&h);w*=scale;h*=scale;cn_body_frame(q,"props",3,x,y+h/2,w,h,0);
}
static void cn_chapters_draw(void){
 unsigned list[7],n=0;for(unsigned c=0;c<7;c++)if(save.clear[slot]&(1<<c))list[n++]=c;
 cn_menu_shell("CLOSED CASES");
 if(!n)cn_text("NO CLOSED CASES YET",960,625,35,0xd8dfd2,1);
 for(unsigned r=0;r<4&&chapterPage+r<n;r++){
  unsigned c=list[chapterPage+r];int y=495+r*105,selected=chapterPage+r==menuline;
  cn_rect(220,y,1480,93,selected?0x304239:0x0e1d27,245);if(selected)cn_rect(220,y,5,93,0xe8d39f,255);
  char s[96];snprintf(s,sizeof(s),"%u  %s",c+1,names[c]);cn_text(s,265,y+26,29,0xe8eada,0);
  for(unsigned b=0;b<3;b++){int got=c<5?(save.badges[slot]>>(c*3+b))&1:(save.badgesHi[slot]>>((c-5)*3+b))&1;cn_badge_mini(1460+b*75,y+46,55,got);}
 }
 cn_text("D-PAD: BROWSE    TRIGGER / START: PLAY    RELOAD: BACK",960,974,23,0xd7dfd0,1);

}

static void cn_title_draw(void){cn_rect(640,915,640,132,0x040a10,175);cn_rect(640,915,640,2,0xb27e40,230);cn_rect(640,1045,640,2,0xb27e40,230);cn_text("PRESS START",960,929,35,0xf2ead6,1);cn_text("SELECT / MINUS: LEADERBOARD",960,998,22,0xbfc9b6,1);cn_text("v" CN_VERSION,1830,1031,20,0x9dab9d,1);}

static void cn_health_draw(int x,int y,int size,unsigned type){int half=type==3;cn_frame("props",2,x-size/2,y-size/2,size,size,0,255,half?0x4022b5a1:type==4?0x303c75a0:0);cn_text(half?"1/2 HP":type==4?"1/4 HP":"1/3 HP",x,y+size/2+2,20,0xf0ebce,1);}
