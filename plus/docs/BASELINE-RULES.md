# Plus v0.4 rules (current)

These rules override historical movement, reward and pacing notes below. Enemy and weapon **chapter allowances remain unchanged**; the tables and exact spawn cycles are retained below.

| Chapter | Encounter quota vs base | Spawn/attack wait vs base | Boss HP vs v0.2 |
|---|---:|---:|---:|
| 1 | 90% | 100% | 135% |
| 2 | 100% | 95% | 140% |
| 3 | 110% | 88% | 150% |
| 4 | 125% | 78% | 165% |
| 5 | 150% | 65% | 180% |
| 6 | 170% | 58% | 195% |
| 7 | 185% | 50% | 210% |

Factors apply to all three modes and to solo/co-op, including live P2 joining. Early chapters retain lighter pressure; Chapter 4 is the midpoint; Chapters 5–7 ramp sharply. Ground travel is 35% faster than v0.3. Rendered full-body visibility advances attack timers, replacing the inherited narrow SNES viewport fence. Mode-specific windups and minimum visibility time remain. Small saucers have 2/3/4 HP on Rookie/Agent/Veteran. Boss target-success rewards use pre-endurance HP, so larger HP is not canceled by proportionately larger target damage.

- Walking uses a **time-based 16-key cycle**, independent of distance or depth: 4 updates/key on Agent/Veteran and 5 on Rookie. Flying uses 4 updates/key. Recovery from attacks/hit flashes explicitly returns to that cycle. Enemy 04 facing correction and armed guard baseball slide remain.
- Boss intro dialogue uses a calm 16-key cycle (10 updates/key). Moving combat poses also use time, not pixel deltas. Cast/recovery/target poses remain planted. Target breathing deforms the upper body without moving feet or hit geometry.
- **Weapon drops come from enemy kills, not ordinary crates or boss gifts.** First opportunity: kill 3. Later opportunities: five additional kills after an actual weapon drop. A pending weapon prevents another. Outside trainer, a loaded special also prevents one. Original chapter weapon restrictions and trainer rocket substitution remain.
- **Health comes only from enemy kills when at least one living agent is at or below 35% HP**, Chapters 3–7 only. One pending heal, at most two drops per stage and a 600-update cooldown. Common quarter, occasional third and rare half heals (half requires at most 15% HP); all round up and heal both living, non-retired agents, capped at max HP. They do not revive. No health in Chapters 1–2.
- One ordinary early score cache per stage; six explosive barrels are revealed at staggered stage-progress gates. The score cache naturally leaves before the final field view. The final n-2 viewport has no ordinary crates; the half-HP boss-badge crate is the intentional exception.
- **Boss Badge 3 stays visible, can open, and its three targets can be shot during BOTH boss target challenges AND sweeps.** The countdown begins immediately and remains live; there is no deferred queue. Boss damage/target rules remain independent. Human Vesper reserves Badge 3 for Vesperoth.
- The UFO charged sweep uses five non-overlapping composited bands, avoiding repeated blends of the same pixels. The moving road reuses exact shaded material strips per row; ordinary sprite drawing keeps fixed screen bounds, with a separate path for clipped doors. Damage still follows the previously rendered beam crossing each player lane. Three-ring attacks remain separate, independently shootable and unchanged in appearance.
- The new secret-entrance facade emerges over the road crest, follows actual projected road width and opens its doors while approaching. Its base stops above the weapon HUD. Crash/smoke remain in front. Story scene IDs remain the original SNES references.
- Title, core metadata, marker, guide and package share **v0.4**; creator credit is **RC Long**. Original weapon/player/enemy SFX, credit/continue rules, cases, endings and checkpoints are preserved.

# Plus v0.3 overrides (historical; superseded above)

The chapter roster/weapon table and save-credit rules below are retained. These overrides supersede older movement/pace notes:

| Chapter | Encounter quota vs base | Spawn/attack wait vs base | Boss HP vs v0.2 |
|---|---:|---:|---:|
| 1 | 85% | 120% | 125% |
| 2 | 90% | 112% | 130% |
| 3 | 100% | 105% | 135% |
| 4 | 115% | 95% | 145% |
| 5 | 135% | 82% | 155% |
| 6 | 150% | 72% | 165% |
| 7 | 165% | 62% | 175% |

These factors apply across Rookie, Agent and Veteran. Early fields allow two active enemy slots; later fields allow three; highway keeps two with more sustained waves. Attack overlap ramps by chapter and mode. Player joining applies the same chapter quota factor as starting in co-op. Target rewards use pre-endurance boss HP.

Ground strides follow distance and body scale. Boss casts/recovery/targets stay planted. Wolf 04 cells 4-7 are corrected at runtime before bounds/hit calculation. Boss target breathing keeps feet and aiming geometry fixed. The UFO's visible sweep crossing gates its damage; rings remain distinct. Boss Badge 3 is always visible while offered and can queue its countdown during a boss challenge.

# Plus v0.2 overrides (retained except where superseded above)

These rules supersede the historical SNES notes below; original enemy and weapon allowances remain unchanged.

- Badge 1 stays in Stage 1; Badge 2 stays in Stage 2. Badge 3 moves into the boss fight: a crate appears at half HP, opens into the approved shield and three touching perimeter targets, and the final hit awards it. Chapter 7 uses Vesperoth, never human Vesper. Boss target challenges cannot start during an active badge challenge. A missed badge expires without an award.
- The final field viewport stays crate-free. The deliberate half-HP boss-badge crate is the sole boss-arena crate exception.
- Health pickup variants alternate one-third / one-half of max HP, rounded up, shared by living non-retired agents and capped at max HP. Chapters 1-2 have no health pickups. They do not revive a defeated agent.
- Armed guard ID 08 uses matching human banks and the approved feet-first baseball slide (16 keys over 32 updates). It remains shootable. Movement faces actual travel, including the left-facing werewolf source art and highway return paths.
- Water emergence is restricted to 3-1, completes at source age 60, and cannot attack until clear. Pool placements overlapping supply crates fall back to offscreen entry. Lunges capture the rendered position and move continuously toward the player.
- Boss targets follow the actual rendered body. Boss projectile cadence is higher; the Brute gains its extra cast only below half HP. UFO and small saucers keep three pale cyan/white circular projectiles with a tighter six-update stagger (original SNES delay: 16). The extra semicircle below the emergence puddle is removed.
- Story artwork follows the exact original scene IDs in SCENE-MAP-v0.2.json. Chapter 6 post-boss uses scene 33: crashed UFO and hidden entrance. All five ending compositions are remastered from the original scenes.
- Weapon effects use the preserved OG edits, resampled to 48 kHz stereo. Each MG trigger burst still produces five individual shots and five reports.
- New case suggestions start at a randomized name, avoid immediate repetition, and show no x/50 counter. D-pad browsing and custom typing remain.

# v0.1b hotfix

Damage feedback uses an OG-inspired comic impact burst. Lost-credit notices appear once, with a 60-update (one second at 60 Hz) input delay starting when the credit is lost. A fresh Reload press is required; an early held button cannot auto-revive. Out of Credits / Please Wait remains visible for a retired co-op agent.

# Chapter weapon and enemy rules — Plus v0.1a / SNES v1.0.3

## Plus v0.1a overrides

The chapter roster and weapon table below is retained. Plus presentation/input changes supersede historical SNES UI descriptions later in this document:

- Menus, case names and initials use D-pad selection; Trigger activates, Reload goes back. IR aim selects only gameplay objects.
- Case names use the initials keyboard with CAP and 50 optional suggested names. Saved cases are unlimited.
- No health pickups in Chapters 1-2. No additional weapon spawns while another weapon is waiting on screen. World crates and badges are 70% of the earlier Plus size.
- Field Stage 2 item opportunities occur before the reserved final boss viewport. No crates disappear on arrival at that viewport.
- Retry Chapter after Game Over is a continue and restores the full difficulty/player allowance. Retry Checkpoint gives 2 solo / 4 co-op. Chapter-menu selection and save resumes preserve the exact saved balance, including zero.
- Post-boss results have no buttons: Pull Trigger to Continue advances. Per-agent credits spent and shared Game Over retries accumulate for each chapter and survive named-case reloads. The old Accuracy Since Resume label is hidden; accuracy calculation is retained. Earlier saves start the new usage counters at zero.
- Every game ending automatically leads to credits. Ordinary boss melts remain vertical at fixed width, with additional smoke; UFO crash and Vesper prone/rise exceptions remain.
- Original weighted rosters remain, with paired arrivals from opposite sides in co-op. Saucer enemies and UFO boss fire three staggered rings.

## Preserved campaign rules

New weapon pickups follow these existing chapter rules. Each section starts with pistols; boss checkpoints restore their saved loadout.

| Chapter | New special-weapon pickups | Allowed regular enemy IDs | Boss |
|---|---|---|---|
| 1. BLACKWOOD FOREST | Shotgun, Machine Gun, Rocket Launcher | 0, 3, 4, 5, 6, 7 | THE BLACKWOOD BRUTE |
| 2. MOTHMAN CROSSING | Shotgun, Machine Gun, Rocket Launcher | 1, 3, 4, 5, 6, 7 | MOTHMAN |
| 3. BLACKWATER SWAMP | Shotgun, Machine Gun, Rocket Launcher | 2, 3, 5, 6, 7 | RIVER MONSTER |
| 4. DESERT RESEARCH OUTPOST | Shotgun, Machine Gun, Rocket Launcher, Laser | 5, 7, 10, 12, 14 | THE SANDSTRIDER |
| 5. THE CBI CONSPIRACY | Shotgun, Machine Gun, Rocket Launcher, Laser | 8, 9, 10, 11, 13, 14 | CONTAINMENT WARDEN |
| 6. HIGHWAY TO THE UNKNOWN | Shotgun, Rocket Launcher, Laser | 1, 3, 14, 16 | THE STRANGE SAUCER |
| 7. PROJECT NIGHTFALL | Shotgun, Machine Gun, Rocket Launcher, Laser | 8, 9, 10, 11, 13, 16 | DR VESPER → Vesperoth |

Regular enemies use numeric kind IDs in the source. Match them to the portrait catalog below. Chapter 6 is flying-only: kinds 1, 3, 14 and 16; no walking enemies. Its moth and saucer use the highway-specific art.

The illustrated PLUS-GUIDE.pdf includes the actual HD artwork for every enemy kind and its allowed chapters.

Outside Chapter 6, the first three successful normal weapon pickups are Shotgun → Machine Gun → Rocket Launcher. Subsequent rewards cycle through those three in Chapters 1–3, or those three plus Laser in Chapters 4–7. Chapter 6 replaces MG candidates with alternating Laser/Rocket rewards (first replacement Laser). Other chapter rules and saved progression steps remain unchanged. Old Chapter 6 MG boss checkpoints convert to Laser with proportional remaining ammo (80 MG rounds become40 Laser rounds). Progress is saved across chapters; replay uses its own progression copy.

A normal weapon candidate becomes team health while either living, non-retired agent has a loaded special weapon. Empty specials allow the next reward immediately. Boxes, kill drops and boss supplies use the same rule. There is no four-second cooldown, one-box weapon quota or forced weapon/health alternation.

Trainer exception: every weapon pickup gives the Rocket Launcher and six rockets to each living, non-retired agent, in every chapter. Health pickups remain health. Trainer does not restrict the next rocket reward when a special is loaded. Enemy rosters are unchanged in trainer.

Exact weighted spawn cycles (repeated IDs intentionally retain their frequency):

- Chapter 1: 0, 3, 4, 5, 6, 7
- Chapter 2: 1, 3, 4, 5, 6, 7
- Chapter 3: 2, 3, 5, 6, 7, 2
- Chapter 4: 12, 5, 7, 12, 10, 14
- Chapter 5: 8, 9, 10, 11, 13, 14
- Chapter 6: 1, 3, 14, 16, 1, 14
- Chapter 7: 8, 9, 10, 11, 13, 16

Source of truth: `src/nightfall.c` (`chapterRoster`), `src/v085.inc` (`spawnEnemy`), `src/v098.inc` (`nextWeapon098`) and `src/pickups088.inc` (`supplyChoice088`). `qa/roster087.py` and `qa/pickups088.py` verify these rules.

Water emergence is restricted to Chapter 3 section 1 (3-1), for eligible kinds 2, 5 and 7. Chapter 3 section 2 has no water entrances or emergence pools. Enemy eligibility and weighted cycles above are unchanged.

Playtest balance: campaign HP carries between sections/chapters; checkpoint resumes restore saved HP. Historical SNES health amounts below are superseded by the v0.2 one-third / one-half rule above. Early attack delays and spawn downtime are reduced on Agent/Veteran; on-screen actor caps are unchanged. Armored kinds8,10,13 gain one HP on Agent/Veteran.

Each chapter retains three badges. Badge1 is collected by shooting it directly. Shoot the visible Badge2/3 to begin, then hit its2/3 black/white circular cross targets around the approved full dark shield; the last target automatically awards the badge. There is no extra collection shot. Rookie allows8sec; Agent/Veteran6sec. Active target challenges hold camera travel while enemies remain dangerous. Expiry awards no badge.

No pickup boxes or generic cover-box art may appear in the final n-2 viewport or boss arena. Highway item drawing and aiming use the same clamped projection so complete item graphics remain above the bottom HUD. Chapter-select endings use actual persistent badge totals; all21 are required for the complete ending.

Damage awards25 points per actual HP removed to the player causing it, including nonlethal hits, splash and successful boss-target recoil. Overkill is clamped. Ordinary kills retain100 bonus points. Floating numbers coalesce per player in two bounded native OBJ slots; they never edit background text cells.

Explicitly starting/restarting a chapter grants full normal credits (Rookie5, Agent3, Veteran3 per player). Leaving and resuming the same attempt preserves the exact saved remaining credits, including zero. Only selecting Retry Checkpoint after Game Over grants2 solo /4 co-op. Ordinary revives spend the existing credit balance. A persistent checkpoint after human Vesper defeat starts the Vesperoth fight directly on retry.

Battery-save format10 migrates version9 without discarding badges, scores, progression or saved zero credits. Back up the old .srm first. Older ROM versions cannot read the converted format10 save; keep separate copies. Earlier-ROM emulator savestates remain incompatible.

Boss target tiers are weighted pseudo-randomly at every boss. Light/Standard/Heavy have base windows3/4.5/6sec, targetHP2/4/5, missed-sweep damage10/20/30% of maximum player HP, and success rewardceil(maximum bossHP x1/16,2/16,3/16). Stage/difficulty adjust time. Light weights fall75%->10% from Brute->Vesperoth; Heavy rises5%->60%. Vesper has3 targets; Vesperoth has4.


v1.0.3 presentation: the central badge remains visible during its challenge. Compact sprite targets show the boss-style countdown and one-hit HP arcs. The historical third-badge field placement is superseded by the v0.2 boss-crate rule above. All three highway badges use sprite memory without editing the Mode7 sky map.

Completion cards show the chapter name, Stage1/Stage2/boss name, then Complete. A fresh trigger advances. Highway completion uses a static closing road view. The advance prompt occupies the bottom HUD center. Lost A Credit accepts both players' direct reload shortcuts after12 display refreshes.

Vesperoth keeps his previous HP and player-damage rules. His native poses are larger and transparent, with matching transform/recoil/sweep handoffs. Only his ordinary attack cadence changes: shorter idle/recovery, two projectiles per cast at full HP, three below half HP. Regular enemies and other bosses keep their existing difficulty rules.

Floating points are small native sprite graphics, one coalesced popup per player,45 display refreshes. They never write into background text or restore stale HP-bar tiles. Boss fireballs use four frontal red/orange/yellow cels; regular enemy blue fireballs are unchanged.

Battery-save format10 remains compatible with v1.0.1b. Back up and copy/rename the .srm for the new ROM basename. Keep separate ROM/save copies. Emulator savestates from earlier ROM versions remain incompatible.


v1.0.3 pacing: Chapter1/2 ordinary stage waits remain unchanged from v1.0.2. Chapter3/4/5/6/7 attack/recovery and inter-spawn waits are95/92/90/88/85 percent of their previous chapter-specific values (rounded up). Entrance/windup visibility guards, weighted enemy kinds and simultaneous actor caps remain unchanged. New windups stagger by12/10/8 refreshes as chapters progress. Armed guards in Chapters5/7 make a brief sliding sidestep while walking; no invulnerability is added.

Boss maximum HP rises5 percent for the Brute,10 percent in Chapters2-5, and15 percent for UFO/Vesper/Vesperoth, rounded up after the established co-op multiplier. Ordinary idle/recovery gaps after Chapter1 shorten about5 percent (Chapters2-5) or8 percent (Chapters6-7). Existing target HP, deadlines, target-tier weights, sweep damage, health rewards and player damage remain unchanged. Vesperoth retains its two-projectile casts and third projectile below half HP.

Badge announcements are removed, while persistent HUD badge slots remain. Badge1 has no targets; Badge2/3 retain two/three circular cross markers and the full central badge. The final marker collects automatically. These badge markers are distinct from the bosses' existing two-semicircle timer/HP targets.

Scorecards show separate player initials and chapter accuracy. One actually emitted bullet is one attempt, including all five MG bullets. A successful shot contributes at most one hit despite multiple splash victims. Enemy bodies, destructible projectiles, badge targets and valid gameplay pickups count; menus, empty clicks and reloads do not. A legacy checkpoint without earlier shot data is labelled ACCURACY SINCE RESUME.

Each agent enters three initials using the6-column by5-row lightgun grid: A-Z, BKSP, SPC, END and one unused cell. Fresh trigger edges prevent held-trigger repetition. Names are requested on the first start, again on an explicit fresh Chapter1 run, and for a newly joined agent before their first scorecard. Saved resumes and post-loss checkpoint retries retain names. P1 and P2 enter on separate turns. Offscreen reload acts as Backspace on this screen.

The original format10 save prefix and its migration remain unchanged. A separately checksummed100-byte extension at SRAM byte512 stores initials and per-chapter accuracy. Missing/corrupt extension data resets only these new fields. It never awards badges or refills credits. Keep per-version .srm backups when moving between ROM versions.

Completion cards show Level Name / Stage1 or Stage2 / Complete. Boss cards show Level Name / Boss Name / Defeated. The UFO card holds the grounded wreck and open secret entrance with text above them, road motion stopped and Pull Trigger in the bottom HUD. Two rural center lines cycle solid-left/broken-right, double-solid, broken-left/solid-right in native Mode7 texture space; no extra road actors are used.

Sprite safety: boss cast-charge cells share the normal per-scanline admission budget. Composite body cells encoded at X=256 (the SNES -256 special case) are hidden before budgeting so offscreen columns cannot wrap onto the left edge. This changes neither actor caps nor collision/attack rules.
