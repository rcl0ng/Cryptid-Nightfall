/* HD boss playback uses source poses for mechanics and a native visual clock. */
static NativeBody cn_boss_body;
static void cn_target_layout(void){
 NativeBody *b=&cn_boss_body;int x=b->valid?b->x:cn_x(bx+16)-200,y=b->valid?b->y:cn_y(by)-180,w=b->valid?b->w:400,h=b->valid?b->h:400;
 for(unsigned i=0;i<targetCount097;i++){double px=.5,py=.35;
  if(targetCount097==2)px=i?.78:.22;
  else if(targetCount097==3){if(i<2)px=i?.78:.22;else py=.72;}
  else{px=(i&1)?.73:.27;py=i>=2?.67:.28;}
  int tx=cn_clamp(x+w*px,55,1865),ty=cn_clamp(y+h*py,CN_TOP+55,CN_BOTTOM-55);
  targetX097[i]=(s16)lrint(tx*2.0/15);targetY097[i]=(s16)lrint(ty*28.0/135);targetHave103[i]=0;
 }
}
static int cn_boss_center(void){if(state==PLAY&&cn_boss_walk_tick!=65535){unsigned t=cn_boss_walk_tick;return 600+(int)((t<360?t:720-t)*2.5);}return cn_x(bx+16);}
static int cn_ufo_beam_x(unsigned elapsed){double t=fmax(0,fmin(1,((int)elapsed-20)/64.0));t=t*t*(3-2*t);return 100+(int)(1720*t);}
static void cn_boss_badge_begin(unsigned p){
 cn_boss_badge[stage]=2;cn_badge_crates[2]=1;badgeOpen[2]=0;u16 old=boss;boss=0;badgeTouchOriginalPlus(p,2);boss=old;cn_badge_geometry(35,157);badgeMapShown106=badgeReady107=1;badgePublished106=12;
}
static void cn_boss_badge_step(void){
 if(!boss||stage>6||(stage==6&&!vesperForm))return;
 if(badgeCollected(2)){cn_boss_badge[stage]=3;return;}
 if(cn_boss_badge[stage]==0&&bossHP&&bossHP<=bossMaxHP/2){cn_boss_badge[stage]=1;badgeOpen[2]=0;badgeStage104[2]=0;cn_badge_crates[2]=0;}
 if(cn_boss_badge[stage]==4&&!targetState097&&!sweepActive102)cn_boss_badge_begin(0);
 if(cn_boss_badge[stage]==2&&badgeActive106!=2)cn_boss_badge[stage]=3;
}
static void cn_boss_badge_draw(void){
 NativeBody *b=cn_badges+2;b->valid=0;if(state!=PLAY||!boss||badgeCollected(2))return;
 if(cn_boss_badge[stage]==1)cn_body_frame(b,"props",0,265,835,150,170,0);
 else if(cn_boss_badge[stage]==4||(cn_boss_badge[stage]==2&&badgeActive106==2)){cn_badge_geometry(35,157);int w,h;cn_badge_size(&w,&h);cn_body_frame(b,"props",3,cn_x(35),cn_y(157)+h/2,w,h,0);if(cn_boss_badge[stage]==4)cn_arc(cn_x(35),cn_y(157),90,0,6.2831853,0xc3c9c3,2,110);}
}
static int cn_boss_badge_hit(unsigned p){
 if(!boss||state!=PLAY)return 0;
 if(cn_boss_badge[stage]==2&&badgeActive106==2)return badgeHit106(p);
 if(cn_boss_badge[stage]!=1||!cn_body_hit(cn_badges+2,ax[p],ay[p],0))return 0;
 cn_boss_badge_begin(p);
 if(shotActive108)shotTouched108=1;hits[p]++;sound(7);return 1;
}
static void cn_melt_capture(void){cn_melt_w=cn_boss_body.w;cn_melt_h=cn_boss_body.h;cn_melt_x=cn_boss_body.x+cn_boss_body.w/2;cn_melt_floor=cn_boss_body.y+cn_boss_body.h;}
static int cn_body_hit(NativeBody *b,int x,int y,int flip){
 if(!b->valid||b->w<1||b->h<1||(b->clip_y&&cn_y(y)>=b->clip_y))return 0;x=cn_x(x)-b->x;y=cn_y(y)-b->y;if(x<0||y<0||x>=b->w||y>=b->h)return 0;
 NativeTexture *t=cn_image(b->texture);if(!t)return 0;int *a=t->bounds[b->frame],sx=x*(a[2]-a[0])/b->w,sy=y*(a[3]-a[1])/b->h;if(flip)sx=a[2]-a[0]-sx-1;
 sx+=a[0]+b->frame%t->cols*(t->w/t->cols);sy+=a[1]+b->frame/t->cols*(t->h/t->rows);return (t->pixels[sy*t->w+sx]>>24)>48;
}
static u16 cn_boss_hit(s16 x,s16 y){return cn_body_hit(&cn_boss_body,x,y,0);}
static s16 cn_boss_hand(unsigned hand,unsigned axis){
 NativeBody *q=&cn_boss_body;if(!q->valid)return axis?by:bx;unsigned f=frameShown==NO_FRAME?stage*64:frameShown,k=f/64;if(k>7)k=7;u8 *b=poseBounds098(k,f%64),*a=(u8 *)&handAnchors100+(k*64+f%64)*4;
 int low=b[axis],high=b[axis+2],anchor=a[(hand&1)*2+axis];double p=high>low?(double)(anchor-low)/(high-low):.5;p=fmax(-.1,fmin(1.1,p));return axis?(q->y+(int)(q->h*p))*28/135:(q->x+(int)(q->w*p))*2/15;
}
static void cn_cell_frame(const char *name,int frame,int x,int y,int size){NativeTexture *t=cn_image(name);if(!t)return;int w=t->w/t->cols,h=t->h/t->rows;cn_blit(t,frame%t->cols*w,frame/t->cols*h,w,h,x,y,size,size,0,255,0);}
static void cn_boss_smoke(int x,int y,int width){
 for(int j=0;j<24;j++){int age=(native_frame*2+j*23)%210,xx=x-width/2+(j*131)%width+(int)(sin((native_frame+j*17)*.035)*22);cn_ellipse(xx,y-age,20+age/3,15+age/4,0x79827e,(210-age)*150/210);}
}
/* Composite the glow layers once, then blend each covered screen pixel once. */
static u32 cn_beam_over(u32 top,unsigned a,u32 below,unsigned b,unsigned *alpha){
 unsigned behind=(b*(255-a)+127)/255,total=a+behind;*alpha=total;if(!total)return 0;u32 out=0;
 for(unsigned shift=0;shift<=16;shift+=8)out|=((((top>>shift&255)*a+(below>>shift&255)*behind+total/2)/total)&255)<<shift;
 return out;
}
static void cn_beam_span(int y,int lo,int hi,u32 color,unsigned a){
 lo=cn_clamp(lo,0,CN_W);hi=cn_clamp(hi,0,CN_W);if(lo>=hi||!a)return;
 u32 *p=native_video+y*CN_W+lo;unsigned inv=255-a,rr=(color>>16&255)*a+127,gg=(color>>8&255)*a+127,bb=(color&255)*a+127;
 for(int x=lo;x<hi;x++,p++){u32 d=*p;*p=(((rr+(d>>16&255)*inv)/255)<<16)|(((gg+(d>>8&255)*inv)/255)<<8)|((bb+(d&255)*inv)/255);}
}
static void cn_ufo_beam_draw(int center,int origin,int tip,double fade){
 unsigned outer=80*fade,inner,core;u32 mid=cn_beam_over(0x87efff,150*fade,0x3fc6df,outer,&inner),bright=cn_beam_over(0xe7ffff,235*fade,mid,inner,&core);
 for(int y=cn_clamp(origin,CN_TOP,CN_BOTTOM);y<CN_BOTTOM;y++){
  double t=(double)(y-origin)/(CN_BOTTOM-origin);int x=center+(tip-center)*t,half=12+115*t,left=x-half,right=x+half,cl=x-half/4,cr=cl+half/2+2;
  cn_beam_span(y,left-28,left,0x3fc6df,outer);cn_beam_span(y,left,cl,mid,inner);cn_beam_span(y,cl,cr,bright,core);cn_beam_span(y,cr,right,mid,inner);cn_beam_span(y,right,right+28,0x3fc6df,outer);
 }
}
static void cn_boss_draw(void){
 NativeBody *q=&cn_boss_body;q->valid=0;if(!boss||frameShown==NO_FRAME)return;
 unsigned k=stage==6&&vesperForm?7:stage,f=frameShown&63,elapsed=(u16)(videoFrames-bossVisibleSince063);int h=k==7?560:k==6?470:k==5?215:430,ground=k==5?cn_y(by+34):cn_y(by+48),center=cn_boss_center(),key=f<16?f:0;
 if(k==5&&state==PLAY&&!sweepActive102)ground+=(int)(sin(native_frame*.025)*9);
 char id[48];snprintf(id,sizeof(id),"boss-%02u-%s",k,elapsed>=3?"extra":"main");
 if(f>=8&&f<16){key=4+(f-8);snprintf(id,sizeof(id),"boss-%02u-special",k);}
 if(f>=16&&f<32){key=4+(f-16)*7/16;snprintf(id,sizeof(id),"boss-%02u-special",k);}
 if(f>=35&&f<=37){key=8+f-35;snprintf(id,sizeof(id),"boss-%02u-special",k);}
 if(f>=32&&f<=34){key=elapsed>=4?19+f-32:f-32;snprintf(id,sizeof(id),"boss-%02u-%s",k,elapsed>=4?"extra":"special");}
 if(f==38||f==39){key=22+(f-38);snprintf(id,sizeof(id),"boss-%02u-extra",k);}
 if(f>=40&&f<=42){key=elapsed>=3?16+f-40:11+f-40;snprintf(id,sizeof(id),"boss-%02u-%s",k,elapsed>=3?"extra":"special");}
 if(state==REVEAL||(state==PLAY&&!targetState097&&!sweepActive102&&bphase==1)){unsigned step=state==REVEAL?(sceneclock/10)%16:k==5?(native_frame/7)%16:(cn_boss_stride>>12)&15;key=step/2;snprintf(id,sizeof(id),"boss-%02u-%s",k,step&1?"extra":"main");}
 if((state==FAKEOUT)||(state==TRANSFORM&&!morphDone)){
  unsigned pose;if(state==FAKEOUT)pose=15-cn_clamp((deathFrame098-24)*2+cn_clamp(elapsed/5,0,1),0,15);
  else pose=transformPage==0?0:cn_clamp(morphStep*3+morphHold*3/8,0,47);
  snprintf(id,sizeof(id),"morph-%02u",pose/16);cn_cell_frame(id,pose%16,center-310,ground-620,620);return;
 }
 if(state==BOSSDEATH){
  if(stage==5)return;key=14+(deathClock>=180);snprintf(id,sizeof(id),"boss-%02u-special",k);
  if(cn_melt_h>0){h=cn_clamp(cn_melt_h*(330-deathClock)/330,4,cn_melt_h);center=cn_melt_x;ground=cn_melt_floor;}else h=cn_clamp(h*(330-deathClock)/330,4,h);
 }
 double sweep=0;if(sweepActive102==2){
  double p=fmin(1,cn_sweep_elapsed/99.0);sweep=sin(p*3.14159265);center=(int)(center+(960-center)*sweep);ground+=(int)(((k==5?480:CN_BOTTOM-14)-ground)*sweep);h=k==5?215:h+(int)(220*sweep);if(h>750)h=750;
  if(k==5){snprintf(id,sizeof(id),"boss-%02u-main",k);key=(native_frame/6)%8;}else{snprintf(id,sizeof(id),"boss-%02u-sweep",k);key=cn_clamp(sweepDisplay102,0,23);}
 }
 int x,y,w;
 if(state==BOSSDEATH&&stage!=5&&cn_melt_w>0){w=cn_melt_w;x=cn_melt_x-w/2;y=ground-h;cn_body_frame(q,id,key,x+w/2,ground,w,h,0);}
 else{cn_breath_active=state==PLAY&&targetState097==1&&k!=5;cn_breath_phase=sin(native_frame*6.283185307/150.0);cn_registered(q,id,key,center,ground,h,0,255,bossFlash?0x80fff5cb:0);cn_breath_active=0;x=q->x;y=q->y;w=q->w;h=q->h;}
 q->valid=state==PLAY&&!sweepActive102;
 if(sweepActive102==2&&(k==5||sweep>.05)){
  if(k==5){int origin=y+h-10,tip=cn_ufo_beam_x(cn_sweep_elapsed);double fade=cn_sweep_elapsed>84?(100-cn_sweep_elapsed)/16.0:1;
   cn_ellipse(center,origin,18+cn_clamp(cn_sweep_elapsed,0,20)*2,8,0xb9fbff,220);
   cn_arc(center,origin,24+cn_clamp(cn_sweep_elapsed,0,20),0,native_frame*.2,0x70edff,3,230);
   if(cn_sweep_elapsed>=20){cn_ufo_beam_draw(center,origin,tip,fade);
    if(cn_sweep_elapsed<=85){cn_ufo_visible_x=tip;cn_ufo_visible_frame=videoFrames;}
   }
  }
  else {int rx=250+(int)(620*sweep),ry=70+(int)(100*sweep),cy=cn_clamp(y+h/2,CN_TOP+180,CN_BOTTOM-160);double start=-.5+cn_sweep_elapsed*.025;
   for(int j=0;j<3;j++){double a=start+j*.15;int px=960+cos(a)*rx,py=cy+sin(a)*ry;for(int z=1;z<=90;z++){double b=a+z*4.5/90;int nx=960+cos(b)*rx,ny=cy+sin(b)*ry;cn_line(px,py,nx,ny,k==7?0xeccbd0:0xe6d3ad,j?3:9,(unsigned)(sweep*(j?120:210)));px=nx;py=ny;}}}
 }
 if(state==PLAY&&targetState097==1&&k==5)cn_ellipse(center,y+h-8,12+(int)(3*sin(native_frame*.05236)),4,0xa5e9ee,150);
 if(state==BOSSDEATH)cn_boss_smoke(center,ground-10,w>60?w:60);
 if(state==PLAY&&!sweepActive102&&!targetState097&&(bphase==1||bphase==4)){partx=(x+w*(35+weak*15)/100)*2/15;party=(y+h*45/100)*28/135;}
 if(state==PLAY&&!sweepActive102){int bw=400,bx=cn_clamp(center-bw/2,10,CN_W-bw-10),by=cn_clamp(y-22,CN_TOP+5,CN_BOTTOM-20);cn_rect(bx-3,by-3,bw+6,15,0x060a0d,255);cn_rect(bx,by,bw,9,0x5c635d,255);cn_rect(bx,by,bw*bossHP/(bossMaxHP?bossMaxHP:1),9,0x49c37b,255);}
}
