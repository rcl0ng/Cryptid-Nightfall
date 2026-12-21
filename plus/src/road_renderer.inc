/* Original road sample, curve and projection tables; new material artwork. */
static u32 cn_road_fog(u32 color,int fog){return ((((color>>16)&255)*fog/255)<<16)|((((color>>8)&255)*fog/255)<<8)|((color&255)*fog/255);}
static void cn_road_draw(void){
 NativeTexture *sky=cn_image("highway-sky"),*m=cn_image("road-materials");
 if(sky)cn_blit(sky,0,0,sky->w,sky->h,0,0,CN_W,cn_y(96),0,255,0);
 int cinema=(state==BOSSDEATH)||(state==COMPLETE106&&completeNext106==2);
 double travel=roadY;if(cinema){double t=cn_clamp(deathClock-90,0,390),v=1-t/390;travel=roadY+2*t*t/390;}
 /* Two-pixel material samples, projected with fixed-point increments.
  * Actors, sky, HUD and effects remain full-resolution. */
 for(int y=cn_y(96);y<CN_H;y+=2){
  double j=(double)y*28/135-96;int row=cn_clamp((int)j,0,94),next=row+1;double a=fmax(0,j-row);
  double scale=roadScale096[row]+(roadScale096[next]-roadScale096[row])*a;
  int curve=cinema?0:roadCurve085[(cn_clamp(roadBend,-24,24)+24)*96+row];
  int sample=roadSample096[row]+(roadSample096[next]-roadSample096[row])*a,v=((int)travel+sample)&1023;
  int fog=90+165*row/95,cw=m?m->w/2:512,ch=m?m->h/2:512,ty=(v%128)*ch/128;
  /* Shade the three repeating 128-sample material strips once per row.
   * The screen loop reuses exact colors instead of repeating texture/fog math. */
  u32 colors[3][128];
  for(int part=0;part<3;part++)for(int q=0;q<128;q++){
   u32 color=m?m->pixels[(part/2*ch+ty)*m->w+part%2*cw+q*cw/128]&0xffffff:part==0?0x252b2e:part==2?0x363b3a:0x142724;
   colors[part][q]=cn_road_fog(color,fog);
  }
  u32 edge=cn_road_fog(0xa6ada4,fog),stripe=cn_road_fog(0xb8a25b,fog);
  int64_t u=(int64_t)((512+(-128-curve)*scale/256)*65536),du=(int64_t)(2.0*2/15*scale/256*65536);
  for(int x=0;x<CN_W;x+=2,u+=du){
   int ui=u>>16,part=ui>=450&&ui<574?0:ui>=440&&ui<584?2:1;u32 color=colors[part][ui&127];
   if((ui>=448&&ui<450)||(ui>=574&&ui<576))color=edge;
   else if((ui>=507&&ui<510&&(v<640||(v%128)<40))||(ui>=514&&ui<517&&(v>=320||(v%128)<40)))color=stripe;
   native_video[y*CN_W+x]=native_video[y*CN_W+x+1]=color;
   if(y+1<CN_H)native_video[(y+1)*CN_W+x]=native_video[(y+1)*CN_W+x+1]=color;
  }
 }

}
static NativeBody cn_road_bodies[8];static int cn_road_depth[8],cn_road_count;
static void cn_road_prop(s16 relative,unsigned variant,unsigned side,int sign){
 if(relative<roadSample096[0]||relative>roadSample096[95])return;int j=roadIndex085[relative-roadSample096[0]],curve=roadCurve085[(cn_clamp(roadBend,-24,24)+24)*96+j],off=sign?roadSignOff085[j]:roadTreeOff085[j];
 int x=cn_x(128+curve+(side?off:-off)),y=cn_y(96+j),h=sign?70+j*2:115+j*5,w=sign?h*3/4:h*4/5;
 if(cn_road_count>=8)return;NativeTexture *t=cn_image("roadside");int f=sign?8+variant%4:variant%8;if(t){int *a=t->bounds[f];w=h*(a[2]-a[0])/(a[3]-a[1]);}NativeBody *b=cn_road_bodies+cn_road_count;memset(b,0,sizeof(*b));strcpy(b->texture,"roadside");b->x=x-w/2;b->y=y-h;b->w=w;b->h=h;b->frame=f;b->valid=1;cn_road_depth[cn_road_count++]=96+j;
}
static void cn_road_props_collect(void){cn_road_count=0;
 for(int pass=0;pass<2;pass++)for(int i=0;i<4;i++){s16 q=(((roadFrames&255)*4+i*256)&1023)+roadSample096[0];if((q>180)==pass)cn_road_prop(q,i+section*2,i&1,0);}
 if(section&&camera>=176&&!forestSeen096){forestSeen096=1;forestBorn096=roadFrames;}
 if(forestSeen096)for(int i=0;i<2;i++){unsigned age=(u16)(roadFrames-forestBorn096);if(age>=i*64)cn_road_prop(((age-i*64)%128)*4+roadSample096[0],6+i,i,0);}
 for(int i=0;i<2;i++){if(!signSeen096[i]&&!boss&&camera>=(i?208:88)){signSeen096[i]=1;signBorn096[i]=roadFrames;signCount096++;}if(signSeen096[i]==1){s16 q=(u16)(roadFrames-signBorn096[i])*4+roadSample096[0];if(q>roadSample096[95])signSeen096[i]=2;else cn_road_prop(q,i,i&1,1);}}
}
static int cn_entrance_geometry[6];
static int cn_road_width_at(int floor){
 double row=fmax(0,fmin(94,(double)floor*28/135-96));int j=(int)row;double scale=roadScale096[j]+(roadScale096[j+1]-roadScale096[j])*(row-j);
 return (int)(245760/scale);
}
static void cn_entrance_draw(void){
 int t=state==COMPLETE106?600:deathClock,horizon=cn_y(96),stop=CN_BOTTOM-130;
 double p=cn_clamp(t-90,0,390)/390.0,travel=p*p*(3-2*p),reveal=fmin(1,p/.45);
 int roadFloor=horizon+(stop-horizon)*travel,w=cn_road_width_at(roadFloor),x=960-w/2;
 NativeTexture *tex=cn_image("bunker-entry");if(!tex)return;
 int *b=tex->bounds[0],bw=b[2]-b[0],bh=b[3]-b[1],h=w*bh/bw;
 int floor=roadFloor+(int)(h*(1-reveal)*.8),y=floor-h;
 cn_entrance_geometry[0]=x;cn_entrance_geometry[1]=y;cn_entrance_geometry[2]=w;cn_entrance_geometry[3]=h;cn_entrance_geometry[4]=roadFloor;cn_entrance_geometry[5]=horizon;
 cn_clip_bottom=roadFloor;
 cn_frame("bunker-entry",0,x,y,w,h,0,255,0);
 NativeTexture *door=cn_image("entrance-00");double opened=cn_clamp(t-330,0,210)/210.0;opened=opened*opened*(3-2*opened);
 int doorX=x+w*369/1000,doorY=y+h*537/1000,doorW=w*259/1000,doorH=h*445/1000,half=(doorW+1)/2,shift=(half+3)*opened;
 if(door&&opened<1){
  cn_clip_left=doorX;cn_clip_right=doorX+doorW;cn_clip_top=doorY;
  cn_blit(door,124,249,66,104,doorX-shift,doorY,half,doorH,0,255,0);
  cn_blit(door,190,249,66,104,doorX+half+shift,doorY,half,doorH,0,255,0);
 }
 cn_clip_bottom=CN_H;cn_clip_top=cn_clip_left=0;cn_clip_right=CN_W;
 int wf=cn_clamp(t*16/150,0,15),ww=520,wh=210,wx=cn_clamp(1000+t*2,1000,1600),wy=t<150?260+t*3:CN_BOTTOM-wh-20;
 cn_frame("ufo-crash",wf,wx-ww/2,wy,ww,wh,0,255,0);cn_boss_smoke(wx,wy+wh/2,ww/2);
}

static void cn_road_prop_draw(unsigned i){if(i>=(unsigned)cn_road_count)return;NativeBody *b=cn_road_bodies+i;cn_frame(b->texture,b->frame,b->x,b->y,b->w,b->h,0,255,0);}
static int cn_road_occluded(unsigned i,s16 x,s16 y){int depth=floorDepth103(i);for(int j=0;j<cn_road_count;j++)if(cn_road_depth[j]>depth&&cn_body_hit(cn_road_bodies+j,x,y,0))return 1;for(int j=0;j<8;j++)if(cn_supply_depth[j]>depth&&cn_body_hit(cn_supplies+j,x,y,0))return 1;return 0;}
