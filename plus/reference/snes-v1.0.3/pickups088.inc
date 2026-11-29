/* Layout and reward mix are chosen once per section; no box-weapon quota,
   forced kill-drop alternation or timed weapon cooldown. */
void setupSupplies088(void){
u16 i,n=(stage*3+section+supplyVisit088)%4;
static const s16 xs[32]={
 56,136,216,272,336,392,448,480,
 88,144,200,280,344,400,456,480,
 72,128,208,264,328,392,448,480,
 40,120,192,272,336,400,456,480};
static const u16 types[32]={
 0,1,0,0,1,0,1,1,
 1,0,0,0,0,1,1,1,
 0,0,1,1,0,1,0,1,
 0,1,0,1,1,0,0,0};
static const s16 ys[32]={
 128,160,176,136,176,120,144,176,
 168,128,120,168,176,176,120,152,
 144,176,128,152,176,160,168,128,
 176,144,152,120,176,136,128,168};
supplyLayout088=n;supplyVisit088=(supplyVisit088+1)%4;
for(i=0;i<8;i++){supplyWX[i]=xs[n*8+i];supplyWY[i]=ys[n*8+i];supplyType[i]=types[n*8+i];}
/* Preserve the existing section-two omitted third kill reward. */
if(section){supplyType[5]=2;for(i=0;i<8;i++){supplyWX[i]=40+((i+n)%4)*56;supplyWY[i]=i<4?144:176;}}
}
/* Weapons are shared in co-op: protect either living agent's loaded special
   weapon. Empty weapons, retired agents and dead agents do not block rewards.
   Selection of the eligible weapon remains nextWeapon098's responsibility. */
u16 supplyChoice088(u16 t){u16 p;
if(!cheat&&t==0)for(p=0;p<players;p++)
 if(hp[p]&&!retired[p]&&weapon[p]&&rounds[p])return 1;
return t;
}
