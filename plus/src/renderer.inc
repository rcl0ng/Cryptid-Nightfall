/* Native HD drawing; no SNES framebuffer or graphics hardware is emulated. */
#define STB_IMAGE_IMPLEMENTATION
#define STBI_ONLY_PNG
#define STBI_ONLY_JPEG
#define STBI_NO_HDR
#define STBI_NO_LINEAR
#include "stb_image.h"
#include "font_widths.inc"
#define CN_W 1920
#define CN_H 1080
#define CN_TOP 150
#define CN_BOTTOM 950
typedef struct {char id[64];u32 *pixels;int w,h,cols,rows,failed;unsigned age;int bounds[48][4],reference_h;} NativeTexture;
static NativeTexture cn_textures[28];static unsigned cn_texture_age;
typedef struct {int x,y,w,h,frame,valid,clip_y;char texture[48];} NativeBody;
static NativeBody cn_bodies[4];
static int cn_clip_bottom=CN_H;
static int cn_body_hit(NativeBody *b,int x,int y,int flip);
static int cn_x(s16 x){return x*15/2;}static int cn_y(s16 y){return y*135/28;}
static int cn_clamp(int n,int lo,int hi){return n<lo?lo:n>hi?hi:n;}
static void cn_pixel(int x,int y,u32 c,unsigned a){if((unsigned)x>=CN_W||(unsigned)y>=CN_H||!a)return;u32 *d=native_video+y*CN_W+x;if(a>=255){*d=c&0xffffff;return;}unsigned r=((c>>16&255)*a+(*d>>16&255)*(255-a)+127)/255,g=((c>>8&255)*a+(*d>>8&255)*(255-a)+127)/255,b=((c&255)*a+(*d&255)*(255-a)+127)/255;*d=(r<<16)|(g<<8)|b;}
static void cn_rect(int x,int y,int w,int h,u32 c,unsigned a){int x0=cn_clamp(x,0,CN_W),x1=cn_clamp(x+w,0,CN_W),y0=cn_clamp(y,0,CN_H),y1=cn_clamp(y+h,0,CN_H);for(int yy=y0;yy<y1;yy++)for(int xx=x0;xx<x1;xx++)cn_pixel(xx,yy,c,a);}
static void cn_line(int x0,int y0,int x1,int y1,u32 c,int width,unsigned a){int dx=abs(x1-x0),sx=x0<x1?1:-1,dy=-abs(y1-y0),sy=y0<y1?1:-1,err=dx+dy;for(;;){cn_rect(x0-width/2,y0-width/2,width,width,c,a);if(x0==x1&&y0==y1)break;int e=err*2;if(e>=dy){err+=dy;x0+=sx;}if(e<=dx){err+=dx;y0+=sy;}}}
static void cn_ellipse(int x,int y,int rx,int ry,u32 c,unsigned a){if(rx<1||ry<1)return;for(int yy=-ry;yy<=ry;yy++){int h=rx*sqrt(fmax(0,1.0-(double)yy*yy/(ry*ry)));cn_rect(x-h,y+yy,h*2+1,1,c,a);}}
static void cn_arc(int x,int y,int r,double start,double end,u32 c,int width,unsigned a){int px=x+cos(start)*r,py=y+sin(start)*r,n=fabs(end-start)*r/3+1;for(int i=1;i<=n;i++){double t=start+(end-start)*i/n;int xx=x+cos(t)*r,yy=y+sin(t)*r;cn_line(px,py,xx,yy,c,width,a);px=xx;py=yy;}}
static void cn_bounds(NativeTexture *t){int cw=t->w/t->cols,ch=t->h/t->rows;for(int f=0;f<t->cols*t->rows&&f<48;f++){int ox=f%t->cols*cw,oy=f/t->cols*ch,*b=t->bounds[f];b[0]=cw;b[1]=ch;b[2]=b[3]=0;for(int y=0;y<ch;y++)for(int x=0;x<cw;x++)if((t->pixels[(oy+y)*t->w+ox+x]>>24)>16){if(x<b[0])b[0]=x;if(y<b[1])b[1]=y;if(x+1>b[2])b[2]=x+1;if(y+1>b[3])b[3]=y+1;}if(b[2]<=b[0]||b[3]<=b[1]){b[0]=b[1]=0;b[2]=cw;b[3]=ch;}}}
static NativeTexture *cn_image(const char *id){
 NativeTexture *t=NULL;for(int i=0;i<28;i++)if(!strcmp(cn_textures[i].id,id)){cn_textures[i].age=++cn_texture_age;return cn_textures[i].failed?NULL:cn_textures+i;}
 for(int i=0;i<28;i++)if(!cn_textures[i].id[0]||!t||cn_textures[i].age<t->age)t=cn_textures+i;
 free(t->pixels);memset(t,0,sizeof(*t));snprintf(t->id,sizeof(t->id),"%s",id);t->age=++cn_texture_age;t->cols=t->rows=1;
 char path[4352];int c;snprintf(path,sizeof(path),"%s/art/%s.jpg",native_asset_root,id);u8 *rgb=stbi_load(path,&t->w,&t->h,&c,3),*rgba=NULL,*a=NULL;
 if(rgb){int aw,ah;snprintf(path,sizeof(path),"%s/art/%s.alpha.png",native_asset_root,id);a=stbi_load(path,&aw,&ah,&c,1);if(a&&(aw!=t->w||ah!=t->h)){stbi_image_free(a);a=NULL;}}
 else{snprintf(path,sizeof(path),"%s/art/%s.png",native_asset_root,id);rgba=stbi_load(path,&t->w,&t->h,&c,4);}
 if(!rgb&&!rgba){t->failed=1;native_failed_assets++;if(native_log.log)native_log.log(RETRO_LOG_ERROR,"Missing Plus artwork: %s\n",id);return NULL;}
 t->pixels=malloc((size_t)t->w*t->h*4);if(!t->pixels){t->failed=1;native_failed_assets++;stbi_image_free(rgb);stbi_image_free(rgba);stbi_image_free(a);return NULL;}
 for(size_t i=0;i<(size_t)t->w*t->h;i++){unsigned al=rgba?rgba[i*4+3]:a?a[i]:255;u8 *p=rgba?rgba+i*4:rgb+i*3;t->pixels[i]=(al<<24)|(p[0]<<16)|(p[1]<<8)|p[2];}stbi_image_free(rgb);stbi_image_free(rgba);stbi_image_free(a);
 if(!strncmp(id,"enemy-",6)||!strncmp(id,"boss-",5)||!strncmp(id,"props",5)||!strncmp(id,"effects",7)||!strncmp(id,"weapons",7)){t->cols=t->rows=4;if(strstr(id,"-sweep")||(!strncmp(id,"boss-",5)&&strstr(id,"-extra"))){t->cols=6;t->rows=4;}}
 if(!strncmp(id,"morph-",6)||!strncmp(id,"entrance-",9)||!strcmp(id,"guard-slide")||!strcmp(id,"water")||!strcmp(id,"roadside")||!strcmp(id,"ufo-crash")||!strcmp(id,"highway-saucer")){t->cols=t->rows=4;}
 if(!strcmp(id,"road-materials")){t->cols=t->rows=2;}
 /* Enemy 04 switches facing halfway through both source walk banks. Normalize
 * those cells before bounds/hit detection are computed; attacks stay frontal. */
 if(!strcmp(id,"enemy-04")||!strcmp(id,"enemy-04-extra")){int cw=t->w/4,ch=t->h/4;for(int f=4;f<8;f++)for(int y=0;y<ch;y++)for(int x=0;x<cw/2;x++){int a=(f/4*ch+y)*t->w+(f%4*cw+x),b=(f/4*ch+y)*t->w+f%4*cw+cw-1-x;u32 v=t->pixels[a];t->pixels[a]=t->pixels[b];t->pixels[b]=v;}}
 if(!strcmp(id,"font")){t->cols=16;t->rows=6;}if(!strcmp(id,"score-digits")){t->cols=12;t->rows=1;}cn_bounds(t);int heights[16],limit=(!strncmp(id,"enemy-",6)||!strncmp(id,"boss-",5))?8:16,count=t->cols*t->rows<limit?t->cols*t->rows:limit;for(int j=0;j<count;j++)heights[j]=t->bounds[j][3]-t->bounds[j][1];for(int j=1;j<count;j++){int v=heights[j],i=j;while(i&&heights[i-1]>v){heights[i]=heights[i-1];i--;}heights[i]=v;}t->reference_h=count?heights[count/2]:t->h;if(!strcmp(id,"guard-slide"))t->reference_h=t->bounds[0][3]-t->bounds[0][1];return t;
}
static void cn_blit(NativeTexture *t,int sx,int sy,int sw,int sh,int x,int y,int w,int h,int flip,unsigned opacity,u32 tint){
 if(!t||w<1||h<1||sw<1||sh<1)return;int x0=cn_clamp(x,0,CN_W),x1=cn_clamp(x+w,0,CN_W),y0=cn_clamp(y,0,CN_H),y1=cn_clamp(y+h,0,cn_clip_bottom);int effect=!strcmp(t->id,"effects");int64_t dx=((int64_t)sw<<16)/w,dy=((int64_t)sh<<16)/h;
 for(int yy=y0;yy<y1;yy++){int syy=sy+(((int64_t)(yy-y)*dy)>>16);double breath=cn_breath_active?cn_breath_phase:0;double row=(double)(yy-y)/h,weight=cn_breath_active&&row<.65?sin(row*3.14159265/.65):0;if((unsigned)syy>=(unsigned)t->h)continue;int64_t u=(int64_t)(x0-x)*dx;for(int xx=x0;xx<x1;xx++,u+=dx){int ix=u>>16;unsigned breath_lerp=0;if(cn_breath_active&&weight>0){double stretch=1-.006*(1-breath)*weight,fx=sw*.5+((double)u/65536-sw*.5)/stretch;ix=(int)floor(fx);breath_lerp=(unsigned)((fx-ix)*256);}if((unsigned)ix>=(unsigned)sw)continue;if(flip)ix=sw-1-ix;ix+=sx;if((unsigned)ix>=(unsigned)t->w)continue;u32 p=t->pixels[syy*t->w+ix];if(breath_lerp){int adjacent=ix+(flip?-1:1);if(adjacent>=sx&&adjacent<sx+sw){u32 next=t->pixels[syy*t->w+adjacent],mixed=0;for(unsigned shift=0;shift<32;shift+=8)mixed|=((((p>>shift)&255)*(256-breath_lerp)+((next>>shift)&255)*breath_lerp)>>8)<<shift;p=mixed;}}unsigned a=(p>>24)*opacity/255;if(effect){double vx=(xx-x+.5)*2.0/w-1,vy=(yy-y+.5)*2.0/h-1,r2=vx*vx+vy*vy;if(r2>=1)continue;if(r2>.5)a=(unsigned)(a*(1-r2)*2);}if(!a)continue;u32 color=p&0xffffff;if(tint){unsigned z=tint>>24,r=((p>>16&255)*(255-z)+(tint>>16&255)*z)/255,g=((p>>8&255)*(255-z)+(tint>>8&255)*z)/255,b=((p&255)*(255-z)+(tint&255)*z)/255;color=(r<<16)|(g<<8)|b;}cn_pixel(xx,yy,color,a);}}
}
static void cn_frame(const char *id,int f,int x,int y,int w,int h,int flip,unsigned opacity,u32 tint){NativeTexture *t=cn_image(id);if(!t)return;f=cn_clamp(f,0,t->cols*t->rows-1);int *b=t->bounds[f];cn_blit(t,f%t->cols*(t->w/t->cols)+b[0],f/t->cols*(t->h/t->rows)+b[1],b[2]-b[0],b[3]-b[1],x,y,w,h,flip,opacity,tint);}
/* Keep the authored cell baseline and scale fixed across pose keys. */
static void cn_registered(NativeBody *q,const char *id,int frame,int center,int floor,int body_h,int flip,unsigned opacity,u32 tint){
 char name[48];snprintf(name,sizeof(name),"%s",id);id=name;NativeTexture *t=cn_image(id);memset(q,0,sizeof(*q));if(!t)return;frame=cn_clamp(frame,0,t->cols*t->rows-1);int cw=t->w/t->cols,ch=t->h/t->rows,*b=t->bounds[frame];double scale=(double)body_h/(t->reference_h?t->reference_h:ch);int left=center-(int)(cw*scale)/2,top=floor-(int)(b[3]*scale);
 q->x=left+(int)((flip?cw-b[2]:b[0])*scale);q->y=top+(int)(b[1]*scale);q->w=fmax(1,(b[2]-b[0])*scale);q->h=fmax(1,(b[3]-b[1])*scale);q->frame=frame;q->valid=1;snprintf(q->texture,sizeof(q->texture),"%s",id);
 if(!strncmp(id,"boss-",5)){
  if(q->w>1740||q->h>780){double fit=fmin(1740.0/q->w,780.0/q->h);cn_registered(q,id,frame,center,floor,body_h*fit,flip,opacity,tint);return;}
  q->x=cn_clamp(q->x,6,CN_W-q->w-6);q->y=cn_clamp(q->y,CN_TOP+6,CN_BOTTOM-q->h);
 }
 cn_frame(id,frame,q->x,q->y,q->w,q->h,flip,opacity,tint);
}
#include "ground_renderer.inc"
static int cn_text_width(const char *s,int h){int n=0;for(;*s;s++)if((unsigned char)*s>=32&&(unsigned char)*s<128)n+=(font_widths[(unsigned char)*s-32]+2)*h/56;return n;}
static void cn_text(const char *s,int x,int y,int h,u32 color,int center){NativeTexture *t=cn_image("font");if(!t)return;if(center)x-=cn_text_width(s,h)/2;for(;*s;s++){unsigned c=(unsigned char)*s;if(c<32||c>=128)continue;unsigned f=c-32;int w=(font_widths[f]+2)*h/56;cn_blit(t,f%16*64,f/16*64,64,64,x+2,y+3,h*64/56,h*64/56,0,230,0xff000000);cn_blit(t,f%16*64,f/16*64,64,64,x,y,h*64/56,h*64/56,0,255,0xff000000|color);x+=w;}}
static void cn_score_number(unsigned n,int x,int y){char s[16];snprintf(s,sizeof(s),"+%u",n);int len=strlen(s);NativeTexture *t=cn_image("score-digits");if(!t)return;x-=len*15;for(int i=0;i<len;i++){int f=s[i]=='+'?10:s[i]-'0';cn_blit(t,f*64,0,64,80,x+i*30,y,38,47,0,255,0);}}
static const char *cn_stems[7]={"forest","bridge","swamp","outpost","cbi","highway","lab"};
static int cn_world_state(void){return state==PLAY||state==REVEAL||state==BOSSDEATH||state==FAKEOUT||state==TRANSFORM||state==COMPLETE106;}
static void cn_road_draw(void);
static int cn_scene_artwork(void){if(state==INTRO)return 3;if(state==STORY)return heroScene();if(state==ENDING)return endingScene104();if(state==TITLE)return 38;return native_scene;}
static void cn_background(void){if(stage==5&&cn_world_state()){cn_road_draw();return;}char id[64];if(state==ENDING)snprintf(id,sizeof(id),"ending-%02u",endingKind);else if(state==STORY||state==INTRO){int scene=cn_scene_artwork();if(scene==35)strcpy(id,"ending-03");else snprintf(id,sizeof(id),"scene-snes-%02d",scene);}else if(state==TITLE)strcpy(id,"title");else if(!cn_world_state())strcpy(id,"dialogue-00");else snprintf(id,sizeof(id),"%s-%u",cn_stems[stage%7],section?2:1);NativeTexture *t=cn_image(id);if(!t){snprintf(id,sizeof(id),"%s-%u",cn_stems[stage%7],section?2:1);t=cn_image(id);}if(t&&t->w>=CN_W&&t->h==CN_H){int off=cn_clamp((t->w-CN_W)*camera/256,0,t->w-CN_W);for(int y=0;y<CN_H;y++)memcpy(native_video+y*CN_W,t->pixels+y*t->w+off,CN_W*4);}else if(t)cn_blit(t,0,0,t->w,t->h,0,0,CN_W,CN_H,0,255,0);else memset(native_video,0,sizeof(native_video));}
static int cn_enemy_flip(unsigned i){
 Enemy *e=foes+i;if(giantSlot==i||(e->pose>=8&&!guardUntil108[i]))return 0;
 int left=(cn_actor_facing[i]?cn_actor_facing[i]:e->dir)<0;return left^(e->kind==4);
}
static int cn_actor_visible(unsigned i){
 Enemy *e=foes+i;int x=chaseActive?cn_x(e->x+32):cn_floor_x(e->wx-camera,pathBase[i]);
 return x>-130&&x<CN_W+130&&(!waterEntry[i]||entryAge[i]>=40);
}
static void cn_lunge_capture(unsigned i){NativeBody *b=cn_bodies+i;
 cn_lunge_x[i]=b->valid?b->x+b->w/2:cn_floor_x(foes[i].wx-camera,pathBase[i]);
 cn_lunge_floor[i]=b->valid?b->y+b->h:cn_floor_y(pathBase[i]);cn_lunge_height[i]=b->valid?b->h:280;
}
static int cn_water_spawn_safe(unsigned i){
 int x=cn_floor_x(foes[i].wx-camera,pathBase[i]),y=cn_floor_y(pathBase[i]);
 for(int j=0;j<8;j++){NativeBody *b=cn_supplies+j;if(crate[j]<2&&b->valid&&x>b->x-130&&x<b->x+b->w+130&&y>b->y-60&&y<b->y+b->h+60)return 0;}
 return 1;
}
static void cn_enemy_draw(u16 i){
 Enemy *e=foes+i;NativeBody *q=cn_bodies+i;q->valid=0;if(e->active!=1||(waterEntry[i]&&entryAge[i]<40))return;
 int f=e->pose&15;unsigned elapsed=(u16)(videoFrames-actorVisibleSince098[i]);int extra=e->pose<8?((cn_walk_phase[i]>>12)&1):elapsed>=5;
 snprintf(q->texture,sizeof(q->texture),"enemy-%02u%s",e->kind,extra?"-extra":"");
 if(e->pose<8&&(s16)(cn_actor_turn[i]-videoFrames)>0&&!entryActive098[i]){f=8;extra=0;snprintf(q->texture,sizeof(q->texture),"enemy-%02u",e->kind);}
 if(giantSlot==i&&growFrame!=99){f=8+cn_clamp(growFrame,0,5);snprintf(q->texture,sizeof(q->texture),"enemy-%02u%s",e->kind,extra?"-extra":"");}
 if(e->kind==8&&guardUntil108[i]&&(s16)(guardUntil108[i]-videoFrames)>0){snprintf(q->texture,sizeof(q->texture),"guard-slide");f=cn_clamp((32-(u16)(guardUntil108[i]-videoFrames))*16/32,0,15);}
 if(chaseActive&&e->kind==14){snprintf(q->texture,sizeof(q->texture),"highway-saucer");f&=7;}
 double depth=cn_clamp(pathBase[i]-108,0,88)/88.0;int base=flying(e->kind)?(e->kind==14||e->kind==16?160:205):320;
 int height=(int)(base*(chaseActive?(.68+.46*depth):cn_ground_scale(pathBase[i]))),ground=cn_floor_y(chaseActive?e->ground:pathBase[i])-(flying(e->kind)?70:0);
 int center=chaseActive?cn_x(e->x+32):cn_floor_x(e->wx-camera,pathBase[i]);
 if(giantSlot==i&&growFrame!=99){/* Seven eight-update growth transitions reach the final pose before release. */double t=fmin(1,(double)lungeAge[i]/(7*8)),p=t*t*(3-2*t);center=cn_lunge_x[i]+(cn_x(lungeToX[i])-cn_lunge_x[i])*p;ground=cn_lunge_floor[i]+(CN_BOTTOM-12-cn_lunge_floor[i])*p;height=cn_lunge_height[i]+(640-cn_lunge_height[i])*p;}
 int emerging=waterEntry[i]&&entryAge[i]<60,floor=cn_floor_y(pathBase[i]);
 if(emerging){int reveal=cn_clamp((entryAge[i]-40)*100/20,0,100);ground+=(100-reveal)*height/100;cn_clip_bottom=floor;}
 cn_registered(q,q->texture,f,center,ground,height,cn_enemy_flip(i),255,e->flash?0x90fff6d0:0);cn_clip_bottom=CN_H;
 if(emerging){q->clip_y=floor;q->valid=q->y<floor;int cx=cn_floor_x(poolWX101[i]-camera,pathBase[i]);cn_ellipse(cx,floor+2,100*cn_ground_scale(pathBase[i]),12,0x8cb6ae,150);}
 if(q->y+q->h<CN_TOP||q->y>CN_BOTTOM||q->x+q->w<0||q->x>CN_W)return;
 int x=cn_clamp(q->x+q->w/2-66,8,CN_W-144),y=cn_clamp(q->y-17,CN_TOP+4,CN_BOTTOM-14);
 cn_rect(x-3,y-3,138,13,0x080d11,255);cn_rect(x,y,132,7,0x66716c,255);cn_rect(x,y,132*e->hp/enemyMaxHP(e->kind),7,0x4bc579,255);
}
static u16 native_alpha_hit(u16 kind,u16 pose,s16 tx,s16 ty,u16 size,u16 flip){return tx>=0&&ty>=0;}
static u16 cn_enemy_hit(u16 i,s16 x,s16 y){NativeBody *b=cn_bodies+i;if(!b->valid||(b->clip_y&&cn_y(y)>=b->clip_y))return 0;int px=cn_x(x)-b->x,py=cn_y(y)-b->y;if(px<0||py<0||px>=b->w||py>=b->h)return 0;NativeTexture *t=cn_image(b->texture);if(!t)return 0;int *a=t->bounds[b->frame],sx=px*(a[2]-a[0])/b->w,sy=py*(a[3]-a[1])/b->h;if(cn_enemy_flip(i))sx=a[2]-a[0]-1-sx;sx+=a[0]+b->frame%t->cols*(t->w/t->cols);sy+=a[1]+b->frame/t->cols*(t->h/t->rows);return (t->pixels[sy*t->w+sx]>>24)>32;}
static void cn_target(int x,int y,int r,double time,double life,int badge){
 time=fmax(0,fmin(1,time));life=fmax(0,fmin(1,life));cn_ellipse(x,y,r+4,r+4,0x020508,190);cn_arc(x,y,r,0,6.2831853,0x050a0d,7,255);cn_arc(x,y,r-1,0,6.2831853,0xf4f5eb,3,255);cn_line(x-r/2,y,x+r/2,y,0xf5f5ed,4,255);cn_line(x,y-r/2,x,y+r/2,0xf5f5ed,4,255);
 cn_arc(x,y,r+8,3.14159265,6.2831853,0x303638,5,255);cn_arc(x,y,r+8,3.14159265,3.14159265+3.14159265*time,badge?0xf5f6ef:0xe8bd69,5,255);cn_arc(x,y,r+8,0,3.14159265,0x303638,5,255);cn_arc(x,y,r+8,0,3.14159265*life,badge?0xf5f6ef:0x4bc579,5,255);
 if(badge){char s[8];snprintf(s,sizeof(s),"%us",(unsigned)ceil((double)(badgeLimit106-badgeClock106)/60));cn_text(s,x,y-r-38,19,0xf2f4eb,1);}
}

#include "ui_helpers.inc"
#include "menu_renderer.inc"
#include "boss_renderer.inc"
#include "road_renderer.inc"

typedef struct {int depth,kind,index;} NativeDrawItem;
static void cn_supply(int i){itemPosition(1,i);if(!itemSize||crate[i]>=2||itemX< -32||itemX>=256)return;int x=cn_x(itemX),y=cn_y(itemY),w=cn_x(itemSize),h=cn_y(itemSize);cn_frame("props",crate[i]?1:0,x,y,w,h,0,255,0);if(crate[i]){if(!supplyType[i])cn_frame("weapons",nextWeapon098(),x+w/5,y+h/5,w*3/5,h*3/5,0,255,0);else cn_frame("props",supplyType[i]==1?2:12,x+w/4,y+h/4,w/2,h/2,0,255,0);}}
static int cn_projectile_radius(unsigned i){return cn_clamp(40+bolts[i].age/3,40,105);}
static void cn_world(void){
 if(state==COMPLETE106){if(stage==5&&completeNext106==2)cn_entrance_draw();return;}if(stage==5&&state==BOSSDEATH){cn_entrance_draw();return;}if(stage==5)cn_road_props_collect();NativeDrawItem items[40];int n=0;memset(cn_bodies,0,sizeof(cn_bodies));memset(cn_supplies,0,sizeof(cn_supplies));memset(cn_badges,0,sizeof(cn_badges));memset(cn_covers,0,sizeof(cn_covers));
 if(!boss){if(stage==5)for(int i=0;i<cn_road_count;i++)items[n++]=(NativeDrawItem){cn_road_depth[i],4,i};for(int i=0;i<4;i++)if(foes[i].active==1)items[n++]=(NativeDrawItem){floorDepth103(i),0,i};if(!finalBoxArea106()){for(int i=0;i<8;i++)if(!chaseActive&&coverKind[i]==0&&!cn_barrel_used[i])items[n++]=(NativeDrawItem){coverY[i],1,i};for(int i=0;i<8;i++){itemPosition(1,i);if((!chaseActive||itemSize)&&crate[i]<2)items[n++]=(NativeDrawItem){chaseActive?itemY+itemSize:supplyWY[i]+32,2,i};}for(int i=0;i<2;i++)if((section?i!=0:i==0)&&!badgeCollected(i)&&badgeOpen[i]!=2&&(!cn_badge_crates[i]||i==0)){itemPosition(0,i);if(itemSize)items[n++]=(NativeDrawItem){itemY+32,3,i};}}
  for(int i=1;i<n;i++){NativeDrawItem a=items[i];int j=i;while(j&&items[j-1].depth>a.depth){items[j]=items[j-1];j--;}items[j]=a;}
  if(stage==2&&!section)for(int i=0;i<4;i++)if(poolAge101[i]<180){int x=cn_floor_x(poolWX101[i]-camera,poolWY101[i]),y=cn_floor_y(poolWY101[i]),w=300*cn_ground_scale(poolWY101[i]);cn_frame("water",cn_clamp(poolAge101[i]*16/180,0,15),x-w/2,y-28,w,70*cn_ground_scale(poolWY101[i]),0,255,0);}
  for(int i=0;i<n;i++){if(items[i].kind==0)cn_enemy_draw(items[i].index);else if(items[i].kind==2)cn_supply_draw(items[i].index);else if(items[i].kind==3)cn_badge_draw(items[i].index);else if(items[i].kind==4)cn_road_prop_draw(items[i].index);else cn_cover_draw(items[i].index);}
  for(int i=0;i<4;i++)if(foes[i].active==2){int a=deathAge[i],r=16+a;u32 c=(foes[i].kind==8||foes[i].kind==10||foes[i].kind==14)?0xe59d38:(foes[i].kind==2||foes[i].kind==5||foes[i].kind==7)?0x65b36c:0x9e2637;for(int j=0;j<7;j++){double ang=j*6.2831853/7;cn_ellipse(cn_x(deathCenterX[i])+cos(ang)*r*2,cn_y(deathCenterY[i])+sin(ang)*r,cn_clamp(20-a/2,3,20),cn_clamp(13-a/3,2,13),c,200-a*4);}}
 }else{cn_boss_draw();if(targetState097==1)cn_target_layout();cn_boss_badge_draw();}
 for(int i=0;i<4;i++)cn_loot_draw(i);
 if(stage==5&&!boss&&state==PLAY){NativeBody u;cn_registered(&u,"boss-05-main",(native_frame/9)%8,960+(int)(sin(native_frame*.012)*470),cn_y(74),70,0,235,0);}
 for(int j=0;j<8;j++)if(cn_barrel_used[j]&&(u16)(videoFrames-cn_barrel_born[j])<30){int age=(u16)(videoFrames-cn_barrel_born[j]),rad=80+age*6;cn_frame("effects",14,cn_barrel_x[j]-rad,cn_barrel_y[j]-rad,rad*2,rad*2,0,255-age*8,0);}
 if(boss&&bossDropActive){int x=cn_x(bossDropX),y=cn_y(bossDropY);if(!bossDropType)cn_frame("weapons",nextWeapon098(),x-65,y-26,130,52,0,255,0);else if(bossDropType==1||bossDropType==3)cn_health_draw(x,y,bossDropType==3?130:110,bossDropType==3);else cn_frame("props",12,x-32,y-30,64,60,0,255,0);}
 if(!boss)for(int i=0;i<2;i++)if((section?i!=0:i==0)&&!badgeCollected(i)&&badgeOpen[i]!=2&&cn_badge_crates[i]&&i!=0)cn_badge_draw(i);
 if(badgeActive106<3&&(!boss||(!targetState097&&!sweepActive102)))for(int i=0;i<=badgeActive106;i++)if(!(badgeMask106&(1<<i)))cn_target(cn_x(badgeTargetX106[i]),cn_y(badgeTargetY106[i]),30,1.0-(double)badgeClock106/badgeLimit106,1,1);
 for(int i=0;i<6;i++)if(bolts[i].active&&!boltDelay[i]){int x=cn_x(bolts[i].x+16),y=cn_y(bolts[i].y+16),r=cn_projectile_radius(i);if(boltRing[i]){cn_arc(x,y,r+3,0,6.2831853,0x092733,10,200);cn_arc(x,y,r,0,6.2831853,0x91e2e7,7,255);cn_arc(x,y,r-4,0,6.2831853,0xf2ffff,4,255);cn_arc(x,y,r+1,3.23,5.50,0xc8ffff,3,255);}else cn_frame("effects",(bolts[i].boss?0:4)+((native_frame>>3)&3),x-r,y-r,r*2,r*2,0,255,0);}

 if(targetState097==1&&boss)for(int i=0;i<targetCount097;i++)if(targetHP097[i])cn_target(cn_x(targetX097[i]),cn_y(targetY097[i]),39,targetLimit097?(double)(targetLimit097-targetClock097)/targetLimit097:0,(double)targetHP097[i]/(targetMax104?targetMax104:1),0);
 for(int p=0;p<players;p++){if(stage==5&&boss&&cn_damage_kind[p]==1&&(u16)(videoFrames-cn_damage_frame[p])<18){int age=(u16)(videoFrames-cn_damage_frame[p]),x=cn_x(players==1?128:p?192:64),y=CN_BOTTOM-90;for(int j=0;j<3;j++)cn_arc(x,y,22+j*15+age*2,0,6.2831853,0xd3ffff,3,220-age*10);}
 unsigned impact=rocketAge062[p],duration=buckshotFX099[p]?12:30;if(impact<duration){int r=buckshotFX099[p]?75+impact*8:135+impact*10;cn_frame("effects",buckshotFX099[p]?15:14,cn_x(rocketX062[p])-r,cn_y(rocketY062[p])-r,r*2,r*2,0,(duration-impact)*255/duration,0);}if(flashshot[p]){int x=cn_x(shotX[p]),y=cn_y(shotY[p]);cn_line(x-17,y-17,x+17,y+17,0xffeac0,3,255);cn_line(x+17,y-17,x-17,y+17,0xffeac0,3,255);}if(popupValue106[p]){unsigned a=(u16)(videoFrames-popupSince106[p]);if(a>45)popupValue106[p]=0;else cn_score_number(popupValue106[p],cn_x(popupX106[p]),cn_y(popupY106[p])-a);}}
}
static void cn_hud(void){
 cn_rect(0,0,CN_W,CN_TOP,0x060d12,255);cn_rect(0,CN_BOTTOM,CN_W,CN_H-CN_BOTTOM,0x060c11,125);cn_rect(0,CN_TOP-2,CN_W,2,0x53635b,220);cn_rect(0,CN_BOTTOM,CN_W,2,0x53635b,220);char s[96];
 for(int p=0;p<players;p++){int x=p?1250:60;cn_text(p?"P2 VALE":"P1 MERCER",p?1555:60,10,34,0xf1efe2,0);cn_rect(x-2,58,612,24,0x080b0d,255);cn_rect(x,60,608,20,0x59665e,255);cn_rect(x,60,608*hp[p]/(maxHP?maxHP:20),20,0x45c774,255);cn_rect(x,60,608*hp[p]/(maxHP?maxHP:20),3,0x9be3a2,255);snprintf(s,sizeof(s),"%06u",scoreP[p]);cn_text(s,x,94,34,0xf0f2e6,0);int w=weapon[p];const char *wn[5]={"PISTOL","SHOTGUN","MACHINE GUN","ROCKETS","LASER"};cn_frame("weapons",w,x,CN_BOTTOM+20,152,65,0,255,0);snprintf(s,sizeof(s),"AMMO %02u",w?rounds[p]:ammo[p]);cn_text(s,x+186,CN_BOTTOM+23,35,0xf1f0e4,0);cn_text(wn[w<5?w:0],x,CN_BOTTOM+91,31,0xe3dfcd,0);if(state==PLAY&&hp[p]&&!w&&(!ammo[p]||reloadUntil[p]))cn_text(reloadUntil[p]?"RELOADING":"RELOAD",x+300,CN_BOTTOM+80,27,0xf2c36d,0);}
 snprintf(s,sizeof(s),"%u-%u",stage+1,section+1);cn_text(s,960,7,40,0xf3f1e8,1);snprintf(s,sizeof(s),"CREDITS %02u",credits);cn_text(s,960,61,24,0xd9bd77,1);for(int i=0;i<3;i++)cn_badge_mini(900+i*60,120,42,badgeCollected(i));
 int a=state==COMPLETE106||state==REVEAL||(state==BOSSDEATH&&bossDefeatShown)||(state==FAKEOUT&&collapseReady098)||(state==TRANSFORM&&(s16)(videoFrames-transformReady)>=0);if(a){cn_text("PULL",960,CN_BOTTOM+24,28,0xf4edda,1);cn_text("TRIGGER",960,CN_BOTTOM+66,28,0xf4edda,1);}
}
static void cn_textmap(void){
 int world=cn_world_state();for(int row=0;row<28;row++){if(world&&(row<4||row>=24))continue;if(row>=19&&(state==STORY||state==INTRO||state==ENDING||state==TRANSFORM||state==REVEAL))continue;if((row==2&&(state==FILEMENU||state==SETUP))||(row==3&&state==DELETEFILE))continue;char line[33];for(int x=0;x<32;x++){unsigned n=((u16 *)native_textmap)[row*32+x]&1023;line[x]=n<95?n+32:' ';}line[32]=0;int end=32;while(end&&line[end-1]==' ')line[--end]=0;if(!end)continue;if(world&&(strstr(line,"Lost A Credit")||strstr(line,"Press Reload")||strstr(line,"Out of Credits")||strstr(line,"Please Wait")))continue;if(boss&&(strstr(line,"TARGET")||strstr(line,"SWEEP")))continue;int start=0;while(line[start]==' ')start++;int y=cn_y(row*8),h=world?32:37;if(row<5&&(state==STORY||state==INTRO||state==ENDING)){cn_text(line+start,960,y,40,0xefece0,1);continue;}if(row>=19&&(state==STORY||state==INTRO||state==ENDING||state==REVEAL||state==TRANSFORM))cn_text(line+start,120,y,h,0xefece0,0);else if(start==(32-(end-start))/2)cn_text(line+start,960,y,h,0xefece0,1);else cn_text(line+start,cn_x(start*8),y,h,0xefece0,0);}
}
static int cn_warm_key=-1;
static void cn_prewarm(void){
 if(!cn_world_state()){cn_warm_key=-1;return;}int key=stage*8+section*4+(boss?2:0)+(vesperForm?1:0);if(key==cn_warm_key)return;cn_warm_key=key;
 const char *common[]={"props","weapons","effects","font","score-digits","feedback-damaged"};for(unsigned i=0;i<6;i++)cn_image(common[i]);char id[48];
 if(stage==5){cn_image("highway-saucer");cn_image("highway-sky");cn_image("road-materials");cn_image("roadside");cn_image("boss-05-main");}else{snprintf(id,sizeof(id),"%s-%u",cn_stems[stage],section+1);cn_image(id);}
 if(!boss){for(unsigned j=0;j<6;j++){unsigned k=chapterRoster[stage*6+j];snprintf(id,sizeof(id),"enemy-%02u",k);cn_image(id);snprintf(id,sizeof(id),"enemy-%02u-extra",k);cn_image(id);}if(stage==2&&!section)cn_image("water");if(stage==4||stage==6)cn_image("guard-slide");}
 else{unsigned k=stage==6&&vesperForm?7:stage;const char *kinds[]={"main","extra","special","sweep"};for(unsigned j=0;j<4;j++){if(k==5&&j==3)continue;snprintf(id,sizeof(id),"boss-%02u-%s",k,kinds[j]);cn_image(id);}if(stage==6)for(unsigned j=0;j<3;j++){snprintf(id,sizeof(id),"morph-%02u",j);cn_image(id);}if(stage==5){cn_image("ufo-crash");cn_image("entrance-00");cn_image("entrance-01");}}
}
static void native_assets_init(void){memset(cn_bodies,0,sizeof(cn_bodies));cn_warm_key=-1;native_failed_assets=0;}
static void native_assets_free(void){for(int i=0;i<28;i++){free(cn_textures[i].pixels);memset(cn_textures+i,0,sizeof(cn_textures[i]));}}
static void native_draw(void){
 cn_prewarm();cn_background();if(cn_world_state()){cn_world();if(state==REVEAL||state==TRANSFORM)cn_rect(250,718,1420,215,0x071019,105);if(state==COMPLETE106)cn_rect(100,285,1720,410,0x08121b,185);cn_hud();cn_feedback_draw();}else{if(state==STORY||state==INTRO||state==ENDING){cn_rect(0,0,CN_W,90,0x040b10,235);cn_rect(240,725,1440,330,0x040b10,145);}else if(state!=TITLE)cn_rect(0,0,CN_W,CN_H,0x06101a,125);}
 if(state==TITLE)cn_title_draw();else if(state==MAIN_MENU_PLUS)cn_hub_draw();else if(state==LEADERBOARD_PLUS)cn_board_draw();else if(state==SPLASH)cn_profiles_draw();else if(state==CASE_NAME_PLUS)cn_profile_name_draw();else if(state==CHAPTERS)cn_chapters_draw();else if(state==INITIALS108)cn_initials_draw();else if(state==FILEMENU||state==SETUP||state==OPTIONS||state==DELETEFILE||state==LOST||state==RESULTS||state==CREDITS)cn_menu_draw();else cn_textmap();cn_dialogue_draw();if(0){char title[100];snprintf(title,sizeof(title),state==SETUP?"NEW CASE: %s":state==DELETEFILE?"DELETE %s?":"%s",cn_active_name());cn_text(title,960,state==DELETEFILE?115:77,37,0xefe6d0,1);}if(state==PLAY)for(int p=0;p<players;p++)if(!off[p]&&(state!=INITIALS108||p==initialsPlayer108)){int x=cn_x(ax[p]),y=cn_y(ay[p]);u32 c=p?0xff8e7d:0x78e7f3;cn_arc(x,y,22,0,6.2831853,0x071015,6,255);cn_arc(x,y,22,0,6.2831853,0xf2f5ee,2,255);cn_line(x-33,y,x-12,y,c,2,255);cn_line(x+12,y,x+33,y,c,2,255);cn_line(x,y-33,x,y-12,c,2,255);cn_line(x,y+12,x,y+33,c,2,255);}
}
