"""Build a compact illustrated roster/animation guide from shipped art."""
from pathlib import Path
from io import BytesIO
import re,json
from PIL import Image
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import ImageReader
ROOT=Path(__file__).resolve().parents[1]
rosters=[[0,3,4,5,6,7],[1,3,4,5,6,7],[2,3,5,6,7],[5,7,10,12,14],[8,9,10,11,13,14],[1,3,14,16],[8,9,10,11,13,16]]
bosses=['Blackwood Brute','Mothman','River Monster','Sandstrider','Containment Warden','Strange Saucer','Dr Vesper','Vesperoth']
out=ROOT/'docs/PLUS-GUIDE.pdf';c=Canvas(str(out),pagesize=(842,595));page=0

def text(s,x,y,size=12):
 c.setFillColorRGB(.88,.91,.90);c.setFont('Helvetica',size);c.drawString(x,y,s)
def new(title):
 global page
 if page:c.showPage()
 page+=1;c.setFillColorRGB(.025,.045,.065);c.rect(0,0,842,595,fill=1,stroke=0);text(title,34,555,22);text('Cryptid Nightfall Plus v0.1b  |  '+str(page),34,20,9)
def art(name,x,y,w,h):
 p=ROOT/'assets/art'/(name+'.jpg');im=Image.open(p).convert('RGBA');alpha=p.with_name(name+'.alpha.png')
 if alpha.exists():im.putalpha(Image.open(alpha).convert('L'))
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
new('v0.1b feedback, menus and continues')
for i,s in enumerate(['RC Long - concept / direction / game design. Codex/ GPT - development.', 'SFX: freesound.org. Individual authors and licenses: SOUND-CREDITS.txt.', 'Every ending leads automatically to credits.', 'Retry Chapter after Game Over restores the normal full allowance (Agent: 3 solo / 6 co-op).', 'Retry Checkpoint remains 2 solo / 4 co-op. Chapter-menu visits preserve saved credits.', 'Damage and Lost A Credit panels appear on the affected side; centered in solo.', 'Barrels can be shot once to damage nearby enemies; players take no barrel damage.', 'Crates and world badges are 70 percent of their previous size.', 'Stage 2 field supplies are placed before the reserved final boss viewport.', 'Saucer attacks use three staggered shootable rings. Ordinary projectiles are larger.', 'Dark music plays in menus and chapter clears; celebratory music accompanies endings.']):text(s,34,510-i*37,11)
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
new('v0.1b damage and credit-loss feedback')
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
text('Badge 1: direct collection. Badge 2/3: clear the 2/3 touching perimeter targets.',34,88)
text('No health pickups in Chapters 1-2. Health pickups heal both living agents.',34,61)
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
text('Guard sidestep is retained. Water emergence follows chapter/section rules.',34,82)
c.save();print(out, out.stat().st_size)
