# Chapter weapon and enemy rules — v1.0.1a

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

![Regular enemy kind portraits](../../media/v1.0.1a/enemy-roster-v1.0.1a.png)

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

Playtest balance: campaign HP carries between sections/chapters; checkpoint resumes restore saved HP. Health pickups heal both living agents (+6 Rookie,+2 Agent,+2 Veteran). Early attack delays and spawn downtime are reduced on Agent/Veteran; on-screen actor caps are unchanged. Armored kinds8,10,13 gain one HP on Agent/Veteran.

Each chapter retains three badges: guarded cache, timed shutter, and three precision seals. Activate the cache, solve the indicated challenge, then shoot the exposed badge. Pickup/badge boxes are placed before the final n-2 viewport and do not carry into boss arenas. Chapter-select endings use the actual persistent badge total; all21 are required for the complete ending.

Boss target tiers are weighted pseudo-randomly at every boss. Light/Standard/Heavy have base windows3/4.5/6sec, targetHP2/4/5, missed-sweep damage10/20/30% of maximum player HP, and success rewardceil(maximum bossHP x1/16,2/16,3/16). Stage/difficulty adjust time. Light weights fall75%->10% from Brute->Vesperoth; Heavy rises5%->60%. Vesper has3 targets; Vesperoth has4.
