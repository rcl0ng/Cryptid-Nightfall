"""Idempotent integration of v0.9.8 against the preserved v0.9.7 source."""
from pathlib import Path
import shutil,re
P=Path(__file__).resolve().parents[1];R=P/'assets/reference098';R.mkdir(exist_ok=True)
for n in ['nightfall.c','v085.inc','v097.inc','v097.h','data.asm','render082.asm']:
 f=R/n
 if not f.exists():shutil.copy2(P/'src'/n,f)
def sub(s,a,b):assert a in s,a[:80];return s.replace(a,b)
def fun(s,sig):
 start=s.index(sig+'{');a=start+len(sig);depth=0;quote=None;esc=False
 for i in range(a,len(s)):
  c=s[i]
  if quote:
   if esc:esc=False
   elif c=='\\':esc=True
   elif c==quote:quote=None
  elif c in '\"\'':quote=c
  elif c=='{':depth+=1
  elif c=='}':
   depth-=1
   if not depth:return start,i+1,s[start:i+1]
 raise ValueError(sig)
def replacefn(s,sig,new):a,b,_=fun(s,sig);return s[:a]+new+s[b:]
def editfn(s,sig,edit):a,b,old=fun(s,sig);return s[:a]+edit(old)+s[b:]
c=(R/'nightfall.c').read_text().replace('v0.9.7','v0.9.8');v=(R/'v085.inc').read_text();q=(R/'v097.inc').read_text()
save=re.search(r'typedef struct \{[^\n]+\} Save;',c).group(0)
c=sub(c,save,save.replace('} Save;','} V8Save;')+'\n'+save.replace('gateHealthUsed[3],check','gateHealthUsed[3],weaponStep[3],weaponReserved098,check'))
c=sub(c,'Save save;V7Save','Save save;V8Save v8save;V7Save')
c=sub(c,'#include "v097.h"','#include "v097.h"\n#include "v098.h"')
c=sub(c,'save.version=8;','save.version=9;');c=sub(c,'save.version==8&&save.check==checksum()','save.version==9&&save.check==checksum()')
at=c.index('consoleLoadSram((u8 *)&v7save')
c=c[:at]+'''consoleLoadSram((u8 *)&v8save,sizeof(V8Save));p=(u16 *)&v8save;for(i=0;i<91;i++)c^=p[i]+i*31;
if(v8save.magic==0x4e46&&v8save.version==8&&v8save.check==c){memset(&save,0,sizeof(Save));memcpy(&save,&v8save,182);migrateWeapons098();writeSave();return;}c=0x71a3;
'''+c[at:]
c=sub(c,'memcpy(&save,&v7save,110);writeSave();','memcpy(&save,&v7save,110);migrateWeapons098();writeSave();')
c=sub(c,'memset(save.bossGate,0,72);','memset(save.bossGate,0,80);')
c=sub(c,'save.bossGate[slot]=0;save.badgesHi','save.bossGate[slot]=0;save.weaponStep[slot]=0;save.badgesHi')
c=sub(c,'if(!n)gateClear097();','if(!n){gateClear097();if(replayRun)replayWeapon098=save.weaponStep[slot];}')
c=sub(c,'void continueSection(void){u16 i;','void continueSection(void){u16 i;resetPose098();ufoEntryValid098=0;iconPending098=0;')
c=sub(c,'actorShown[i]=NO_FRAME;waterEntry[i]=0;','actorShown[i]=actorVisible098[i]=NO_FRAME;actorDraw098[i]=0;entryActive098[i]=walkLoops098[i]=travelRemainder098[i]=0;waterEntry[i]=0;')
c=sub(c,'if(vblank_flag&&targetState097==1&&targetDraw097)targetReady097=1;','')
c=sub(c,'if(!textBusy&&columnPending){','if(!textBusy&&iconPending098){if(iconPending098==2){dmaCopyVram(roadAtlas098(),0x5800,2048);iconPending098=1;}else{dmaCopyVram(boss?bossAtlas063():fieldAtlas062(),0x5c00,2048);iconPending098=0;}}\nelse if(!textBusy&&columnPending){')
c=sub(c,'pollGun();}', 'publish098();pollGun();}')
c=sub(c,'columnPending||entrancePending096||framePending||largePending||actorJobReady','iconPending098||columnPending||entrancePending096||framePending||largePending||actorJobReady')
c=sub(c,'targetDraw097=0;if(counterFlash096)','targetDraw097=0;memset(actorDraw098,0,sizeof(actorDraw098));if(counterFlash096)')
sig='void setBossFrame(u16 f)'
def setter(s):
 s=s.replace('visual*16','visual*32')
 s=s.replace('if(visual==8)p=', 'if(f>=16&&visual!=8)p=bridge098(visual);\nelse if(visual==8)p=')
 s=s.replace('off=((u16 *)p)[f%4]','off=((u16 *)p)[f>=16&&visual!=8?f-16:f%4]')
 return s
c=editfn(c,sig,setter)
# All boss IDs now reserve32 slots for pose keys and actual transition frames.
for sig in ['void bossStep(void)','void drawBoss(void)','void reveal(void)','void hud(void)','void transformStep(void)','u16 bossBody063(s16 x,s16 y)']:
 c=editfn(c,sig,lambda s:s.replace('%16','%32').replace('/16','/32').replace('stage*56','stage*128').replace('128+morphPose','256+morphPose'))
c=sub(c,'cols=(shownPose/32>=7||shown==6||shown==7)?4:3;left=cols==4?-48:-32;','cols=4;left=-48;')
c=sub(c,'if(targetState097==1)f=stage==5?5:4;','if(targetState097==1||targetState097==4)f=stage==5?5:4;')
c=sub(c,'else if(state==FAKEOUT)f=8;','else if(state==FAKEOUT)f=deathFrame098;')
c=sub(c,'else if(state==BOSSDEATH)f=8+(deathClock/50>5?5:deathClock/50);','else if(state==BOSSDEATH)f=deathFrame098;')
c=sub(c,'else f=(clockn/18)%4;','else f=idlePose098();')
c=sub(c,'setBossFrame(f);drawBuffer=','if(state!=TRANSFORM)f=pose098(f);setBossFrame(f);drawBuffer=')
c=sub(c,'wide=frameShown/32>=7||f==6||f==7;left=bx-(wide?48:32);','wide=1;left=bx-48;')
c=sub(c,'bcycle>=2&&bcycle>=targetLastCycle097+2&&(!(bcycle%3)||(bossHP<=bossMaxHP/2&&!(bcycle%2)))','bcycle>=1&&(targetLastCycle097==NO_FRAME||bcycle>=targetLastCycle097+2)')
c=sub(c,'by=stage==5?78+((clockn/32)%12):','by=stage==5?64+((clockn/32)%5):')
# UFO travels continuously from its last highway position into its horizon arena.
c=sub(c,'bx=170-sceneclock/4;if(bx<112)bx=112;by=stage==5?78:132;','if(stage==5){u16 travel=sceneclock>120?120:sceneclock;bx=ufoEntryX098-16+(112-(ufoEntryX098-16))*(s16)travel/120;by=ufoEntryY098+(64-ufoEntryY098)*(s16)travel/120;}else{bx=170-sceneclock/4;if(bx<112)bx=112;by=132;}')
c=sub(c,'if(!boss)drawUfoMark();','if(!boss)ufoMark098();')
c=sub(c,'if(targetHit097(p,dmg,w==3))registered=1;','')
loc='for(i=0;i<6;i++)if(bolts[i].active){dx=ax[p]'
c=sub(c,loc,'if(boss&&targetState097==1){if(targetHit097(p,dmg,w==3)){hits[p]++;sound(7);}return;}\n'+loc)
c=sub(c,'if(bphase==1&&dx<18&&dy<18)','if(!targetState097&&bphase==1&&dx<18&&dy<18)')
c=sub(c,'if(w==1&&stage>=3)laserEvents[p]++;','if(w==4)laserEvents[p]++;')
c=sub(c,'cool[p]=w==2?4:w==1?(stage>=3?6:15):w==3?22:3;dmg=w==1?(stage>=3?2:3):w==3?6:1;','cool[p]=w==2?4:w==1?15:w==4?6:w==3?22:3;dmg=w==1?3:w==4?2:w==3?6:1;')
c=sub(c,'sound(w==0?0:w==1?4:w==2?5:6)','sound(w==0?0:w==1||w==4?4:w==2?5:6)')
c=c.replace('(weapon[i]==1&&stage>=3)','weapon[i]==4')
c=sub(c,'u16 weaponPiece096(u16 w,u16 i){if(w==1&&stage>=3)return weaponPieces096[24+i];return weaponPieces096[w*6+i];}','u16 weaponPiece096(u16 w,u16 i){return weaponPieces096[(w>4?0:w)*6+i];}')
c=replacefn(c,'u16 pickupArt063(void)','u16 pickupArt063(void){u16 w=nextWeapon098();return w-1;}')
start='text062(p?20:0,27,weapon[p]==0?"PISTOL":weapon[p]==1?(stage>=3?"LASER":"SHOTGUN"):weapon[p]==2?"Machine Gun":"ROCKET",12);'
c=sub(c,start,'weaponLabel098(p);')
c=sub(c,'for(j=0;j<3;j++)putMap(14+j,2,0x3c00+153+(badgeCollected(j)?1:0));','bossBadgeHud098();')
c=sub(c,'u16 bossBody063(s16 x,s16 y){','u16 bossBody063(s16 x,s16 y){')
# Protect marker OBJ order and sprite-line budget ahead of cosmetic/bolt sprites.
z=re.search(r'oamMap096\[128\]=\{([^}]+)\}',c);m=list(map(int,z.group(1).split(',')))
for a,b in [(54,40),(55,41),(56,42)]:m[a],m[b]=m[b],m[a]
c=c[:z.start(1)]+','.join(map(str,m))+c[z.end(1):];(P/'assets/oamMap096.bin').write_bytes(bytes(m))
c=sub(c,'budgetOne(24);budgetOne(25);for(i=32;','budgetOne(24);budgetOne(25);if(targetState097==1)for(i=54;i<57;i++)budgetOne(i);for(i=32;')
# Field pose publication is acknowledged in NMI only after these complete OBJs.
sig='void drawActor(u16 i)';a,b,body=fun(c,sig)
body=body.replace('if(e->pose>=6)e->dir=1;','if(e->pose>=6&&!entryActive098[i])e->dir=1;')
body=body.replace('((actorShown[i]%16>=8?4:0)+actorShown[i]%4)*4','(actorShown[i]%16)*4')
body=body.replace('u8 *b=stage==5','u8 *b=entryActive098[i]&&entryStyle098[i]==2?entryBounds098(e->kind)+entryFrame098[i]*4:stage==5')
body=body.replace('if(e->x+right>=0&&e->x+left<256&&e->y+b[3]>=HUD_BOTTOM&&e->y+b[1]<224)healthBar','if(e->x+right>=0&&e->x+left<256&&e->y+b[3]>=HUD_BOTTOM&&e->y+b[1]<224){actorDraw098[i]=1;actorDrawFrame098[i]=actorShown[i];}if(!entryActive098[i]&&e->x+right>=0&&e->x+left<256&&e->y+b[3]>=HUD_BOTTOM&&e->y+b[1]<224)healthBar')
c=c[:a]+body+c[b:]
c=c.replace('((idx%16>=8?4:0)+idx%4)*512','(idx%16)*512')
c=sub(c,'if(stage==5&&idx/16==1)m=', 'if(entryActive098[i]&&entryStyle098[i]==2)m=entryData098(foes[i].kind,1)+entryFrame098[i]*512;else if(stage==5&&idx/16==1)m=')
# prepareActor selects the authored entry drawing only while the entry is active.
c=sub(c,'actorSource=','actorSource=')
sig='void prepareActor(void)';a,b,body=fun(c,sig)
body=body.replace('((jobFrame%16>=8?4:0)+jobFrame%4)*2048','(jobFrame%16)*2048')
body=body.replace('actorSource=','actorSource=')
pos=body.index('actorTarget=')
body=body[:pos]+'if(entryActive098[jobSlot]&&entryStyle098[jobSlot]==2){u8 *src=entryData098(foes[jobSlot].kind,0);u16 offset=((u16 *)src)[jobFrame%8];unpackEntry098(src+offset);actorSource=entryStage098;}'+body[pos:]
c=c[:a]+body+c[b:]
c=sub(c,'if(stage==6&&!vesperForm){state=FAKEOUT;','deathFrame098=8;deathSince098=NO_FRAME;deathPoseTicks098=0;collapseReady098=0;deathX098=bx;deathY098=by;collapseStartY098=by;if(stage==6&&!vesperForm){state=FAKEOUT;')
c=replacefn(c,'void fakeoutStep(void)','void fakeoutStep(void){collapse098();}')
c=sub(c,'else{by=116+(deathClock<240?deathClock:240)/10;bx+=deathClock%8==0?(deathClock&8?2:-2):0;drawBoss();}','else{bx=deathX098;by=deathY098;drawBoss();}')
c=sub(c,'if(stage!=5||deathClock<240)smoke097();','smolder098();if(stage!=5&&poseReady098(deathFrame098,3)){if(deathSince098==NO_FRAME)deathSince098=videoFrames;else if(deathFrame098<13&&(u16)(videoFrames-deathSince098)>=40){deathFrame098++;deathSince098=NO_FRAME;}}')
c=sub(c,'hud();if(deathClock>=duration){','hud();if(deathClock>=duration&&(stage==5||poseReady098(13,10))){')
c=sub(c,'if((s16)(videoFrames-defeatReady)>=0&&(fire[0]==1||fire[1]==1||(!gun&&(pressed[0]&KEY_A))))finishChapter();','if((s16)(videoFrames-defeatReady)>=0&&dialogueEdge097())finishChapter();')
c=sub(c,'queuedShot[0]=queuedShot[1]=0;pending[0]=pending[1]=0;return;}','queuedShot[0]=queuedShot[1]=0;pending[0]=pending[1]=0;dialogueReset097();return;}')
c=sub(c,'bx=112;by=88;if(transformPage==1)','bx=deathX098;by=deathY098+(88-deathY098)*(s16)morphPose/15;if(transformPage==1)')
c=sub(c,'if(morphHold>=6)','if(morphHold>=8)')
c=sub(c,'edge=fire[0]==1||fire[1]==1||(!gun&&(pressed[0]&KEY_A));bx=deathX098','edge=dialogueEdge097();bx=deathX098')
c=sub(c,'bossDrawReady063=0;memcpy(oamMemory','bossDrawReady063=0;memcpy(oamMemory')
# Replay chapter completion can proceed without overwriting the campaign state.
c=sub(c,'void finishChapter(void){gateClear097();','void finishChapter(void){if(replayRun){gateClear097();boss=0;startDialogue(2);song(8);return;}gateClear097();')
v=sub(v,'label(0,2,replayRun?"FILE MENU":stage<6?"NEXT CHAPTER":"FILE MENU");','label(0,2,stage<6?"NEXT CHAPTER":"FILE MENU");')
v=sub(v,'else if(menuline==0&&replayRun)enter(FILEMENU);','')
v=sub(v,'void spawnEnemy(u16 i){','void spawnEnemy(u16 i){')
v=sub(v,'walkStamp097[i]=videoFrames;','walkStamp097[i]=videoFrames;actorVisible098[i]=NO_FRAME;actorDraw098[i]=0;walkLoops098[i]=travelRemainder098[i]=entryActive098[i]=0;')
v=sub(v,'e->active=1;wave++;','if(chaseActive)spawnEntry098(i);e->active=1;wave++;')
v=sub(v,'s16 sx,step;','s16 sx,step;if(chaseActive&&moveEntry098(i))return;')
v=sub(v,'if(giantSlot!=i&&e->age>=wait&&!attackVisible062(i)){e->age=wait-1;attackSent[i]=0;}','if(giantSlot!=i&&e->age>=wait){if(!walkLoops098[i]){e->age=wait-1;attackSent[i]=0;}else if(!attackVisible062(i)){e->age=wait-1;attackSent[i]=0;}}')
v=sub(v,'step=(difficulty==0?1:2)*logicStep;','travelRemainder098[i]+=(difficulty==0?1:2)*logicStep*4;step=travelRemainder098[i]/5;travelRemainder098[i]%=5;')
v=sub(v,'t=(entryAge[i]+i*29)%120;','t=(entryAge[i]*4/5+i*29)%120;')
a,b,grant=fun(v,'void grantSupply(u16 t,u16 p)');start=grant.index('else{for(w=0;');end=grant.index('}actingPlayer=2;',start)
grant=grant[:start]+'else{giveWeapon098();'+grant[end:];v=v[:a]+grant+v[b:]
v=sub(v,'itemY+8,1+(stage+section)%3','itemY+8,nextWeapon098()')
v=replacefn(v,'void roadRewardsLoad(void)','void roadRewardsLoad(void){setScreenOff();dmaCopyVram(roadAtlas098(),0x5800,2048);dmaCopyCGram((u8 *)&uiPal,224,32);setScreenOn();}')
v=sub(v,'u16 weaponTile(u16 w){return w==1&&stage>=3?249:128+w*4;}','u16 weaponTile(u16 w){return w==4?249:128+w*4;}')
q=replacefn(q,'u16 attackPermit097(u16 i)','u16 attackPermit097(u16 i){u16 j,n=0,cap=difficulty==0?(stage>=5?2:1):1+(stage>=2)+(stage>=4)+(difficulty==2&&stage>=1);if(cap>3)cap=3;for(j=0;j<3;j++)if(j!=i&&foes[j].active==1&&foes[j].age>=attackAt[j])n++;return n<cap;}')
q=replacefn(q,'u16 walkPose097(u16 i)','u16 walkPose097(u16 i){u16 shown=actorVisible098[i];if(shown!=NO_FRAME&&shown%8==walkWanted097[i]){if(walkSeen097[i]!=shown){walkSeen097[i]=shown;walkStamp097[i]=actorVisibleSince098[i];}else if((u16)(videoFrames-walkStamp097[i])>=10){walkWanted097[i]=(walkWanted097[i]+1)%6;if(!walkWanted097[i]){walkLoops098[i]++;completedWalks098++;}walkSeen097[i]=NO_FRAME;}}return walkWanted097[i];}')
q=sub(q,'targetHP097[i]=2;targetState097=1;','targetHP097[i]=5;targetState097=4;')
q=sub(q,'{180,168,156,192,182,172,162}','{240,230,220,280,265,250,235}');q=sub(q,'vesperForm?150:','vesperForm?220:')
q=sub(q,'f=frameShown==NO_FRAME?0:frameShown%16','f=frameShown==NO_FRAME?0:frameShown%32')
q=sub(q,'(k*14+f)*6','(k*32+f)*6');q=sub(q,'left=(k==7||f==6||f==7)?-48:-32','left=-48')
q=sub(q,'if(targetHP097[i]>1','if(targetHP097[i]>1') if 'if(targetHP097[i]>1' in q else q
q=sub(q,'targetHP097[i]>1?7:10','targetHP097[i]>2?7:10')
q=sub(q,'drawBoss();if(targetState097==1){','drawBoss();if(targetState097==4){if(poseReady098(stage==5?5:4,18)){targetState097=1;targetClock097=0;targetReady097=0;}return;}if(targetState097==1){')
q=q.replace('%16','%32')
q=sub(q,'else if(targetState097==2){expected=stage==5?5:targetClock097<32?6:7;','else if(targetState097==2){expected=stage==5?5:targetClock097<32?6:7;')
q=sub(q,'targetState097=0;bphase=4;btimer=0;','targetState097=0;bphase=4;btimer=0;')
q=replacefn(q,'void beamDraw097(void)', '''void beamDraw097(void){u16 j,id; s16 x,y,originX=bx+16,originY=by+24;beamX097=-16+(s16)(targetClock097*288/84);for(j=0;j<16;j++){id=j<6?48+j:j<12?26+j-6:16+j-12;x=originX+(beamX097-originX)*(s16)j/15;y=originY+(216-originY)*(s16)j/15;mappedEx(id*4,OBJ_SMALL,OBJ_SHOW);setObject(id*4,x-8,y-8,3,j&1,0,488,7);}}''')
q=sub(q,'hp[p]=replayRun?replayGate097.hp[p]:save.gateHP[j];','hp[p]=p<players?maxHP:0;')
q=sub(q,'state=REVEAL;bphase=0;','state=REVEAL;resetPose098();if(stage==5&&!ufoEntryValid098){ufoEntryX098=128;ufoEntryY098=78;}bphase=0;')
q=sub(q,'targetDraw097=targetLastCycle097=0;','targetDraw097=0;targetLastCycle097=NO_FRAME;')
# Preserve fresh-join timer scaling during both the preparatory pose and targets.
q=q.replace('if(targetState097==1){remain','if(targetState097==1||targetState097==4){remain')
c=sub(c,'else if(bphase==3)f=bossLunge()?(btimer<32?6:7):5;','else if(bphase==3)f=bossLunge()?(btimer<32?6:7):(stage==3&&bossShotSent?14:5);')
c=c.replace('bossVisiblePose063%32==5&&','(bossVisiblePose063%32==5||(stage==3&&bossVisiblePose063%32==14))&&')
c=sub(c,'if(stage==6)return bx+','if(stage==3)return bx+16;if(stage==6)return bx+')
c=sub(c,'s16 handY096(u16 h){return by-','s16 handY096(u16 h){if(stage==3)return by+15;return by-')
c=sub(c,'if(!morphDone&&frameShown==256+morphPose','if(!morphDone&&bossVisiblePose063==256+morphPose')
c=sub(c,'targetLastCycle097=0;targetState097=targetReady097=0;bossMaxHP=bossHealth063(1);','resetPose098();targetLastCycle097=NO_FRAME;targetState097=targetReady097=0;bossMaxHP=bossHealth063(1);')
c=editfn(c,'u8 *enemyBounds062(u16 i)',lambda s:s.replace('((idx%16>=8?4:0)+idx%4)*4','(idx%16)*4').replace('if(i==giantSlot','if(entryActive098[i]&&entryStyle098[i]==2)return entryBounds098(foes[i].kind)+entryFrame098[i]*4;if(i==giantSlot'))
for name in ['c','v','q']:
 text=locals()[name].replace('difficulty==0?360:difficulty==1?240:180','difficulty==0?324:difficulty==1?216:162').replace('difficulty==0?300:difficulty==1?180:120','difficulty==0?264:difficulty==1?156:102').replace('difficulty==0?384:difficulty==1?264:204','difficulty==0?348:difficulty==1?240:186').replace('difficulty==0?324:difficulty==1?204:144','difficulty==0?288:difficulty==1?180:126')
 if name=='c':c=text
 elif name=='v':v=text
 else:q=text
v=sub(v,'damageUntil[p]=videoFrames+60;','damageUntil[p]=videoFrames+(chaseActive?90:60);')
c=sub(c,'if((bphase!=2&&bphase!=3)||(bossVisiblePose063!=NO_FRAME&&bossVisiblePose063/32==(vesperForm&&stage==6?7:stage)&&bossVisiblePose063%32==expected&&(u16)(videoFrames-bossVisibleSince063)>=2))btimer+=logicStep;','if(bphase>1&&bphase<4){if(bossVisiblePose063!=NO_FRAME&&bossVisiblePose063/32==(vesperForm&&stage==6?7:stage)&&bossVisiblePose063%32==expected&&(u16)(videoFrames-bossVisibleSince063)>=2)btimer+=logicStep;}else if(!poseLength098&&bossVisiblePose063!=NO_FRAME&&bossVisiblePose063%32<4)btimer+=logicStep;')
q=sub(q,'{240,230,220,280,265,250,235}','{390,378,360,540,510,480,450}');q=sub(q,'vesperForm?220:','vesperForm?420:');q=sub(q,'if(!difficulty)targetLimit097+=30;else if(difficulty==2)targetLimit097-=12;','if(!difficulty)targetLimit097=targetLimit097*6/5;else if(difficulty==2)targetLimit097=targetLimit097*9/10;')
v=sub(v,'wave++;nextSpawn=clockn+(difficulty==0?105:difficulty==1?48:36);','wave++;nextSpawn=clockn+(difficulty==0?140-stage*5:difficulty==1?100-stage*7:80-stage*6);')
v=sub(v,'if(attackAt[i]<120)attackAt[i]=120;','if(attackAt[i]<120)attackAt[i]=120;attackAt[i]+=stage==0?60:stage==1?45:stage==2?25:stage==3?10:0;')
v=sub(v,'wind=difficulty==0?42:difficulty==1?32:28,','wind=(difficulty==0?42:difficulty==1?32:28)+(stage<2?16:stage==2?8:0),')
c=sub(c,'btimer>110-difficulty*20-(bossHP<=bossMaxHP/2?18:0)','btimer>(stage==0?150:stage==1?140:stage==2?125:stage==3?112:stage==4?100:stage==5?90:80)-difficulty*20-(bossHP<=bossMaxHP/2?12:0)')
c=sub(c,'(difficulty==0?40:difficulty==1?24:20)-(vesperForm?6:0)','(difficulty==0?40:difficulty==1?24:20)+(stage<2?16:stage==2?8:0)-(vesperForm?4:0)')
c=sub(c,'soundCounts[16]','soundCounts[17]') if 'soundCounts[16]' in c else c
c=sub(c,'if(kind>15)kind=3;','if(kind>16)kind=3;')
c=sub(c,'if(musicOn)spcPlay(0);track=n;','if(stage>=3)spcLoadEffect(sfxMap[n*16+4]);if(musicOn)spcPlay(0);track=n;')
c=sub(c,'sound(w==0?0:w==1||w==4?4:w==2?5:6)','sound(w==0?0:w==1?(stage>=3?16:4):w==4?4:w==2?5:6)')
c+='\n#include "v098.inc"\n'
(P/'src/nightfall.c').write_text(c);(P/'src/v085.inc').write_text(v);(P/'src/v097.inc').write_text(q)
d=(R/'data.asm').read_text()
for k in range(8):d+=f'\n.section "bossBridge098_{k}" superfree\nbossBridge{k}: .incbin "assets/bossBridge{k}.rle"\n.ends\n'
for k in [1,3,14,16]:
 for label,suffix in [('entry098','.rle'),('entryMask098','.bin'),('entryBounds098','.bin')]:
  filename=f'entry098_{k}' if label!='entryBounds098' else f'entryBounds098_{k}'
  d+=f'\n.section "{label}_{k}" superfree\n{label}_{k}: .incbin "assets/{filename}{suffix}"\n.ends\n'
d+='\n.section "roadRewards098laser" superfree\nroadRewards3: .incbin "assets/roadRewards3.pic"\n.ends\n'
d+='\n; LoROM banks7e/7f are CPU WRAM mirrors; never place code/data there.\n'
for bank in [126,127]:d+=f'\n.bank {bank} slot 0\n.org 0\n.section "reserved_cpu_wram_{bank}" force\n.dsb 32768,0\n.ends\n'
(P/'src/data.asm').write_text(d)
m=(P/'Makefile').read_text()
if 'src/v098.h' not in m:m+='\nsrc/nightfall.obj src/nightfall.ps: src/v098.h src/v098.inc\n'
(P/'Makefile').write_text(m)
print('Integrated v0.9.8 state, animation, targets, saves, weapons, menus and highway changes.')
