"""Reapply the v0.9.7 integration to the included v0.9.63 source reference."""
from pathlib import Path
import shutil
P=Path(__file__).resolve().parents[1];R=P/'assets/reference097';R.mkdir(exist_ok=True)
base=P.parent/'Cryptid_Nightfall_v0.9.63'
for n in ['src/nightfall.c','src/v085.inc','src/render082.asm','src/data.asm','Makefile']:
    ref=R/Path(n).name
    if not ref.exists():shutil.copy2(base/n,ref)
c=(R/'nightfall.c').read_text().replace('v0.9.63','v0.9.7')
v=(R/'v085.inc').read_text()
def sub(s,a,b):
    assert a in s,a[:100]
    return s.replace(a,b)
def function(s,signature,new):
    start=s.index(signature+'{');i=start+len(signature);depth=0;quote=None;escape=False
    for j in range(i,len(s)):
        q=s[j]
        if quote:
            if escape:escape=False
            elif q=='\\':escape=True
            elif q==quote:quote=None
        elif q in '\"\'':quote=q
        elif q=='{':depth+=1
        elif q=='}':
            depth-=1
            if not depth:return s[:start]+new+s[j+1:]
    raise AssertionError(signature)
prefix=c[c.index('typedef struct {u16 magic,version,created'):c.index('typedef struct {u16 magic,version,created')+c[c.index('typedef struct {u16 magic,version,created'):].index('\n')]
c=sub(c,prefix,prefix.replace('} Save;','} V7Save;')+'\n'+prefix.replace('scoreReservedEnd,check;','scoreReservedEnd,bossGate[3],gatePlayers[3],gateCredits[3],gateHP[6],gateWeapon[6],gateRounds[6],gateAmmo[6],gateHealthUsed[3],check;'))
c=sub(c,'Save save;V5Save','Save save;V7Save v7save;V5Save')
c=sub(c,'u16 checksum(void){','#include "v097.h"\nu16 checksum(void){')
c=sub(c,'save.version=7;','save.version=8;')
c=sub(c,'save.version==7&&save.check==checksum()','save.version==8&&save.check==checksum()')
key='/* Version6 reserved'
pos=c.index('if(save.magic==0x4e46&&save.version==6)')
c=c[:pos]+'''consoleLoadSram((u8 *)&v7save,sizeof(V7Save));p=(u16 *)&v7save;for(i=0;i<55;i++)c^=p[i]+i*31;
if(v7save.magic==0x4e46&&v7save.version==7&&v7save.check==c){memset(&save,0,sizeof(Save));memcpy(&save,&v7save,110);writeSave();return;}c=0x71a3;
'''+c[pos:]
c=sub(c,'memset(save.runTotal,0,48);','memset(save.bossGate,0,72);memset(save.runTotal,0,48);')
c=sub(c,'save.checkpoint[slot]=0;save.badgesHi[slot]=0;','save.checkpoint[slot]=0;save.bossGate[slot]=0;save.badgesHi[slot]=0;')
c=sub(c,'if(s==FILEMENU){replayRun=0;runActive=0;}','if(s==FILEMENU){replayRun=0;runActive=0;replayGate097.valid=0;}')
c=sub(c,'if(save.checkpoint[slot])sprintf(t,"CONTINUE CH%d",save.next[slot]+1);','if(save.bossGate[slot])strcpy(t,"CONTINUE BOSS");else if(save.checkpoint[slot])sprintf(t,"CONTINUE CH%d",save.next[slot]+1);')
c=sub(c,'void startChapter(u16 n){u16 p;','void startChapter(u16 n){u16 p;if(n&&gateExists097()){restoreGate097=1;resumeSection=section=1;resumeBattle=1;players=replayRun?replayGate097.players:save.gatePlayers[slot];beginStage();return;}if(!n)gateClear097();')
c=sub(c,'resumeBattle=0;continueSection();}','resumeBattle=0;continueSection();if(restoreGate097){restoreGate097=0;gateLoad097();}}')
c=sub(c,'roadStopped=0;bossFlash=0;entrancePending096=0;','roadStopped=0;bossFlash=0;targetState097=0;flashValid097=0;memset(supplyAge097,0,sizeof(supplyAge097));memset(supplyStarted097,0,sizeof(supplyStarted097));memset(lootStarted097,0,sizeof(lootStarted097));entrancePending096=0;')
c=sub(c,'if(section)crate[6]=2;','if(section)crate[6]=2;if(difficulty)crate[4]=2;')
c=sub(c,'void finishChapter(void){if(!replayRun)save.checkpoint[slot]=0;','void finishChapter(void){gateClear097();if(!replayRun)save.checkpoint[slot]=0;')
c=sub(c,'boss=0;startDialogue(2);song(8);','boss=0;if(stage==6&&!replayRun)startEnding();else startDialogue(2);song(8);')
start=c.index('releaseGiant();actorPending=0;actorJobReady=0;coverLast=999;bossIntroPage=99;',c.index('void combat(void)'))
end=c.index('return;}}',start)
c=c[:start]+'startBoss097(1);'+c[end:]
c=sub(c,'edge=raw&~oldraw;oldraw=raw;','edge=raw&~oldraw;oldraw=raw;if(edge&0x80)dialogPress097[0]++;if(edge&0x40)dialogPress097[1]++;')
start=c.index('if(gunstart&2){',c.index('void inputs(void)'))
fragment=c[start:];depth=0
for j,q in enumerate(fragment[fragment.index('{'):],fragment.index('{')):
    if q=='{':depth+=1
    elif q=='}':
        depth-=1
        if not depth:break
c=c[:start]+'if(gunstart&2)join097();if(players==1&&state==PLAY&&fire[1]==1){join097();fire[1]=0;}'+c[start+j+1:]
c=sub(c,'void startDialogue(u16 k){','void startDialogue(u16 k){dialogueReset097();')
c=sub(c,'void startTransform(void){','void startTransform(void){dialogueReset097();targetState097=0;')
for name in ['dialogReady','bossTalkReady','transformReady']:
    c=c.replace(name+'=videoFrames+120',name+'=videoFrames+60')
c=sub(c,'edge=(fire[0]||fire[1]||gunstart||(pressed[0]&KEY_START)||(!gun&&(pressed[0]&KEY_A)))','edge=dialogueEdge097()')
c=c.replace('edge=fire[0]==1||fire[1]==1||gunstart||(pressed[0]&KEY_START)||(!gun&&(pressed[0]&KEY_A))','edge=dialogueEdge097()')
c=c.replace('if(sceneclock>300){state=PLAY;','if(sceneclock>300||(sceneclock>=60&&edge)){state=PLAY;')
c=sub(c,'void bossStep(void){u16 t,attack=bossLunge(),expected;','void bossStep(void){u16 t,attack=bossLunge(),expected;if(targetState097){targetStep097();return;}if(bphase==1&&bcycle>=2&&bcycle>=targetLastCycle097+2&&(!(bcycle%3)||(bossHP<=bossMaxHP/2&&!(bcycle%2)))){targetBegin097();targetStep097();return;}')
c=sub(c,'btimer>135-difficulty*25','btimer>110-difficulty*20-(bossHP<=bossMaxHP/2?18:0)')
c=sub(c,'difficulty==1?30:26','difficulty==1?24:20')
c=sub(c,'bossHP<=bossMaxHP/2?72:100','bossHP<=bossMaxHP/2?48:72')
c=sub(c,'if(btimer>(stage==5?144:100))','if(btimer>=52&&bossShotSent==2&&stage>=3&&bossHP<=bossMaxHP/2){launch(handX096(0)-16,handY096(0)-16,1);bossShotSent=3;}if(stage==5&&btimer>=52&&bossShotSent==1){launch(handX096(0)-16,handY096(0)-16,1);bossShotSent=3;}if(btimer>(stage==5?144:100))')
c=sub(c,'if(state==FAKEOUT)f=8;','if(targetState097==1)f=stage==5?5:4;else if(targetState097==2)f=stage==5?5:targetClock097<32?6:7;else if(targetState097==3)f=5;else if(state==FAKEOUT)f=8;')
c=sub(c,'else if(stage==5&&bphase==4)f=7;','else if(stage==5&&bphase==4)f=0;')
c=sub(c,'bossFlash?1:0','0')
c=sub(c,'if(bphase==3&&stage!=5&&bossLunge())','if(!targetState097&&bphase==3&&stage!=5&&bossLunge())')
c=sub(c,'u16 registered=bossBody063(ax[p],ay[p]),bonus=0;','u16 registered=bossBody063(ax[p],ay[p]),bonus=0;if(targetHit097(p,dmg,w==3))registered=1;')
c=sub(c,'u16 id=(h?26:20)+j;','u16 id=(h?26:48)+j;')
c=sub(c,'count=stage==6?2:1;if(stage==5)return;','count=stage==6?2:1;if(stage==5||targetState097)return;')
c=sub(c,'void startBossDeath(void){u16 i;','void startBossDeath(void){u16 i;targetState097=targetDraw097=targetReady097=0;')
c=sub(c,'if(stage!=5||deathClock<240)for(j=0;j<(stage==5?4:3);j++)if((deathClock+j*8)%32<22)sprite(16+j,bx-(stage==5?56:16)+j*(stage==5?36:24),by-24+(j%2)*32,stage==5?4:5,(deathClock/4)&1);','if(stage!=5||deathClock<240)smoke097();')
c=sub(c,'hud();if(deathClock>=duration){if(stage==5){','if(stage==5&&entranceShown096==6&&!entrancePending096)roadStopped=1;hud();if(deathClock>=duration){if(stage==5){')
c=sub(c,'if(!textBusy&&columnPending){','if(vblank_flag&&targetState097==1&&targetDraw097)targetReady097=1;flashPhase097++;if(flashPhase097==3)flashPhase097=0;flashPalette097=bossFlash&&!flashPhase097?512:0;flashPublish097();\nif(!textBusy&&columnPending){')
c=sub(c,'if(counterFlash096)counterFlash096=','targetDraw097=0;if(counterFlash096)counterFlash096=')
c=sub(c,'else {bossStep();bossSupplyStep();}','else {bossStep();bossSupplyStep();}if(!boss)supplies097();')
c=sub(c,'}textdirty=0;}\nvoid drawCover','}if(players==1&&state==PLAY){text062(20,25,"Pull Trigger",12);text062(20,27,"To Join",12);}textdirty=0;}\nvoid drawCover')
c=sub(c,'void dropLoot096(u16 i){u16 n=lootNext096,threshold[4]={4,9,15,22};','void dropLoot096(u16 i){u16 n=lootNext096,threshold[4]={4,9,15,22};')
c=sub(c,'lootType096[n]=supplyType[n*2+1];','lootType096[n]=supplyType[n*2+1];lootStarted097[n]=0;if(lootType096[n]==2){lootActive096[n]=0;return;}')
c=sub(c,'lootAge096[i]+=logicStep;if(lootAge096[i]>(difficulty==0?480:difficulty==1?360:300))','if(lootWX096[i]-(s16)camera>=0&&lootWX096[i]-(s16)camera<=240)lootStarted097[i]=1;if(lootStarted097[i])lootAge096[i]+=logicStep;if(lootAge096[i]>(difficulty==0?384:difficulty==1?264:204))')
c=sub(c,'x=lootWX096[i]-camera;y=lootY096[i]','if(lootAge096[i]>(difficulty==0?324:difficulty==1?204:144)&&((clockn/8)&1))continue;x=lootWX096[i]-camera;y=lootY096[i]')
c=sub(c,'if(s==40){','if(s==42){bgInitTileSet(1,&scene42,&pal42,0,&scene42_end-&scene42,224,BG_16COLORS,0);bgInitMapSet(1,&map42,2048,SC_32x32,0x7800);}\nif(s==43){bgInitTileSet(1,&scene43,&pal43,0,&scene43_end-&scene43,224,BG_16COLORS,0);bgInitMapSet(1,&map43,2048,SC_32x32,0x7800);}\nif(s==40){')
c=sub(c,'endingKind==4?40:endingKind==0?41:heroScene()','endingKind==4?40:endingKind==0?41:endingKind==1?42:endingKind==2?43:35')
c=sub(c,'dmaCopyCGram(&effects090,240,32);\nif(s==0)','dmaCopyCGram(&effects090,240,32);dmaCopyCGram(&uiPal,160,32);\nif(s==0)')
import re
q=re.search(r'oamMap096\[128\]=\{([^}]+)\}',c);nums=list(map(int,q.group(1).split(',')))
nums[30],nums[44]=nums[44],nums[30];nums[31],nums[45]=nums[45],nums[31]
c=c[:q.start(1)]+','.join(map(str,nums))+c[q.end(1):]
(P/'assets/oamMap096.bin').write_bytes(bytes(nums))
c=sub(c,'resumeBattle=1;players=replayRun?','resumeBattle=1;for(p=0;p<2;p++){scoreP[p]=replayRun?replayGate097.score[p]:save.runTotal[slot*2+p];chapterBase[p]=replayRun?replayGate097.base[p]:save.chapterStart[slot*2+p];}players=replayRun?')
c=sub(c,'bossMaxHP=bossHealth063(1);','targetLastCycle097=0;targetState097=targetReady097=0;bossMaxHP=bossHealth063(1);')
c+='\n#include "v097.inc"\n'
v=sub(v,'amount=heavy?(difficulty==0?4:5):(difficulty==0?2:3);','amount=heavy==2?maxHP/4:heavy?(difficulty==0?4:5):(difficulty==0?2:3);')
v=sub(v,'credits--;spentCredits++;','credits--;spentCredits++;gateCredits097();')
v=sub(v,'attackSent[i]=0;walkCycle[i]=0;','attackSent[i]=0;walkCycle[i]=0;walkWanted097[i]=0;walkSeen097[i]=NO_FRAME;walkStamp097[i]=videoFrames;')
v=sub(v,'difficulty==1?62:48','difficulty==1?48:36')
v=sub(v,'role=chaseActive?1:attackRole[e->kind];','role=chaseActive?1:attackRole[e->kind];if(difficulty&&(e->kind==3||e->kind==5||e->kind==6))role=2;')
v=sub(v,'if(e->age<wait){step=','if(e->age>=wait&&!attackPermit097(i)){e->age=wait-1;attackSent[i]=0;}if(e->age<wait){step=')
v=sub(v,'e->pose=(walkAge062[i]/10)%6;','e->pose=walkPose097(i);')
v=sub(v,'if(t==2){if(credits<20)credits++;creditsTaken++;}','if(t==2){return;}')
v=function(v,'void bossSupplyStep(void)',r'''void bossSupplyStep(void){u16 p,critical=0,limit=difficulty==0?360:difficulty==1?240:180;for(p=0;p<players;p++)if(hp[p]&&!retired[p]&&hp[p]<=maxHP/4)critical=1;if(!bossDropActive&&critical&&!bossHealthDrops063){bossHealthDrops063=1;gateHeal097();bossDropActive=1;bossDropType=1;bossDropAge=0;bossDropX=players==1?128:hp[0]<hp[1]?64:192;bossDropY=HUD_BOTTOM;}else if(bphase==4&&!(bcycle%2)&&bcycle<8&&bossDropLast!=bcycle&&!bossDropActive){bossDropLast=bcycle;bossDropActive=1;bossDropAge=0;bossDropType=0;bossDropX=bcycle%4?184:48;bossDropY=HUD_BOTTOM;}if(bossDropActive){bossDropAge+=logicStep;bossDropY=HUD_BOTTOM+(bossDropAge<96?bossDropAge:96)*4/3;if(bossDropAge>limit+60)bossDropActive=0;}}''')
start=v.index('n=(clockn/18)&1?14:7;');end=v.index('}}else if(chaseActive',start)
v=v[:start]+'drawBadge097(i);'+v[end:]
v=sub(v,'if(itemSize&&itemX>=-31&&itemX<256&&crate[i]<2){','if(itemSize&&itemX>=-31&&itemX<256&&crate[i]<2){if(supplyStarted097[i]&&supplyAge097[i]>limit-60&&((clockn/8)&1))continue;')
v=v.replace('endingKind*3+endingPage','endingOffsets097[endingKind]+endingPage')
v=v.replace('endingPage==3','endingPage==endingCounts097[endingKind]')
v=sub(v,'void startEnding(void){','void startEnding(void){dialogueReset097();')
v=sub(v,'edge=fire[0]||fire[1]||gunstart||(pressed[0]&KEY_START)||(!gun&&(pressed[0]&KEY_A))','edge=dialogueEdge097()')
v=v.replace('endingReady=videoFrames+120','endingReady=videoFrames+60')
v=sub(v,'if(textdirty){clearText();dialoguePanel();centered(2,(char *)endingTitles[endingKind]);','if(textdirty){dialoguePanel();centered(2,(char *)endingTitles[endingKind]);')
v=sub(v,'endingLast=videoFrames;clearText();textdirty=1;','endingLast=videoFrames;textdirty=1;')
v=sub(v,'else if(menuline==1)startChapter(0);','else if(menuline==1){gateClear097();startChapter(0);}')
pages=[
['MERCER: I survived again.\nTRAINER: You are welcome.','VALE: The casualty report\nis suspiciously optimistic.','TRAINER: Unlimited courage.\nAmmunition sold separately.','MERCER: We still reload?\nVALE: Union regulations.','TRAINER: Case closed.\nPlease pretend to struggle.'],
['VALE: Survivors accounted\nfor. Coats: less successful.','MERCER: First case closed.\nIs smoke normal on a report?','VALE: Only on page three.\nWelcome to the department.'],
['MERCER: Reactor is dead.\nThat radio keeps breathing.','VALE: Somebody left early.\nThey packed the useful bits.','MERCER: Another lead. Fine.\nThis time I bill mileage.'],
['VALE: Samples sealed. Names\nrestored. No more subjects.','MERCER: He wanted a legacy.\nHe got an evidence locker.','VALE: Breakfast is on CBI.\nKeep the receipt this time.'],
['MERCER: Every lab went dark.\nEveryone came home alive.','VALE: Ask for overtime pay.\nWorld rescue is billable.','MERCER: Sunrise. No sirens.\nLet us keep it that way.']]
assert all(len(line)<=28 for group in pages for text in group for line in text.splitlines())
import json
(P/'assets/ending-dialogue-v097.json').write_text(json.dumps(pages,indent=2)+'\n')
a=v.index('static const char *endings[15]');b=v.index('\nvoid startEnding',a)
flat=[text for group in pages for text in group]
v=v[:a]+'static const u16 endingOffsets097[5]={0,5,8,11,14},endingCounts097[5]={5,3,3,3,3};\nstatic const char *endings[17]={\n'+',\n'.join(json.dumps(t) for t in flat)+'\n};\n'+v[b:]
(P/'src/nightfall.c').write_text(c);(P/'src/v085.inc').write_text(v)
m=(R/'Makefile').read_text().replace('v0.9.63','v0.9.7')+'\nsrc/nightfall.obj src/nightfall.ps: src/v097.h src/v097.inc\n'
(P/'Makefile').write_text(m)
d=(R/'data.asm').read_text()
for n in [42,43]:d+=f'\n.section "v097_scene{n}" superfree priority 110\nscene{n}: .incbin "assets/scene{n}.pic"\nscene{n}_end:\n.ends\n.section "v097_map{n}" superfree\nmap{n}: .incbin "assets/scene{n}.map"\npal{n}: .incbin "assets/scene{n}.pal"\n.ends\n'
d+='\n.section "v097_effect_data" superfree\nbossTargets097: .incbin "assets/bossTargets097.bin"\nsmokePal097: .incbin "assets/smoke097.pal"\n.ends\n'
(P/'src/data.asm').write_text(d)
asm=(R/'render082.asm').read_text()+r'''
.section "flash097" superfree
flashPublish097:
 php
 rep #$30
 lda.l boss
 beq flash097exit
 lda.l state
 cmp #3
 beq flash097active
 cmp #4
 bne flash097exit
flash097active:
 lda.l vblank_flag
 beq flash097cached
 ldx #0
 ldy #254
flash097copy:
 lda.l oamMemory,y
 and #$f1ff
 sta.l flashCache097,x
 iny
 iny
 iny
 iny
 inx
 inx
 cpx #24
 bne flash097copy
 lda #1
 sta.l flashValid097
flash097cached:
 lda.l flashValid097
 beq flash097exit
 lda #127
 sta.l flashAddress097
 ldx #0
flash097write:
 lda.l flashAddress097
 sta.l $2102
 lda.l flashCache097,x
 ora.l flashPalette097
 sep #$20
 sta.l $2104
 xba
 sta.l $2104
 rep #$20
 lda.l flashAddress097
 inc a
 inc a
 sta.l flashAddress097
 inx
 inx
 cpx #24
 bne flash097write
flash097exit:
 plp
 rtl
.ends
'''
# 65816 long indexed loads support X, not Y: use a separate cache index.
asm=asm.replace('ldx #0\n ldy #254','ldx #254\n ldy #0').replace('lda.l oamMemory,y','lda.l oamMemory,x').replace('sta.l flashCache097,x\n iny\n iny\n iny\n iny\n inx\n inx\n cpx #24','sta flashCache097,y\n inx\n inx\n inx\n inx\n iny\n iny\n cpy #24')
start=asm.index(' ldx #254\n ldy #0',asm.index('flashPublish097:'));end=asm.index(' lda #1\n sta.l flashValid097',start)
asm=asm[:start]+''.join(f' lda.l oamMemory+{254+i*4}\n and #$f1ff\n sta.l flashCache097+{i*2}\n' for i in range(12))+asm[end:]
for i,(op,label) in enumerate([('beq','flash097exit'),('bne','flash097exit'),('beq','flash097cached')]):
    while ' '+op+' '+label in asm:
        fresh='flash097far'+str(i)+'_'+str(asm.index(' '+op+' '+label))
        asm=asm.replace(' '+op+' '+label,' '+('bne' if op=='beq' else 'beq')+' '+fresh+'\n jmp '+label+'\n'+fresh+':',1)
(P/'src/render082.asm').write_text(asm)
for f in [P/'tools/verify.py',P/'qa/smoke_v08.py']:
    f.write_text(f.read_text().replace('v0.9.63','v0.9.7'))
print('Integrated v0.9.7 mechanics, migration, input and ending scripts.')
