"""Build a compact illustrated roster/animation guide from shipped art."""
from pathlib import Path
from io import BytesIO
import re,json
from PIL import Image,ImageOps
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont("GuideSans","/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
ROOT=Path(__file__).resolve().parents[1]
rosters=[[0,3,4,5,6,7],[1,3,4,5,6,7],[2,3,5,6,7],[5,7,10,12,14],[8,9,10,11,13,14],[1,3,14,16],[8,9,10,11,13,16]]
bosses=['Blackwood Brute','Mothman','River Monster','Sandstrider','Containment Warden','Strange Saucer','Dr Vesper','Vesperoth']
out=ROOT/'docs/PLUS-GUIDE.pdf';c=Canvas(str(out),pagesize=(842,595));c.setTitle('Cryptid Nightfall Plus v0.4 - Complete field and animation guide');c.setAuthor('RC Long / Codex / GPT');page=0

def text(s,x,y,size=12):
 c.setFillColorRGB(.88,.91,.90);c.setFont('GuideSans',size);c.drawString(x,y,s)
def new(title):
 global page
 if page:c.showPage()
 page+=1;c.setFillColorRGB(.025,.045,.065);c.rect(0,0,842,595,fill=1,stroke=0);text(title,34,555,22);text('Cryptid Nightfall Plus v0.4  |  '+str(page),34,20,9)
def art(name,x,y,w,h):
 p=ROOT/'assets/art'/(name+'.jpg');im=Image.open(p).convert('RGBA');alpha=p.with_name(name+'.alpha.png')
 if alpha.exists():im.putalpha(Image.open(alpha).convert('L'))
 if name in ('enemy-04','enemy-04-extra'):
  cw,ch=im.width//4,im.height//4
  for f in range(4,8):
   box=(f%4*cw,f//4*ch,(f%4+1)*cw,(f//4+1)*ch);im.paste(ImageOps.mirror(im.crop(box)),box)
 bg=Image.new('RGBA',im.size,(18,28,37,255));bg.alpha_composite(im);bg=bg.convert('RGB');bg.thumbnail((1000,700));b=BytesIO();bg.save(b,format='JPEG',quality=76);b.seek(0);c.drawImage(ImageReader(b),x,y,w,h,preserveAspectRatio=True,anchor='c')
new('Field guide and verification notes')
for i,s in enumerate(['Native 1920 x 1080 libretro campaign; 60 Hz target; 48 kHz stereo.',
 'Gameplay: left analog absolute aim, B trigger, A reload/back. Menus: D-pad selection.',
 'Start begins/pauses; P2 Start joins. Select/Minus opens the title leaderboard.',
 'D-pad browses named saves. Save files live below the RetroArch save directory.',
 'This is a complete-campaign test candidate, not a Windows-certified release.',
 'Linux automated scenarios passed; physical Wiimotes/VirtualHere need playtesting.',
 'Chapter artwork is prewarmed; Windows timing still needs target-machine testing.',
 'The animation sheets below are the actual shipped art, read left to right by row.',
 'Painted keys are combined with native motion; keys do not imply playback FPS.']):text(s,34,505-i*27)
new('v0.4 feedback, menus and continues')
for i,s in enumerate(['RC Long - concept / direction / game design. Codex/ GPT - development.', 'SFX: freesound.org. Individual authors and licenses: SOUND-CREDITS.txt.', 'Every ending leads automatically to credits.', 'Retry Chapter after Game Over restores the normal full allowance (Agent: 3 solo / 6 co-op).', 'Retry Checkpoint remains 2 solo / 4 co-op. Chapter-menu visits preserve saved credits.', 'Damage and Lost A Credit panels appear on the affected side; centered in solo.', 'Barrels can be shot once to damage nearby enemies; players take no barrel damage.', 'Crates and world badges are 70 percent of their previous size.', 'Stage 2 field supplies are placed before the reserved final boss viewport.', 'Saucer attacks use three staggered shootable rings. Ordinary projectiles are larger.', 'Dark music plays in menus and chapter clears; celebratory music accompanies endings.']):text(s,34,510-i*37,11)
new('v0.4 movement, scenes and boss badges')
for i,s in enumerate(['All chapter story paintings follow the original SNES scene composition and setting.', 'Chapter 6 post-boss conversation shows the crashed UFO beside the hidden entrance.', 'Walking / flight faces actual travel; enemies enter fully from beyond the screen edges.', 'Water emergence completes at source age 60; lunges begin at the actual rendered anchor.', 'Boss target markers are anchored to the current rendered body; stray gold marker removed.', 'Boss projectiles occur more often; UFO / small saucers retain three staggered pale rings.', 'The third badge crate appears at half boss HP; shoot it, then clear three perimeter targets.', 'Chapter 7 places that crate during Vesperoth. Badge and boss target challenges stay separate.', 'Original SNES weapon sounds restored. MG still emits five shots and five sound events.', 'New case names start at a random suggestion; there is no x/50 counter.']):text(s,34,505-i*39,11)
new('v0.4 motion, endurance and readable boss attacks')
for i,s in enumerate(['Enemy 04 walk cells 4-7 are normalized before rendering and alpha-hit calculation.', 'Movement uses a steady time-based cycle, independent of distance; feet retain their baseline.', 'Boss walking advances smoothly; casts, recovery and target challenges remain planted.', 'Recovery uses dedicated poses without two-frame neutral flashes; casts have readable holds.', 'Target breathing subtly deforms the upper torso while feet and aiming geometry stay fixed.', 'The UFO charges its emitter, then sweeps a bright core across the screen. Damage follows', 'the previously rendered beam crossing each player lane. Triple rings remain a distinct attack.', 'Boss Badge 3 stays visible and immediately shootable during boss targets AND sweeps.', 'Boss HP rises by chapter; target-success bonuses use the pre-endurance base HP.', 'Title, core and package share version 0.4. Creator credit: RC Long.']):text(s,34,505-i*39,11)
new('Chapter pressure across Rookie / Agent / Veteran')
for i,s in enumerate(['Chapter 1: easy opening, lighter enemy groups and generous attack spacing.', 'Chapter 2: easy, with a small increase in encounter pressure.', 'Chapter 3: easy, with gradual overlap and readable water entrances.', 'Chapter 4: medium, with three-enemy encounter capacity.', 'Chapter 5: increased quota and attack frequency.', 'Chapter 6: more sustained two-sided flying pressure within the highway actor budget.', 'Chapter 7: highest quota and attack pressure, preserving the original allowed roster.', 'Boss HP relative to v0.2: 135 / 140 / 150 / 165 / 180 / 195 / 210 percent by chapter.', 'These chapter multipliers apply on top of each mode and solo/co-op base values.', 'Weapon allowances, per-hit scoring, shared healing and saved-credit rules are preserved.']):text(s,34,505-i*39,11)
new('Earned drops and stage layout')
for i,s in enumerate(['Weapons now drop from defeated enemies, never ordinary crates.', 'First weapon opportunity: third kill; later opportunities: five kills after the last weapon drop.', 'Chapter allowances, trainer rockets and one pending weapon rule are preserved.', 'Outside trainer, a loaded special weapon prevents a new weapon drop.', 'Healing requires a living agent at or below 35 percent HP, in Chapters 3-7 only.', 'At most two healing drops per stage; ten-second cooldown and only one pending heal.', 'Quarter heals are common; third heals are occasional; rare half heals require critical HP.', 'Each stage has one early score cache, plus six barrels revealed across stage progress.', 'The final field approach stays crate-free. Boss Badge 3 is the sole arena crate.', 'Boss targets and badge targets stay independent; the badge timer runs through sweeps.']):text(s,34,505-i*39,11)
new('Secret entrance - continuous road approach')
for i,t in enumerate([120,240,480]):
 im=Image.open(ROOT/f'qa/run-v04/entrance-{t}.png').convert('RGB');im.thumbnail((1000,563));b=BytesIO();im.save(b,format='JPEG',quality=77);b.seek(0);c.drawImage(ImageReader(b),34+i*267,295,250,141)
 text(f'Approach update {t}',34+i*267,270,11)
text('The roof appears over the road crest; the facade grows continuously with road depth.',34,205,12)
text('At arrival, the facade base matches the road width and stops above the weapon HUD.',34,170,12)
text('Doors slide apart inside the opening. The crashed UFO and smoke remain in the foreground.',34,135,11)
new('Approved controller menus')
for i,(f,caption) in enumerate([('15-main-menu-trigger.png','Main menu: New Case / Load Case / Audio / Leaderboard.'),('17-saved-case-bottom.png','Saved case: full chapter name, Players / Chapters / Delete.')]):
 im=Image.open(ROOT/'qa/approval-v01a'/f).convert('RGB');im.thumbnail((1000,563));b=BytesIO();im.save(b,format='JPEG',quality=76);b.seek(0);c.drawImage(ImageReader(b),34,320-i*240,400,225)
 text(caption,450,410-i*240,10)
 text('D-pad selects. Trigger accepts. Reload goes back.',450,380-i*240,10)
new('Post-boss statistics')
im=Image.open(ROOT/'qa/approval-v01a/23-post-boss-trigger-only.png').convert('RGB');im.thumbnail((1200,675));b=BytesIO();im.save(b,format='JPEG',quality=78);b.seek(0);c.drawImage(ImageReader(b),70,135,700,394)
text('Pull Trigger to Continue: there are no menu buttons on this screen.',34,104,12)
text('Credits used: individual lives spent in this chapter. Continues used: shared Game Over retries.',34,78,11)
text('Totals survive case reloads; historical usage from older builds cannot be reconstructed.',34,52,11)
new('v0.4 damage and credit-loss feedback')
for i,(f,caption) in enumerate([('01-damaged.png','OG-inspired comic impact burst; individual agent side.'),('02-lost-credit.png','One credit notice; no duplicated legacy text.')]):
 im=Image.open(ROOT/'qa/approval-v01b'/f).convert('RGB');im.thumbnail((1000,563));b=BytesIO();im.save(b,format='JPEG',quality=76);b.seek(0);c.drawImage(ImageReader(b),34,320-i*240,400,225)
 text(caption,450,410-i*240,10)
 text('Solo feedback is centered.',450,380-i*240,10)
text('Reload unlocks after one second. Release and press again if it was held early.',34,47,11)
new('Chapter allowances and weapons')
for i,r in enumerate(rosters):
 text(f'Chapter {i+1}: enemy kinds '+', '.join(map(str,r)),34,510-i*50,13)
 text('New weapons: '+('Shotgun, Rockets, Laser' if i==5 else 'Shotgun, MG, Rockets'+(', Laser' if i>=3 else '')),34,491-i*50,11)
text('All HP removed awards 25 points per HP; regular kills retain a 100-point bonus.',34,115)
text('Badge 1: Stage 1. Badge 2: Stage 2. Badge 3: half-HP boss crate, then three targets.',34,88)
text('Enemy-only healing in Chapters 3-7: quarter / third / half HP, shared by living agents.',34,61)
new('Weapon art and combat rules');art('weapons',34,130,420,380)
for i,s in enumerate(['Pistol: reloadable 12-round magazine.','Shotgun: compact buckshot splash.','MG: five individually aimed shots per trigger burst.','Rockets: broad splash damage.','Laser: rapid special weapon.','Weapon rewards are suppressed while a special','weapon is held or another weapon awaits pickup.','Trainer weapon rewards always grant rockets.']):text(s,480,480-i*32,12)
for k in range(18):
 new(f'Enemy kind {k:02d} - base and in-between poses')
 art(f'enemy-{k:02d}',25,120,390,390);art(f'enemy-{k:02d}-extra',430,120,390,390)
 levels=[str(i+1) for i,r in enumerate(rosters) if k in r]
 text('Allowed chapters: '+(', '.join(levels) if levels else 'Not in ordinary chapter roster'),34,85)
 text('Damage score: 25 per HP removed; kill bonus: 100. See runtime HP table in VERIFICATION.md.',34,58,11)
for k,name in enumerate(bosses):
 new(name+' - movement and attack/recoil poses');art(f'boss-{k:02d}-main',25,125,390,390);art(f'boss-{k:02d}-extra',430,125,390,390)
 text('Chapter '+str(min(k+1,7))+'; target tiers scale both successful boss damage and missed-sweep player damage.',34,84,11)
 text('One very short desperation challenge near 20% HP; its sweep takes only one HP per player.',34,58,11)
 new(name+' - sweep and special poses');art(f'boss-{k:02d}-special',25,125,390,390)
 if k!=5:art(f'boss-{k:02d}-sweep',430,125,390,390)
 else:text('UFO beam is rendered natively around the craft.',445,325,12)
 text('24 painted sweep keys. Regular defeat: fixed-width vertical melt with smoke.',34,84,11)
 text('Exceptions: UFO crashes sideways; human Vesper lies down, rises and transforms.',34,58,11)
new('Vesper to Vesperoth - 48 transformation keys')
for i in range(3):art(f'morph-{i:02d}',25+i*272,160,260,330)
text('The defeat trigger and dialogue gates precede the rise/transformation. Vesperoth has a separate checkpoint.',34,90,11)
new('Armed guard slide and water emergence');art('guard-slide',25,120,390,390);art('water',430,120,390,390)
text('Approved feet-first baseball slide: 16 keys / 32 updates. Water reveals fully by update 60.',34,82)
new('Original scene references - chapter conversations')
scene_map=json.loads((ROOT/'docs/SCENE-MAP-v0.2.json').read_text())
for i,scene in enumerate([3,4,5,28,30,32,34]):
 name=f'scene-snes-{scene:02d}';art(name,30+(i%4)*202,305-(i//4)*180,190,107);text(f'Chapter {i+1} - SNES {scene}',30+(i%4)*202,285-(i//4)*180,10)
text('Original scene IDs and source-file hashes: SCENE-MAP-v0.2.json.',34,75,11)
new('Original scene references - post-boss conversations')
for i,scene in enumerate([6,7,8,29,31,33,35]):
 name='ending-03' if scene==35 else f'scene-snes-{scene:02d}';art(name,30+(i%4)*202,305-(i//4)*180,190,107);text(f'Chapter {i+1} - SNES {scene}',30+(i%4)*202,285-(i//4)*180,10)
text('Opening and midway conversations share the same source scene, as in the SNES game.',34,75,11)
new('Five original ending compositions')
for i in range(5):
 art(f'ending-{i:02d}',34+(i%3)*265,305-(i//3)*180,250,141);text(['Trainer','Rookie','Partial badges','Full Agent','Full Veteran'][i],34+(i%3)*265,285-(i//3)*180,11)
c.save();print(out, out.stat().st_size)
