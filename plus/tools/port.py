"""Generate a native mechanics translation unit from the preserved SNES C.

Source-level overrides replace hardware adapters, never silently edit the
reference. The generated manifest records every replaced function.
"""
from pathlib import Path
import re, json, hashlib

ROOT=Path(__file__).resolve().parents[1]
REF=ROOT/'reference/snes-v1.0.3'
OUT=ROOT/'build'
OUT.mkdir(exist_ok=True)

def expand(name, seen=None):
    seen=set() if seen is None else seen
    if name in seen:return ''
    seen.add(name)
    s=(REF/name).read_text()
    def inc(m):
        n=m[1]
        if n in ('sweepData102.inc','arenaData102.cinc','art103.inc'):return ''
        return expand(n,seen)
    return re.sub(r'^#include "([^"]+)"',inc,s,flags=re.M)

def closing(s,start):
    n=1;i=start+1;quote='';comment=''
    while n:
        c=s[i];d=s[i:i+2]
        if comment=='//':
            if c=='\n':comment=''
        elif comment=='/*':
            if d=='*/':comment='';i+=1
        elif quote:
            if c=='\\':i+=1
            elif c==quote:quote=''
        elif d in ('//','/*'):comment=d;i+=1
        elif c in ('"',"'"):quote=c
        elif c=='{':n+=1
        elif c=='}':n-=1
        i+=1
    return i

def functions(s):
    out={}
    pattern=r'\b((?:void|int|u16|s16|u32|s32|u8\s*\*)\s*(\w+)\s*\([^;{}]*?\))\s*\{'
    for m in re.finditer(pattern,s):
        out[m[2]]=(m.start(),closing(s,m.end()-1),m[1])
    return out

s=expand('nightfall.c')
original=s
s=s.replace('#include <snes.h>','#include "../src/platform.h"')
s=s.replace('#define REG(a) (*(volatile u8 *)(a))','#define REG(a) native_registers[(unsigned)(a)&65535]')
s=s.replace('(volatile u16 *)0x700200','(volatile u16 *)(native_sram+512)')
s=s.replace('%llu','%u')
# Permit badge shots during recoil while preserving boss-body invulnerability.
assert 'if(boss){if(targetState097==5)return;}' in s
s=s.replace('if(boss){if(targetState097==5)return;}','')
assert 'if(!boss&&hitLoot096(p))return;if(hitPickup(p))return;' in s
s=s.replace('if(!boss&&hitLoot096(p))return;if(hitPickup(p))return;','if(!boss&&hitLoot096(p))return;if(hitPickup(p))return;if(boss&&targetState097==5)return;')

version=re.search(r'#define CN_VERSION "([^"]+)"',(ROOT/'src/version.h').read_text())[1]
s=s.replace('v1.0.3','Plus '+version).replace('BUILT WITH PVSNESLIB','NATIVE LIBRETRO / 1080P')

# Asset labels are kept only for bounds/metadata references. Rendering does not
# read the old palette/tile artwork. Bounds arrays retain their exact bytes.
labels=[]
for m in re.finditer(r'extern char ([^;]+);',s):
    labels.extend(x.strip() for x in m[1].split(','))
s=re.sub(r'extern char [^;]+;','',s)
labels=sorted(set(labels))
assets=REF/'metadata'
data='\n'.join(p.read_text() for p in REF.glob('*') if p.suffix in ('.asm','.inc'))
mapping={m[1]:m[2] for m in re.finditer(r'(\w+):\s*\.incbin "assets/([^"]+)"',data)}
decl=[]
for name in labels:
    p=assets/mapping.get(name,'__missing__')
    if ('Bounds' in name or 'bounds' in name or name in ('handAnchors100','growWide','roadBends086','roadOffsets092')) and p.is_file():
        b=p.read_bytes();decl.append('unsigned char '+name+'[]={'+','.join(map(str,b))+'};')
    else:decl.append('unsigned char '+name+'[16];')
s=s.replace('#include "../src/platform.h"','#include "../src/platform.h"\n'+'\n'.join(decl))

override_text=(ROOT/'src/adapters.inc').read_text()
overrides=functions(override_text)
sourcefuncs=functions(s)
aliases={'join097':'joinOriginalPlus','initEncounter':'initEncounterOriginalPlus','targetStep097':'targetStepOriginalPlus','bossHealth063':'bossHealthOriginalPlus','spawnEntry098':'spawnEntryOriginalPlus','moveEnemy':'moveEnemyOriginalPlus','beginGiant':'beginGiantOriginalPlus','launch':'launchOriginalPlus','readSave':'readSaveOriginalPlus','debrief':'debriefOriginalPlus','enter':'enterOriginalPlus','spawnEnemy':'spawnEnemyOriginalPlus','encounterStep':'encounterStepOriginalPlus','initialsStep108':'initialsStepOriginalPlus','setupSupplies088':'setupSuppliesOriginalPlus','supplyChoice088':'supplyChoiceOriginalPlus','resetBadge104':'resetBadgeOriginalPlus','badgeTouch104':'badgeTouchOriginalPlus','grantSupply':'grantSupplyOriginalPlus','bossSupplyStep':'bossSupplyOriginalPlus','dropLoot096':'dropLootOriginalPlus','menus':'menusOriginalPlus','bossStep':'bossStepOriginalPlus','killEnemy':'killEnemyOriginalPlus','startBossDeath':'startBossDeathOriginalPlus'}
clones=[]
for name,alias in aliases.items():
    a,b,_=sourcefuncs[name]
    body=s[a:b]
    if name=='moveEnemy':
        # Original 32..224 viewport fences do not describe a 1920px actor.
        # Clock attacks from complete rendered visibility, with readable windups.
        body=body.replace('sx>=32&&sx<=224','cn_actor_in_play(i)')
        body=body.replace('(sx<32||sx>224)','!cn_actor_in_play(i)')
        body=body.replace('!walkLoops098[i]&&walkWanted097[i]<(difficulty?4:8)','!nativeWalkReadyPlus(i)')
    if name=='encounterStep':body=body.replace('(chaseActive?2:3)','nativeEnemyCapPlus()')
    if name=='menus':body=body.replace('stage=list[menuline];creditMode106=1;', 'stage=list[menuline];creditMode106=0;')
    clones.append(re.sub(r'\b'+name+r'\b',alias,body,count=1))
s+='\n'+'\n'.join(clones)+'\n'
sourcefuncs=functions(s)
replaced=[]
for name,(start,end,signature) in sorted(sourcefuncs.items(),key=lambda x:-x[1][0]):
    if name in overrides:
        a,b,_=overrides[name];s=s[:start]+override_text[a:b]+s[end:];replaced.append(name)

# Prototypes allow the original TCC-compatible definition order in C99.
allfuncs=functions(s)
protos='\n'.join(v[2]+';' for v in allfuncs.values())
extra='\n'.join(override_text[a:b] for name,(a,b,_) in overrides.items() if name not in sourcefuncs)
protos+='\n'+'\n'.join(sig+';' for n,(a,b,sig) in overrides.items() if n not in sourcefuncs)
pos=s.index('u16 countBadges(')
s=s[:pos]+protos+'\n'+s[pos:]
s+='\n'+extra+'\n#include "../src/renderer.inc"\n#include "../src/audio.inc"\n#include "../src/profiles.inc"\n#include "../src/leaderboard.inc"\n#include "state.inc"\n#include "../src/core.inc"\n'

# Enumerate only writable original gameplay objects; pointer-valued upload
# adapters and constant lookup tables are deliberately absent from states.
globals_only=original
for a,b,_ in sorted(functions(globals_only).values(),reverse=True):globals_only=globals_only[:a]+globals_only[b:]
globals_only=re.sub(r'/\*.*?\*/|//[^\n]*','',globals_only,flags=re.S)
globals_only=re.sub(r'^#.*$','',globals_only,flags=re.M)
globals_only=re.sub(r'typedef\s+struct\s*\{[^}]*\}\s*\w+\s*;','',globals_only,flags=re.S)
objects=[]
for stmt in globals_only.split(';'):
    m=re.fullmatch(r'\s*(?:volatile\s+)?(?:u16|s16|u32|s32|u8|s8|Enemy|Bolt|Save|V9Save|ReplayGate097|Stats108|char)\s+(.+)',stmt,re.S)
    if not m or '(' in m[1] or '*' in m[1]:continue
    parts=[];level=0;start=0
    for i,c in enumerate(m[1]):
        if c in '[{':level+=1
        if c in ']}':level-=1
        if c==',' and level==0:parts.append(m[1][start:i]);start=i+1
    parts.append(m[1][start:])
    for part in parts:
        n=re.match(r'\s*(\w+)',part)
        if n and n[1] not in objects:objects.append(n[1])
objects+=['cn_actor_moving','cn_weapon_drop_at','cn_health_drop_due','cn_health_drops','cn_scenery_visit','cn_barrel_world','cn_barrel_floor','cn_barrel_start','cn_supply_start','cn_walk_phase','cn_walk_clock','cn_boss_stride','cn_ufo_visible_x','cn_ufo_visible_frame','cn_damage_kind','cn_damage_frame','cn_actor_facing','cn_actor_remainder','cn_actor_last_x','cn_actor_turn','cn_lunge_x','cn_lunge_floor','cn_lunge_height','cn_boss_badge','cn_health_serial','cn_usage','native_frame','native_scene','native_sram','native_textmap','native_pad','native_x','native_y','native_off','native_previous','native_effect_counter','cn_music_pos','native_music','cn_voices','cn_badge_crates','cn_badge_center','cn_reward_context','cn_board_submitted','cn_board_previous','cn_case_id','cn_case_name','cn_case_draft','cn_case_selected','cn_case_key','cn_boss_walk_tick','cn_sweep_elapsed','cn_melt_w','cn_melt_h','cn_melt_x','cn_melt_floor','cn_desperation_active','cn_desperation_used','cn_loot_wx','cn_loot_ground','cn_loot_lift','cn_audio_return','cn_board_return','cn_menu_labels','cn_menu_count','cn_case_caps','cn_case_default','cn_case_suggested','cn_case_focus','cn_case_aim_x','cn_case_aim_y','cn_initial_key','cn_barrel_used','cn_barrel_born','cn_barrel_x','cn_barrel_y']
state='typedef struct {void *p;size_t n;} NativeStateObject;\nstatic NativeStateObject state_objects[]={\n'+''.join('{(void *)&'+n+',sizeof('+n+')},\n' for n in objects)+'};\n'
(OUT/'state.inc').write_text(state)
(OUT/'state-objects.json').write_text(json.dumps(objects,indent=2))
(OUT/'game.c').write_text(s)
(OUT/'port-manifest.json').write_text(json.dumps(dict(baseline='SNES v1.0.3',source_sha256=hashlib.sha256((REF/'nightfall.c').read_bytes()).hexdigest(),overridden_functions=sorted(replaced),adapter_functions=sorted(set(overrides)-set(sourcefuncs)),native_asset_bounds=[n for n in labels if 'Bounds' in n or 'bounds' in n]),indent=2))
print('Generated native mechanics:',len(s),'bytes;',len(replaced),'hardware adapters replaced')
