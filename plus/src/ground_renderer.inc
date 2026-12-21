/* One perspective model for field enemies, covers, crates and loose rewards.
 * Horizons were reviewed against the decoded original backgrounds. */
static NativeBody cn_supplies[8],cn_badges[3],cn_covers[8],cn_loot[4];static int cn_supply_depth[8],cn_badge_depth[3];
static const int cn_horizon[14]={78,80,66,78,74,76,70,76,62,62,96,96,62,62};
static double cn_depth_fraction(int ground){int h=cn_horizon[stage*2+section];return fmax(0,fmin(1,(double)(ground-h)/(208-h)));}
static double cn_ground_scale(int ground){return .35+.85*cn_depth_fraction(ground);}
static int cn_floor_y(int ground){int h=cn_y(cn_horizon[stage*2+section]);return h+(int)((CN_BOTTOM-14-h)*cn_depth_fraction(ground));}
static int cn_floor_x(int x,int ground){return (x+camera)*5-(int)(camera*2.5);}
static void cn_body_frame(NativeBody *q,const char *id,int frame,int center,int floor,int w,int h,int flip){
 memset(q,0,sizeof(*q));snprintf(q->texture,sizeof(q->texture),"%s",id);q->frame=frame;q->w=w;q->h=h;q->x=center-w/2;q->y=floor-h;q->valid=1;cn_frame(id,frame,q->x,q->y,w,h,flip,255,0);
}
static int cn_scenery_ready(unsigned percent){return sectionQuota&&wave*100>=sectionQuota*percent;}
static void cn_supply_draw(int i){
 NativeBody *q=cn_supplies+i;q->valid=0;itemPosition(1,i);if(crate[i]>=2||(chaseActive&&!itemSize))return;
 int ground=chaseActive?itemY+itemSize:supplyWY[i]+32;cn_supply_depth[i]=ground;double scale=chaseActive?itemSize/32.0:cn_ground_scale(ground);
 NativeTexture *t=cn_image("props");int *a=t?t->bounds[crate[i]?1:0]:NULL;int w=168*scale,h=a?w*(a[3]-a[1])/(a[2]-a[0]):175*scale,cx=chaseActive?cn_x(itemX+itemSize/2):cn_floor_x(supplyWX[i]-(s16)camera+16,ground),foot=chaseActive?cn_y(itemY+itemSize):cn_floor_y(ground);
 cn_body_frame(q,"props",crate[i]?1:0,cx,foot,w,h,0);
 if(crate[i]){if(!supplyType[i])cn_frame("weapons",nextWeapon098(),q->x+w/5,q->y+h/5,w*3/5,h*3/5,0,255,0);else if(supplyType[i]==1||supplyType[i]==3)cn_health_draw(cx,q->y+h/2,90*scale,supplyType[i]);else cn_frame("props",12,q->x+w/4,q->y+h/4,w/2,h/2,0,255,0);}
}
static void cn_cover_draw(int i){
 if(i>=6||cn_barrel_used[i]||!cn_scenery_ready(cn_barrel_start[i])){cn_covers[i].valid=0;return;}int ground=cn_barrel_floor[i],kind=4;NativeTexture *t=cn_image("props");int *a=t?t->bounds[4]:NULL;int w=150*cn_ground_scale(ground),h=a?w*(a[3]-a[1])/(a[2]-a[0]):130*cn_ground_scale(ground);cn_body_frame(cn_covers+i,"props",4,cn_floor_x(cn_barrel_world[i]-camera+16,ground),cn_floor_y(ground),w,h,0);
}
static void cn_badge_location(unsigned i,int *cx,int *cy,double *scale){
 itemPosition(0,i);int ground=itemY+32;*scale=chaseActive?itemSize/32.0:cn_ground_scale(ground);*cx=chaseActive?cn_x(itemX+16):cn_floor_x(itemX+16,ground);*cy=(chaseActive?cn_y(ground):cn_floor_y(ground))-(int)(105*(*scale));
}
static void cn_badge_prepare(unsigned i){int x,y;double scale;cn_badge_location(i,&x,&y,&scale);x=cn_clamp(x,290,1630);y=cn_clamp(y,350,800);cn_badge_geometry((s16)lrint(x*2.0/15),(s16)lrint(y*28.0/135));}
static int cn_pickup_hit(unsigned p){
 if(boss||finalBoxArea106())return 0;if(cn_barrel_hit(p))return 1;int best=-1,depth=-1;
 for(int i=0;i<8;i++)if(cn_supplies[i].valid&&cn_body_hit(cn_supplies+i,ax[p],ay[p],0)){int d=cn_supply_depth[i];if(d>depth){depth=d;best=i;}}
 for(int i=0;i<3;i++)if(cn_badges[i].valid&&cn_body_hit(cn_badges+i,ax[p],ay[p],0)){int d=cn_badge_depth[i];if(d>depth){depth=d;best=8+i;}}
 if(best<0)return 0;
 for(int i=0;i<4;i++)if(!(best>=8&&badgeActive106==best-8)&&foes[i].active==1&&floorDepth103(i)>=depth&&cn_body_hit(cn_bodies+i,ax[p],ay[p],cn_enemy_flip(i)))return 0;
 if(shotActive108)shotTouched108=1;
 if(best>=8)return badgeTouch104(p,best-8);
 if(!crate[best]){crate[best]=1;supplyType[best]=healthChoicePlus(supplyChoice088(supplyType[best]));supplyReady[best]=clockn+45;coverStamp=999;sound(7);}else if((s16)(clockn-supplyReady[best])>=0)spawnSupply(best,p);return 1;
}
static int cn_cover_hit(unsigned i,s16 x,s16 y){return i<8&&cn_body_hit(cn_covers+i,x,y,0);}
static int cn_world_occluded(unsigned i,s16 x,s16 y){
 if(boss||giantSlot==i)return 0;if(chaseActive)return cn_road_occluded(i,x,y);int depth=floorDepth103(i);
 for(int j=0;j<8;j++)if(!cn_barrel_used[j]&&j<6&&cn_barrel_floor[j]>depth&&cn_cover_hit(j,x,y))return 1;
 for(int j=0;j<8;j++)if(cn_supply_depth[j]>depth&&cn_body_hit(cn_supplies+j,x,y,0))return 1;
 return 0;
}
static void cn_title_cast(void){
 static const int bx[8]={145,390,640,900,1170,1420,1820,1635};static const int order[8]={7,0,1,2,3,4,5,6};
 for(int z=0;z<8;z++){int k=order[z];char id[32];snprintf(id,sizeof(id),"boss-%02u-main",k);NativeTexture *t=cn_image(id);if(!t)continue;int *b=t->bounds[0],h=k==7?425:k==5?155:330,w=h*(b[2]-b[0])/(b[3]-b[1]);cn_frame(id,0,bx[k]-w/2,790-h,w,h,0,190,0x50071018);}
 for(int r=0;r<2;r++)for(int j=0;j<9;j++){int k=r*9+j;char id[32];snprintf(id,sizeof(id),"enemy-%02u",k);NativeTexture *t=cn_image(id);if(!t)continue;int f=12,*b=t->bounds[f],h=170+r*75,w=h*(b[2]-b[0])/(b[3]-b[1]),x=90+j*215;cn_frame(id,f,x-w/2,930+r*145-h,w,h,0,210,0x30071018);}
}

static void cn_launch_enemy(unsigned i){NativeBody *b=cn_bodies+i;if(!b->valid)return;launchOwner062=i;launch((s16)((b->x+b->w/2)*2/15)-16,(s16)((b->y+b->h/3)*28/135)-16,chaseActive&&foes[i].kind==14?2:0);launchOwner062=99;}

static int cn_attack_visible(unsigned i){
 if(i>=4||(waterEntry[i]&&entryAge[i]<60)||actorShown[i]==NO_FRAME||!actorRendered062[i]||visibleAge062[i]<(difficulty==0?(stage<2?72:stage<4?60:48):difficulty==2?(stage<2?36:stage<4?27:18):(stage<2?48:stage<4?36:24)))return 0;
 NativeBody *b=cn_bodies+i;if(!b->valid)return 0;s16 x=(b->x+b->w/2)*2/15,y=(b->y+b->h/3)*28/135;
 return b->x>=25&&b->x+b->w<=1895&&y>=HUD_BOTTOM&&y<198&&!cn_world_occluded(i,x,y);
}
static int cn_actor_in_play(unsigned i){
 if(i>=4||foes[i].active!=1||(waterEntry[i]&&entryAge[i]<60))return 0;
 NativeBody *b=cn_bodies+i;return b->valid&&b->x>=25&&b->x+b->w<=1895&&b->y>=CN_TOP&&b->y+b->h<CN_BOTTOM;
}
static void cn_blast(unsigned p,int scatter){
 buckshotFX099[p]=scatter;rocketX062[p]=ax[p];rocketY062[p]=ay[p];rocketAge062[p]=0;if(scatter)buckshotImpacts099++;else{rocketImpacts062++;sound(12);}if(boss)return;
 int radius=scatter?16:32;
 for(unsigned i=0;i<4;i++){
  NativeBody *b=cn_bodies+i;if(!b->valid||foes[i].active!=1||(waterEntry[i]&&entryAge[i]<60))continue;
  s16 left=b->x*2/15,right=(b->x+b->w)*2/15,top=b->y*28/135,bottom=(b->y+b->h)*28/135;
  s16 x=cn_clamp(ax[p],left,right),y=cn_clamp(ay[p],top,bottom),dx=ax[p]-x,dy=ay[p]-y;
  if(dx*dx+dy*dy>radius*radius||(scatter&&cn_world_occluded(i,x,y)))continue;
  u16 damage=enemyHit(i,ax[p],ay[p])?(scatter?3:6):(scatter?1:4);hits[p]++;if(scatter)buckshotVictims099++;else rocketVictims062++;foes[i].flash=8;damagePoints106(p,foes[i].hp,damage,ax[p],ay[p]);
  if(foes[i].hp<=damage){killEnemy(i);points106(p,100,ax[p],ay[p]);}else foes[i].hp-=damage;
 }
}

static void cn_loot_spawn(unsigned slot,unsigned i){if(slot>=4||i>=4)return;cn_loot_wx[slot]=foes[i].wx;cn_loot_ground[slot]=cn_clamp(foes[i].ground,96,196);cn_loot_lift[slot]=cn_bodies[i].valid?cn_bodies[i].h/2+20:120;}
static void cn_death_anchor(unsigned i){if(i<4&&cn_bodies[i].valid){deathCenterX[i]=(cn_bodies[i].x+cn_bodies[i].w/2)*2/15;deathCenterY[i]=(cn_bodies[i].y+cn_bodies[i].h/2)*28/135;}}
static void cn_loot_draw(unsigned i){
 NativeBody *b=cn_loot+i;b->valid=0;if(!lootActive096[i])return;int g=cn_loot_ground[i]?cn_loot_ground[i]:160;double scale=cn_ground_scale(g),t=fmin(1,lootAge096[i]/60.0);int x=cn_floor_x(cn_loot_wx[i]-camera,g),y=cn_floor_y(g)-15-cn_loot_lift[i]*(1-t*t);
 if(!lootType096[i])cn_body_frame(b,"weapons",nextWeapon098(),x,y,(int)(145*scale),(int)(65*scale),0);else if(lootType096[i]==1||lootType096[i]==3||lootType096[i]==4){int size=(lootType096[i]==3?135:112)*scale;cn_body_frame(b,"props",2,x,y,size,size,0);cn_health_draw(x,y-size/2,size,lootType096[i]==3?3:lootType096[i]==4?4:1);}else cn_body_frame(b,"props",12,x,y,(int)(90*scale),(int)(85*scale),0);
}
static int cn_loot_pickup(unsigned p){for(unsigned i=0;i<4;i++)if(lootActive096[i]&&lootAge096[i]>=24&&cn_body_hit(cn_loot+i,ax[p],ay[p],0))return i+1;return 0;}

static int cn_barrel_hit(unsigned p){
 if(boss||chaseActive)return 0;
 for(unsigned j=0;j<8;j++)if(!cn_barrel_used[j]&&j<6&&cn_body_hit(cn_covers+j,ax[p],ay[p],0)){
  cn_barrel_used[j]=1;cn_barrel_born[j]=videoFrames;cn_barrel_x[j]=cn_covers[j].x+cn_covers[j].w/2;cn_barrel_y[j]=cn_covers[j].y+cn_covers[j].h/2;cn_covers[j].valid=0;if(shotActive108)shotTouched108=1;hits[p]++;sound(12);actingPlayer=p;
  for(unsigned i=0;i<4;i++)if(foes[i].active==1&&cn_bodies[i].valid){NativeBody *b=cn_bodies+i;int dx=b->x+b->w/2-cn_barrel_x[j],dy=b->y+b->h/2-cn_barrel_y[j];if(dx*dx+dy*dy<320*320){u16 hp=foes[i].hp,damage=4;damagePoints106(p,hp,damage,ax[p],ay[p]);if(hp<=damage){killEnemy(i);points106(p,100,ax[p],ay[p]);}else{foes[i].hp-=damage;foes[i].flash=12;}}}
  return 1;
 }return 0;
}

static int cn_supply_visible(unsigned i){NativeBody *b=cn_supplies+i;return i<8&&b->valid&&b->x+b->w>0&&b->x<1920;}
static int cn_loot_visible(unsigned i){NativeBody *b=cn_loot+i;return i<4&&b->valid&&b->x+b->w>0&&b->x<1920;}

static int cn_enemy_stride(unsigned i){int height=(int)(320*cn_ground_scale(pathBase[i]));return height*85/100>80?height*85/100:80;}
