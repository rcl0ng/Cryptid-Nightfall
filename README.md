# Cryptid: Nightfall

**Latest Plus build: v0.3 — smoother movement, clearer UFO attacks, longer boss fights and chapter difficulty progression.**

[Download Plus v0.3 for RetroBat / Windows x64](https://github.com/rcl0ng/Cryptid-Nightfall/blob/plus/Cryptid_Nightfall_Plus_v0.3_RetroBat_Windows_x64.zip) ·
[SHA256 checksum](https://github.com/rcl0ng/Cryptid-Nightfall/blob/plus/Cryptid_Nightfall_Plus_v0.3_RetroBat_Windows_x64.zip.sha256) ·
[Plus source and build notes](https://github.com/rcl0ng/Cryptid-Nightfall/tree/plus)

Cryptid Nightfall Plus is the native 1920×1080 PC/libretro remake, with painted horror artwork, richer stereo music and independent hybrid aiming for two players. Plus development and downloads are on the **`plus` branch**; the original SNES edition is on **`main`**. Their version numbers are separate.

Plus v0.3 passed **900 gameplay/UI checks and 64 package checks** on the Linux test host. The Windows x64 DLL is cross-built; Windows/RetroBat, physical Wiimotes and a human campaign playthrough still need creator testing.

[Plus illustrated guide](https://github.com/rcl0ng/Cryptid-Nightfall/blob/plus/plus/docs/PLUS-GUIDE.pdf) ·
[Plus changes](https://github.com/rcl0ng/Cryptid-Nightfall/blob/plus/plus/docs/CHANGELOG-v0.3.md) ·
[Verification and timings](https://github.com/rcl0ng/Cryptid-Nightfall/blob/plus/plus/docs/VERIFICATION.md)

## Original SNES edition

**Latest SNES build: v1.0.3 — approved dark badges, lightgun initials, shot accuracy and modest difficulty progression.**

[Download ROM](Cryptid_Nightfall_v1.0.3.sfc?raw=true) ·
[Download complete source/assets ZIP](Cryptid_Nightfall_v1.0.3.zip?raw=true) ·
[Previous v1.0.2 ROM](Cryptid_Nightfall_v1.0.2.sfc?raw=true)

- The approved **dark CBI shield with a white glow** is fully visible. Badge 1 is direct; Badge 2/3 have close **two/three black-and-white circular cross targets**. The final target collects automatically. Badge announcements are removed; collected HUD badges use the same artwork.
- **P1 and P2 enter three initials** on a 6×5 lightgun grid with A–Z, Backspace, Space and End. Separate turns and fresh trigger edges prevent repeat entries. Saved/checkpoint resumes retain names; a fresh Chapter 1 run asks again.
- Scorecards show **separate chapter accuracy** for each agent. Every emitted bullet counts once, including all five MG bullets. Splash earns at most one accuracy hit per shot. Menus, reloads and empty clicks are excluded. New statistics use a separately checksummed SRAM extension.
- Stage cards retain **Complete**; boss cards end with **Defeated**. The UFO card retains the **grounded wreck and open secret entrance**, stops the road and keeps the trigger prompt in the bottom HUD.
- Two rural center lines cycle **solid left/broken right → double solid yellow → broken left/solid right**, using native Mode 7 paint and no added road actors.
- Chapter 3–7 waits are **5/8/10/12/15% shorter**, with staggered windups and varied entry positions. Guard sidesteps remain vulnerable. Exact enemy/weapon rosters and actor caps stay fixed.
- Boss HP rises **5% for the Brute, 10% in Chapters 2–5 and 15% for UFO/Vesper/Vesperoth**, rounded up. Later boss recovery gaps are modestly shorter. Ordinary enemy HP, player damage, healing, credits, checkpoints and target deadlines retain v1.0.2 rules.
- Boss charge effects now share the scanline budget. Composite sprite cells at the SNES X=256 special case are hidden so offscreen columns cannot wrap onto the left edge.

Five-shot MG/exhaustion/reload fixes, graphical score cleanup, shared health/HP
carryover, depth ordering, final-viewport box removal, water only on 3-1,
24-position sweeps/recoil, Vesper transformation/checkpoint and actual-badge
endings remain covered. The ROM is **6 MiB**.

Completed gameplay updates/sec on the supplied core:

| Scenario | v1.0.2 Normal | v1.0.3 Normal | v1.0.3 Max |
|---|---:|---:|---:|
| Chapter 1 field | 24.34 | 24.24 | 53.29 |
| Chapter 7 field | 26.94 | 26.04 | 50.88 |
| Boss, no firing | 39.87 | 38.46 | 57.09 |
| Field, co-op MG | 24.39 | 24.44 | 53.74 |
| Human Vesper, co-op MG | 28.20 | 28.10 | 57.14 |
| Chapter 6 control, co-op Laser | 21.34 | 21.39 | 47.58 |

These are bounded scenario averages with different encounter traces, including
more active later stages. They are not guaranteed minimums or identical replays.
Normal timing does **not** reach steady 30 or 60 gameplay updates/sec. Display
refresh remains 60.0988 Hz; Max increases the emulated CPU budget and is reported
separately. The historical final MG scenario is human Vesper; actual Vesperoth
full/low-HP pressure is measured separately.

[Previous/current comparison PDF](PERFORMANCE-COMPARISON-v1.0.3.pdf) ·
[Comparison table](PERFORMANCE-COMPARISON-v1.0.3.md) ·
[Full v0.9.8–current history/chart PDF](PERFORMANCE-TABLES-v1.0.3.pdf) ·
[Normal/Light/Compatible/Max PDF](OVERCLOCK-BENCHMARKS-v1.0.3.pdf) ·
[Benchmark CSV](overclock-benchmarks-v1.0.3.csv)

**162 current-ROM report groups pass.** Coverage includes all eight
boss forms, all 24 sweep positions, all three target tiers at Normal/Max, all 21
badges, exact shield/ring pixels, lunge-safe graphics, initials and real-reset
accuracy persistence, isolated statistics corruption, native screen-edge cases,
both-player reload/revive/targeting and the existing closed-issue regressions.
All **44 benchmark cases** have zero late DMA, PPU overflow or late road commits.

The independent clean rebuild is byte-identical; **1,739 build
inputs** match the verified source ZIP. CRC and every extracted byte pass. Tests
use the supplied core's P1 **Wiimote IR Justifier + Gamepad** and P2 **Wiimote IR
Justifier (Player 2)** callback pair. Physical Wiimotes/vJoy/VirtualHere/RetroBat
networking and complete manual campaigns were unavailable.

[Changes](CHANGES-v1.0.3.txt) · [QA scope](QA-v1.0.3.txt) ·
[111-page native sprites/animations/weapons/HP/points guide](SPRITE-AND-LEVEL-GUIDE-v1.0.3.pdf) ·
[Weapon/enemy chapter rules](CHAPTER-RULES-v1.0.3.md)

![Native approved badge variants](badge-native-v1.0.3.png)

**Back up your `.srm`**, then copy/rename it to `Cryptid_Nightfall_v1.0.3.srm`.
The original format 10 campaign prefix remains compatible with v1.0.2. Initials
and accuracy use an independent extension at SRAM byte 512. Keep separate
per-version battery saves. Earlier-ROM savestates are incompatible; use battery
saves and checkpoints between versions.

Files in the repository root:

```text
Cryptid_Nightfall_v1.0.3.sfc
Cryptid_Nightfall_v1.0.3.zip
CHANGES-v1.0.3.txt
QA-v1.0.3.txt, QA-v1.0.3.json
CHAPTER-RULES-v1.0.3.md
SPRITE-AND-LEVEL-GUIDE-v1.0.3.pdf
PERFORMANCE-COMPARISON-v1.0.3.pdf, .md
PERFORMANCE-TABLES-v1.0.3.pdf, PERFORMANCE-HISTORY-v1.0.3.md
OVERCLOCK-BENCHMARKS-v1.0.3.pdf, .md
REBUILD-v1.0.3.json, PACKAGE-v1.0.3.json
...benchmark CSVs, charts and actual-core screenshots
```

The complete source ZIP preserves the project tree:

```text
Cryptid_Nightfall_v1.0.3/
  Cryptid_Nightfall_v1.0.3.sfc, Cryptid_Nightfall_v1.0.3.sym
  Makefile, hdr.asm, README.txt, QA.txt, SHA256SUMS.txt
  src/                  Gameplay, renderer/depth/HUD, native kernels and audio
  assets/approved100/   Canonical enemy/boss poses
  assets/approved102/   Huge 24-position sweeps and provenance
  assets/approved103/   Recoil and boss target semicircles
  assets/approved104/   Guard/collapse repairs and provenance
  assets/approved107/   Vesperoth transparency/size provenance
  assets/approved108/   Exact badge source/conversion and rural road provenance
  assets/               Linked native graphics, masks, palettes and soundbank
  tools/                Conversion, documentation, clean rebuild and packaging
  qa/                   Tests, runners, matching reports/logs/screenshots
    baseline108/        Immutable v1.0.2 benchmark/pressure evidence
    disabled108/        Current Normal timing and native checks
    light108/, compatible108/, max108/
  ...                   Current PDFs, rules, credits and measured history
```

Build with the [official PVSnesLib 4.6.0 Linux binaries](https://github.com/alekmaul/pvsneslib/releases/download/4.6.0/pvsneslib_460_64b_linux_release.zip).
[Checksums](SHA256SUMS.txt) · [Package verification](PACKAGE-v1.0.3.json) ·
[Clean rebuild input manifest](REBUILD-v1.0.3.json)

<details>
<summary>Previous builds and archived release notes</summary>


**Latest playable build: v1.0.2 — clean score graphics, visible badge targets and a stronger Vesperoth.**

[Download ROM](Cryptid_Nightfall_v1.0.2.sfc?raw=true) ·
[Download complete source/assets ZIP](Cryptid_Nightfall_v1.0.2.zip?raw=true) ·
[Previous v1.0.1b ROM](Cryptid_Nightfall_v1.0.1b.sfc?raw=true)

- Tiny outlined **graphical score numbers** rise and expire without editing the background text map. Enemy HP bars clear when enemies leave, including while both players await revival.
- Badge 2/3 remain visible centrally with **two/three boss-style perimeter targets**. Shoot the badge to begin; the final target collects immediately. The third badge appears later in Stage 2. All three highway badges use sprite memory without overwriting the sky map.
- Every section ends with **Level Name / Stage 1, Stage 2 or Boss Name / Complete**, then waits for a fresh trigger. Highway completion uses a static closing road view. **Pull / Trigger** sits between the weapon HUD blocks whenever it advances a HUD page.
- Both agents can answer **Lost A Credit** with the responsive direct reload shortcut. Fresh-edge and once-only credit handling remain.
- **Vesperoth's opaque rectangle is removed.** His native idle height is 93 pixels versus Vesper's 82, with transparent margins and matching morph, recoil and sweep handoffs. Shorter gaps and extra projectiles increase ordinary attack pressure; HP and player damage are unchanged.
- Boss fireballs have four frontal red/orange/yellow/white flame cels. Regular enemy blue fireballs and UFO rings retain their artwork.

Five-shot MG bursts, reloads, shared health pickups and HP carryover, enemy/weapon
chapter rules, trainer rockets, final-viewport box removal, weighted boss targets,
24-position sweeps, painful recoil and actual-badge endings carry forward.
Between-form checkpoint and exact saved-credit rules are unchanged. The ROM is **6 MiB**.

Completed gameplay updates/sec on the supplied core:

| Scenario | v1.0.1b Normal | v1.0.2 Normal | v1.0.2 Max |
|---|---:|---:|---:|
| Chapter 1 field | 23.04 | 24.34 | 53.69 |
| Chapter 7 field | 26.14 | 26.94 | 55.79 |
| Boss, no firing | 42.07 | 39.87 | 57.09 |
| Field, co-op MG | 24.84 | 24.39 | 54.54 |
| Human Vesper, co-op MG | 28.55 | 28.20 | 57.04 |
| Chapter 6 control, co-op Laser | 19.78 | 21.34 | 53.79 |

Bounded scenario averages, with different encounter traces rather than identical
replays or guaranteed minimums. Some cases are slower and remain in the tables.
Normal timing does **not** reach steady 30 or 60 gameplay updates/sec. Display
refresh remains 60.0988 Hz. Max increases the emulated CPU budget and is separate.
The historical final-boss MG scenario is **human Vesper**; the guide and comparison
include separate actual Vesperoth full/low-HP attack counts and throughput.

[Direct B/current comparison (PDF)](PERFORMANCE-COMPARISON-v1.0.2.pdf) ·
[Comparison table](PERFORMANCE-COMPARISON-v1.0.2.md) ·
[Full v0.9.8–current history/chart PDF](PERFORMANCE-TABLES-v1.0.2.pdf) ·
[Normal/Light/Compatible/Max PDF](OVERCLOCK-BENCHMARKS-v1.0.2.pdf) ·
[Benchmark CSV](overclock-benchmarks-v1.0.2.csv)

**149 current-ROM report groups pass.** All eight boss forms, all 24 sweep
positions and three target tiers pass at Normal/Max. New checks cover all 21 badges,
actual compact badge/arc pixels, graphical score cleanup, field/highway completion,
both direct revives, Vesperoth pressure including Veteran low HP, and all four
frontal flame cels. Closed MG/reload, depth, rosters, shared health, save/credits,
UFO sound/wreck, guard/collapse/morph and chapter-select ending checks remain.
All 44 benchmark cases have zero late DMA, PPU overflow or late road commits.

The independent clean rebuild is byte-identical; **1,715 build inputs** match
the source ZIP, which passes CRC and every extracted-byte comparison. Tests use
the supplied core's **Wiimote IR Justifier + Gamepad** / **Wiimote IR Justifier
(Player 2)** callback pair. Physical Wiimotes/vJoy/VirtualHere/RetroBat networking
and complete manual campaigns were unavailable.

[Changes](CHANGES-v1.0.2.txt) · [QA scope](QA-v1.0.2.txt) ·
[107-page native sprite/animation/weapon/HP/points guide](SPRITE-AND-LEVEL-GUIDE-v1.0.2.pdf) ·
[Weapon/enemy chapter rules](CHAPTER-RULES-v1.0.2.md)

**Back up your `.srm`**, then copy/rename it to `Cryptid_Nightfall_v1.0.2.srm`.
Battery-save format 10 remains compatible with v1.0.1b; format 9 migration remains.
Keep separate old saves for older ROMs. Earlier-ROM savestates are incompatible;
use battery saves/checkpoints. Keep B and v1.0.2 as separate ROMs for comparison.

Files in the repository root:

```text
Cryptid_Nightfall_v1.0.2.sfc
Cryptid_Nightfall_v1.0.2.zip
CHANGES-v1.0.2.txt
QA-v1.0.2.txt, QA-v1.0.2.json
CHAPTER-RULES-v1.0.2.md
SPRITE-AND-LEVEL-GUIDE-v1.0.2.pdf
PERFORMANCE-COMPARISON-v1.0.2.pdf
PERFORMANCE-TABLES-v1.0.2.pdf
OVERCLOCK-BENCHMARKS-v1.0.2.pdf
```

The complete source ZIP preserves the project tree:

```text
Cryptid_Nightfall_v1.0.2/
  Cryptid_Nightfall_v1.0.2.sfc, Cryptid_Nightfall_v1.0.2.sym
  Makefile, hdr.asm, README.txt, QA.txt, SHA256SUMS.txt
  src/                  Gameplay, renderer/depth/HUD, native kernels and audio
  assets/approved100/   Canonical enemy/boss poses
  assets/approved102/   Huge 24-position sweeps and packing provenance
  assets/approved103/   Recoil and boss target semicircles
  assets/approved104/   Guard/collapse repairs and provenance
  assets/approved107/   Vesperoth transparency/size conversion provenance
  assets/               Linked native graphics, masks, palettes and soundbank
  tools/                Conversion, documentation, clean rebuild and packaging
  qa/                   Tests, runners, matching reports/logs/screenshots
    baseline107/        Previous B benchmark/pressure evidence
    disabled107/        Normal timing, native and new-feature checks
    light107/, compatible107/, max107/
  ...                   Current PDFs, chapter rules, credits and history
```

Build with the [official PVSnesLib 4.6.0 Linux binaries](https://github.com/alekmaul/pvsneslib/releases/download/4.6.0/pvsneslib_460_64b_linux_release.zip).
[Checksums](SHA256SUMS.txt) · [Package verification](PACKAGE-v1.0.2.json) ·
[Clean rebuild input manifest](REBUILD-v1.0.2.json)

<details>
<summary>Previous builds and archived release notes</summary>

**Latest playable build: v1.0.1b — badge targets, damage points and Vesperoth checkpoint.**

[Download ROM](Cryptid_Nightfall_v1.0.1b.sfc?raw=true) ·
[Download complete source/assets ZIP](Cryptid_Nightfall_v1.0.1b.zip?raw=true) ·
[Previous v1.0.1a ROM](Cryptid_Nightfall_v1.0.1a.sfc?raw=true)

- Badge 1: shoot the badge. Open Badge 2/3 caches and clear their two/three boss-style targets. **The last target collects the badge immediately**; no extra collection shot.
- Earn **25 points per actual HP removed**, including nonlethal hits, splash and successful boss-target recoil. Ordinary kills retain the 100-point bonus. Small floating numbers coalesce per player.
- See **`<Level Name> Complete` / `Pull Trigger`** before outgoing cutscenes. Boss intro dialogue also waits for a fresh trigger.
- Resume from a **persistent checkpoint between Vesper and Vesperoth**, with the correct Vesperoth body and saved HP/loadout.
- Fresh chapter starts/restarts grant full normal credits. Leaving/resuming the same attempt preserves the exact saved balance. **Only Retry Checkpoint after Game Over grants 2 credits solo / 4 co-op.**
- Advancing lunges use their feet for depth. Foreground effects/drops and boss UI retain actual rendered-pixel checks. Final n-2/boss viewports remove pickup boxes and generic cover-box art. Highway items stay wholly above the bottom HUD.
- UFO boss hits use the same actual sound sample as the small saucer; captured PCM matches.

Enemy/weapon chapter rules, trainer rockets, shared health pickups, HP carryover,
five-shot MG bursts, responsive reload paths, 24-position sweeps, recoil and
actual-badge ending requirements carry forward. The ROM remains **6 MiB**.

Completed gameplay updates/sec on the supplied core:

| Scenario | A Normal | B Normal | B Max overclock |
|---|---:|---:|---:|
| Chapter 1 field | 25.64 | 23.04 | 53.19 |
| Chapter 7 field | 27.45 | 26.14 | 55.09 |
| Boss, no firing | 39.57 | 42.07 | 57.09 |
| Field, co-op MG | 24.99 | 24.84 | 54.64 |
| Final boss, co-op MG | 28.55 | 28.55 | 57.09 |
| Chapter 6 control, co-op Laser | 22.24 | 19.78 | 52.34 |

The new score feedback adds work. Cached popup drawing and native score formatting
keep sustained MG close to A; some field/highway cases are slower. These are
bounded scenario averages with different encounter traces, not identical replays
or guaranteed minimums. Normal timing does **not** reach steady 30 or 60 gameplay
updates/sec. Display refresh remains 60.0988 Hz. Max increases the emulated CPU
budget and is reported separately from normal SNES timing.

[Direct A/B comparison (PDF)](PERFORMANCE-COMPARISON-v1.0.1b.pdf) ·
[Comparison table](PERFORMANCE-COMPARISON-v1.0.1b.md) ·
[Full v0.9.8–current history/chart PDF](PERFORMANCE-TABLES-v1.0.1b.pdf) ·
[Normal/Light/Compatible/Max PDF](OVERCLOCK-BENCHMARKS-v1.0.1b.pdf) ·
[Benchmark CSV](overclock-benchmarks-v1.0.1b.csv)

**142 current-ROM report groups pass.** These cover all eight boss forms,
24 sweep positions and three target tiers at Normal/Max; revised badge input and
rendered rings; proportional points and numeric formatting; credits/save
migration; real reset/menu resume into Vesperoth; 14,135 highway item projections;
final boxes, foreground effects and boss text; and the closed MG/reload/water,
UFO wreck, guard/collapse/morph and chapter-select ending regressions. All 44
benchmark cases have zero late DMA, PPU overflow or late highway commits.
The independent clean rebuild is byte-identical; 1,698 source/asset
inputs match the ZIP, which passes CRC and every extracted-byte comparison.
Tests include the supplied core's **Wiimote IR Justifier + Gamepad** / **Wiimote
IR Justifier (Player 2)** callback pair. Physical Wiimotes/vJoy/VirtualHere/RetroBat
networking and full manual campaigns were not available to rerun.

[Changes](CHANGES-v1.0.1b.txt) · [QA scope](QA-v1.0.1b.txt) ·
[103-page native sprite/animation/weapon/HP/points guide](SPRITE-AND-LEVEL-GUIDE-v1.0.1b.pdf) ·
[Weapon/enemy chapter rules](CHAPTER-RULES-v1.0.1b.md)

**Back up your `.srm` first**, then copy/rename it to the B ROM's basename.
Battery-save format 10 migrates format 9 without discarding its saved data.
Keep a separate A save: older ROMs cannot read the converted format 10 save.
Earlier-ROM savestates are incompatible; use battery saves/checkpoints.
Keep A and B as separate ROM files for back-to-back testing.

Files in the repository root:

```text
Cryptid_Nightfall_v1.0.1b.sfc
Cryptid_Nightfall_v1.0.1b.zip
CHANGES-v1.0.1b.txt
QA-v1.0.1b.txt, QA-v1.0.1b.json
CHAPTER-RULES-v1.0.1b.md
SPRITE-AND-LEVEL-GUIDE-v1.0.1b.pdf
PERFORMANCE-COMPARISON-v1.0.1b.pdf
PERFORMANCE-TABLES-v1.0.1b.pdf
OVERCLOCK-BENCHMARKS-v1.0.1b.pdf
```

The complete project ZIP contains:

```text
Cryptid_Nightfall_v1.0.1b/
  Cryptid_Nightfall_v1.0.1b.sfc, Cryptid_Nightfall_v1.0.1b.sym
  Makefile, hdr.asm, README.txt, QA.txt, SHA256SUMS.txt
  src/                  Game, renderer/depth/HUD, cache and SPC/audio
  assets/approved100/   Canonical enemy/boss poses
  assets/approved102/   Huge sweeps and packing provenance
  assets/approved103/   Recoil and boss target semicircles
  assets/approved104/   Guard/collapse repairs and provenance
  assets/               Linked native art, masks, maps, palettes and soundbank
  tools/                Conversion, documentation, rebuild and packaging
  qa/                   Tests, portable runners, current reports/logs/screenshots
    baseline106/        Archived A benchmark evidence
    disabled106/        Normal timing, native and new-feature checks
    light106/, compatible106/, max106/
  ...                   Current PDFs, chapter rules, credits and history
```

[Checksums](SHA256SUMS.txt) · [Package verification](PACKAGE-v1.0.1b.json) ·
[Rebuild input manifest](REBUILD-v1.0.1b.json)

<details>
<summary>Previous builds and archived release notes</summary>

**Latest playable build: v1.0.1a — performance work with v1.0.0e gameplay.**

[Download ROM](Cryptid_Nightfall_v1.0.1a.sfc?raw=true) ·
[Download complete source/assets ZIP](Cryptid_Nightfall_v1.0.1a.zip?raw=true) ·
[Previous v1.0.0e ROM](Cryptid_Nightfall_v1.0.0e.sfc?raw=true)

Four changes reduce repeated CPU work:

1. Cache depth and occlusion while actor position, projected floor and cover geometry remain unchanged.
2. Build a priority-ordered active sprite list before expensive scanline-budget checks.
3. Cache unchanged HUD output and eight ordinary boss poses per arena/form.
4. Use native scalar, cover-pixel, HP-bar removal and paired RLE loops.

Difficulty, enemy/weapon allowances, attack/spawn timing, guard defense, shared
health pickups, all three badge challenges, weighted boss target tiers, MG,
24-position sweeps, recoil and chapter-select ending rules carry forward from E.
All 1,446 checked native graphics/palette/mask/map files are byte-identical to E.
The boss cache uses 49,152 bytes of existing WRAM and warms once per arena/form.
Visible graphics retain bounded, atomic DMA; the ROM remains **6 MiB**.

Completed gameplay updates/sec on the supplied core:

| Scenario | E normal | A normal | A Max overclock |
|---|---:|---:|---:|
| Chapter 1 field | 21.94 | 25.64 | 53.39 |
| Chapter 7 field | 20.83 | 27.45 | 56.89 |
| Boss, no firing | 27.14 | 39.57 | 57.09 |
| Field, co-op MG | 22.84 | 24.99 | 54.49 |
| Final boss, co-op MG | 26.79 | 28.55 | 57.09 |
| Chapter 6 control, co-op Laser | 20.03 | 22.24 | 55.04 |

The E normal baseline was rerun with the same core and reproduced all eleven
archived cases exactly. Current gains vary by loadout: Chapter 7 field improves
31.8%, idle boss 45.8%, and the controlled highway mixed loadout 1.7%.
These are bounded scenario averages with changing encounter traces, not identical
replays or guaranteed minimums. This build does **not** reach steady 30 or 60
gameplay updates/sec. Display refresh remains 60.0988 Hz. Max increases the
emulated CPU budget and is reported separately from normal SNES timing.

[Direct E/A comparison and matched-state kernel costs (PDF)](PERFORMANCE-COMPARISON-v1.0.1a.pdf) ·
[Comparison table](PERFORMANCE-COMPARISON-v1.0.1a.md) ·
[Full v0.9.8–current history/chart PDF](PERFORMANCE-TABLES-v1.0.1a.pdf) ·
[Normal/Light/Compatible/Max PDF](OVERCLOCK-BENCHMARKS-v1.0.1a.pdf) ·
[Benchmark CSV](overclock-benchmarks-v1.0.1a.csv)

**122 current-ROM report groups pass.** They include 2,996 native/reference kernel
cases, 260 cache/HUD cases, all eight boss forms and three target tiers at
Normal/Max, all 192 sweep packets, real-input badge challenges, highway entry HP,
cutscene publication, chapter-select endings, health carryover and the closed
MG/reload/layering regressions. All 44 benchmark cases have zero late DMA,
PPU overflow or late highway commits. The independent clean rebuild is
byte-identical; 1,688 source/asset inputs match the archive,
which passes CRC and every extracted-byte comparison. Full manual campaigns
and physical gun hardware were not rerun.

[Changes](CHANGES-v1.0.1a.txt) · [QA scope](QA-v1.0.1a.txt) ·
[101-page native sprite/animation/weapon/level/challenge guide](SPRITE-AND-LEVEL-GUIDE-v1.0.1a.pdf) ·
[Weapon/enemy chapter rules](CHAPTER-RULES-v1.0.1a.md)

Back up your `.srm`, then copy/rename it to the A ROM's basename. Battery-save
format 9 remains; earlier-ROM savestates are incompatible. Keep E and A as
separate ROM files for back-to-back testing.

Files in the repository root:

```text
Cryptid_Nightfall_v1.0.1a.sfc
Cryptid_Nightfall_v1.0.1a.zip
CHANGES-v1.0.1a.txt
QA-v1.0.1a.txt, QA-v1.0.1a.json
CHAPTER-RULES-v1.0.1a.md
SPRITE-AND-LEVEL-GUIDE-v1.0.1a.pdf
PERFORMANCE-COMPARISON-v1.0.1a.pdf
PERFORMANCE-TABLES-v1.0.1a.pdf
OVERCLOCK-BENCHMARKS-v1.0.1a.pdf
```

The complete project ZIP contains:

```text
Cryptid_Nightfall_v1.0.1a/
  Cryptid_Nightfall_v1.0.1a.sfc, Cryptid_Nightfall_v1.0.1a.sym
  Makefile, hdr.asm, README.txt, QA.txt, SHA256SUMS.txt
  src/                  Game, native renderer/depth/HUD, cache and SPC/audio
  assets/approved100/   Canonical enemy/boss poses
  assets/approved102/   Huge sweeps and packing provenance
  assets/approved103/   Painful recoil and target semicircles
  assets/approved104/   Full-body guard/collapse repairs and provenance
  assets/               Linked art, masks, maps, palettes and soundbank
  tools/                Conversion, documentation, rebuild and packaging
  qa/                   Tests, final-ROM reports/logs and actual screenshots
    baseline105/        Independently rerun E normal benchmark evidence
    disabled105/        Normal timing and differential/cache/cost checks
    light105/, compatible105/, max105/
  ...                   Current PDFs, chapter rules, credits and history
```

[Checksums](SHA256SUMS.txt) · [Package verification](PACKAGE-v1.0.1a.json) ·
[Rebuild input manifest](REBUILD-v1.0.1a.json)



**Latest playable build: v1.0.0e — playtest repairs, harder badges and more active Agent encounters.**

[Download ROM](https://github.com/rcl0ng/Cryptid-Nightfall/raw/refs/heads/main/Cryptid_Nightfall_v1.0.0e.sfc) ·
[Download complete project ZIP](https://github.com/rcl0ng/Cryptid-Nightfall/raw/refs/heads/main/Cryptid_Nightfall_v1.0.0e.zip)

- Repairs glitched scene transitions and moves cutscene titles into the upper
  black margin. Highway enemies show HP bars throughout visible entry animations.
- Restores Vesper's full head/body in all collapse poses. Vesperoth stays standing
  after transforming. Guard firing poses keep a complete body; his movement and
  defensive sliding feel are retained.
- Moves pickup/badge boxes earlier in n-2: none occupy its final screen or carry
  into the boss arena. Floating boss supplies retain ordinary eligibility.
- Fixes Chapter 7 completion through chapter select: **19/21 badges gets the partial
  ending; all 21 gets the complete ending**. The old replay path bypassed ending
  choice and used a generic results background.
- Agent/Veteran enemies attack sooner, leave less downtime and overlap attacks
  earlier. Existing on-screen actor limits and chapter rosters remain. Selected
  armored guards gain one HP.
- Health pickups **still heal both living agents**: Rookie +6, Agent +2, Veteran +2
  each. Campaign HP carries between sections/chapters; checkpoints restore saved HP.

Every boss can randomly choose **Light, Standard or Heavy** target challenges.
The first boss favors Light (75% / 20% / 5%); later bosses favor stronger checks,
reaching 10% / 30% / 60% at Vesperoth. Base windows are 3 / 4.5 / 6 seconds, with
chapter/difficulty adjustments and 2 / 4 / 5 HP per marker. Missed sweep damage
scales 10% / 20% / 30% of maximum player HP; successful challenge damage scales
1/16 / 2/16 / 3/16 of maximum boss HP, followed by painful recoil. Vesper has three
markers; Vesperoth has four. Semicircle time/HP bars and all 24 sweep positions remain.

There are **three badges per chapter, one of each challenge**. Shoot a cache to
activate it and follow the HUD cue:

1. **Guarded:** defeat the guarding enemy, then shoot the exposed badge to collect.
2. **Timed:** shoot during the gold/open phase to expose the badge, then shoot the
   exposed badge to collect.
3. **Three seals:** hit each of the three marked spots once, then shoot the exposed
   badge to collect. Repeating one spot or using splash does not clear the others.

Agent/Veteran allow six seconds to solve the cache and three to collect the badge;
Rookie allows eight and four. Missing the opportunity does not award a badge.
Five-shot MG, grouped sound/ammo, existing sprite layers, weapon/enemy allowances,
trainer rockets, UFO crash/entrance and battery-save format 9 remain.

[Changes](CHANGES-v1.0.0e.txt) · [QA scope](QA-v1.0.0e.txt) ·
[101-page native sprite/animation/weapon/level/challenge guide](SPRITE-AND-LEVEL-GUIDE-v1.0.0e.pdf) ·
[Weapon/enemy chapter rules](CHAPTER-RULES-v1.0.0e.md) ·
[Repaired Vesper collapse](Vesper-collapse-v1.0.0e.png) · [Guard firing poses](armed-guard-v1.0.0e.png)

Completed gameplay updates/sec on the supplied core:

| Scenario | Normal timing | Max overclock |
|---|---:|---:|
| Chapter 1 field | 21.94 | 51.79 |
| Chapter 7 field | 20.83 | 48.28 |
| Boss, no firing | 27.14 | 55.49 |
| Field, co-op MG | 22.84 | 51.99 |
| Final boss, co-op MG | 26.79 | 55.49 |
| Chapter 6 control, co-op Laser | 20.03 | 46.83 |

The more active encounters are somewhat slower than D in several field/weapon
scenarios. These are bounded averages with changing encounter traces, not identical
replays or guaranteed minimums. This build does **not** reach steady 30 or 60
gameplay updates/sec. Display refresh remains 60.0988 Hz. Max increases the emulated
CPU budget and is reported separately from normal SNES timing; pose count is not FPS.

[Full v0.9.8–current history and chart PDF](PERFORMANCE-TABLES-v1.0.0e.pdf) ·
[Normal methodology](PERFORMANCE-HISTORY-v1.0.0e.md) ·
[Normal/Light/Compatible/Max PDF](OVERCLOCK-BENCHMARKS-v1.0.0e.pdf) ·
[Benchmark CSV](overclock-benchmarks-v1.0.0e.csv)

**116 current-ROM report groups pass.** Coverage includes all eight boss forms
and all three tiers at Normal/Max, all 192 sweep packets, all three real-input
badge challenges, every highway entry kind/style, cutscene publication, native
art, health carryover and actual chapter selection with incomplete badge totals.
MG, reload, audio, layering, rosters, pickups, water, UFO and saves regressions pass.
All 44 benchmark cases have zero late DMA, PPU overflow or late highway commits.
The independent clean build is byte-identical; 1,679 copied inputs match the archive,
which passes CRC and every extracted-byte comparison. Full manual campaigns and
physical gun hardware were not rerun; this balance is ready for playtesting.

The ROM is **6 MiB extended LoROM**. Back up your `.srm`, then copy/rename it to
this ROM's basename. Battery-save format 9 remains; earlier-ROM savestates are
incompatible.

Files in the repository root:

```text
Cryptid_Nightfall_v1.0.0e.sfc
Cryptid_Nightfall_v1.0.0e.zip
CHANGES-v1.0.0e.txt
QA-v1.0.0e.txt, QA-v1.0.0e.json
CHAPTER-RULES-v1.0.0e.md
SPRITE-AND-LEVEL-GUIDE-v1.0.0e.pdf
PERFORMANCE-TABLES-v1.0.0e.pdf
OVERCLOCK-BENCHMARKS-v1.0.0e.pdf
```

The complete project ZIP contains:

```text
Cryptid_Nightfall_v1.0.0e/
  Cryptid_Nightfall_v1.0.0e.sfc, Cryptid_Nightfall_v1.0.0e.sym
  Makefile, hdr.asm, README.txt, QA.txt, SHA256SUMS.txt
  src/                  Complete game, native renderer/depth/HUD and SPC/audio
  assets/approved100/   Current isolated canonical enemy/boss poses
  assets/approved102/   Retained huge sweeps and packing provenance
  assets/approved103/   Retained painful recoil and target semicircles
  assets/approved104/   Full-body guard/collapse repairs, source and provenance
  assets/               Linked graphics, palettes, masks, maps and soundbank
  tools/                Conversion, documentation, verification and packaging
  qa/                   Tests, final-ROM reports/logs and actual screenshots
  ...                   Current PDFs, chapter rules, credits and measured history
```

[Checksums](SHA256SUMS.txt) · [Package verification](PACKAGE-v1.0.0e.json) ·
[Rebuild input manifest](REBUILD-v1.0.0e.json)



**Latest playable build: v1.0.0d — reload fixes, sprite layering and painful boss recoil.**

[Download ROM](https://github.com/rcl0ng/Cryptid-Nightfall/raw/refs/heads/main/Cryptid_Nightfall_v1.0.0d.sfc) ·
[Download complete project ZIP](https://github.com/rcl0ng/Cryptid-Nightfall/raw/refs/heads/main/Cryptid_Nightfall_v1.0.0d.zip)

- Fixes MG depletion leaving the replacement pistol unable to fire without pausing.
  Both agents pass fresh pistol-trigger checks after full and partial MG depletion.
- P2 uses the same reload shortcut as P1. Both IR players get first-sampled
  offscreen-trigger reload, latched until release so holding it cannot restart it.
- Boss intro text, dropped rewards and pistol flashes draw above their intended
  world layers. Flying enemies sort by projected floor depth. Rear enemies remain
  visible over the ground while boxes cover them at the appropriate depth.
- Normal boss tiles and sizes rebuild after huge sweeps, fixing corrupted returns.
  Actual committed volleys/lunges alternate between living agents. Water entrances
  are restricted to **3-1**, and UFO smoke stays near the crashed saucer.
- Each boss target has an **amber countdown semicircle above** and **green HP
  semicircle below**. Success deals **ceil(maximum boss HP / 8)** damage once,
  with three new painful recoil drawings per boss: impact, buckle, recovery.
  A lethal bonus completes recoil before the existing death sequence.

The approved 24-position huge sweeps, early harder challenge with reduced miss
penalty, five-shot MG/grouped sound/ammo behavior, carried boss boxes and existing
UFO crash/Vesper collapse and transformation remain. Chapter 6 is flying-only
with Shotgun/Rocket/Laser pickups; trainer weapon pickups give rockets.

[Changes](CHANGES-v1.0.0d.txt) · [QA scope](QA-v1.0.0d.txt) ·
[99-page native sprite/animation/weapon/level guide](SPRITE-AND-LEVEL-GUIDE-v1.0.0d.pdf) ·
[Weapon/enemy chapter rules](CHAPTER-RULES-v1.0.0d.md) ·
[All eight bosses’ painful recoil artwork](boss-recoil-v1.0.0d.png)

![Actual target semicircles on the supplied core](boss-targets-v1.0.0d.png)

Completed gameplay updates/sec on the supplied core:

| Scenario | Normal timing | Max overclock |
|---|---:|---:|
| Chapter 1 field | 22.94 | 53.89 |
| Chapter 7 field | 21.64 | 51.79 |
| Boss, no firing | 27.04 | 55.49 |
| Field, co-op MG | 24.79 | 54.79 |
| Final boss, co-op MG | 26.94 | 55.49 |
| Chapter 6 control, co-op Laser | 20.68 | 50.23 |

This build **does not reach steady 30 or 60 gameplay updates/sec**. Some normal
field cases are slower than v1.0.0c; boss results are close. These fixes prioritize
correct input, layering and target feedback. Display refresh remains 60.0988 Hz.
Max increases the emulated CPU budget and is measured separately from normal
SNES timing. Values are bounded scenario averages, not guaranteed minimums or
identical instruction-by-instruction replay traces. A pose count is not FPS.

[Full v0.9.8–current history and chart PDF](PERFORMANCE-TABLES-v1.0.0d.pdf) ·
[Normal methodology](PERFORMANCE-HISTORY-v1.0.0d.md) ·
[Normal/Light/Compatible/Max PDF](OVERCLOCK-BENCHMARKS-v1.0.0d.pdf) ·
[Benchmark CSV](overclock-benchmarks-v1.0.0d.csv)

**77 current-ROM report groups pass**, including all eight boss forms at Normal
and Max. Tests cover actual IR reload sampling, MG exhaustion, once-only recoil
damage and lethal recovery, exact target textures in both buffers, real overlap
pixels, terrain pixels, all 192 sweep packets, normal animations, pickups,
chapter rules, audio and saves. All 44 benchmark cases have zero late DMA, PPU
overflow or late highway commits. The independent clean rebuild is byte-identical;
1,665 copied inputs match the package, which passes CRC and every extracted-byte
comparison. Full manual campaigns and physical gun hardware were not rerun.

The ROM is **6 MiB extended LoROM**. Battery-save format 9 remains unchanged.
Back up your `.srm`, then copy/rename it to the new ROM basename. Earlier-ROM
savestates are incompatible.

Files in the repository root:

```text
Cryptid_Nightfall_v1.0.0d.sfc
Cryptid_Nightfall_v1.0.0d.zip
CHANGES-v1.0.0d.txt
QA-v1.0.0d.txt, QA-v1.0.0d.json
CHAPTER-RULES-v1.0.0d.md
SPRITE-AND-LEVEL-GUIDE-v1.0.0d.pdf
PERFORMANCE-TABLES-v1.0.0d.pdf
OVERCLOCK-BENCHMARKS-v1.0.0d.pdf
```

The complete project ZIP contains:

```text
Cryptid_Nightfall_v1.0.0d/
  Cryptid_Nightfall_v1.0.0d.sfc, Cryptid_Nightfall_v1.0.0d.sym
  Makefile, hdr.asm, README.txt, QA.txt, SHA256SUMS.txt
  src/                  Full game, native renderer/depth/HUD and SPC/audio
  assets/approved100/   Retained repaired canonical enemy/boss sheets
  assets/approved102/   Huge sweeps, provenance and packing metadata
  assets/approved103/   Painful recoil art, source/provenance and target bars
  assets/               Complete linked art, maps, masks, palettes and soundbank
  tools/                Conversion, documentation, verification and packaging
  qa/                   Tests, final-ROM reports/logs and actual screenshots
  ...                   Current PDFs, chapter rules, credits and measured history
```

[Checksums](SHA256SUMS.txt) · [Package verification](PACKAGE-v1.0.0d.json) ·
[Rebuild input manifest](REBUILD-v1.0.0d.json)



**Latest playable build: v1.0.0c — approved huge24-position boss sweeps.**

[Download ROM](https://github.com/rcl0ng/Cryptid-Nightfall/raw/refs/heads/main/Cryptid_Nightfall_v1.0.0c.sfc) ·
[Download complete project ZIP](https://github.com/rcl0ng/Cryptid-Nightfall/raw/refs/heads/main/Cryptid_Nightfall_v1.0.0c.zip)

- All eight boss forms now use the approved24-position sweep:22 action drawings
  between the original native target stance at each end. Peak width is83.2–87.5%
  of the screen. Corrected Mothman panels, Vesperoth's swoosh, the Sandstrider's
  rotating frontal fan and the UFO's wide beam are included.
- Each form gets one early harder target challenge with75% of its usual time.
  Missing that early check costs about10% maximum HP; later misses retain25%.
  Clearing the targets cancels the attack. Each player receives at most one hit.
- Arena backgrounds remain visible; damage graphics and HUD draw above the boss.
  Complete sprite frames publish from separate buffers without clipping/wrapping.
  The highway boss uses compact terrain and moving lane marks; field Mode7 stays.
- HUD conversion updates changed tiles during ordinary boss play. All three
  contiguous soundbank chunks are retained, fixing a final-boss loading stall.

B's MG pickup/ammo, water pools, dark-pixel repairs, ground-depth sorting and
boss-box carryover remain. UFO keeps its sideways crash/secret entrance; Vesper
keeps collapse, the held defeat prompt, dialogue and the rise/transformation.
Chapter6 remains flying-only with Shotgun/Rocket/Laser pickups and no normal MG.
Trainer weapon pickups give rockets. Battery-save format9 is unchanged.

[Changes](CHANGES-v1.0.0c.txt) · [QA scope](QA-v1.0.0c.txt) ·
[90-page native sprite/animation/weapon/level guide](SPRITE-AND-LEVEL-GUIDE-v1.0.0c.pdf) ·
[Chapter rules](CHAPTER-RULES-v1.0.0c.md) ·
[Approved high-resolution sweep PDF](Cryptid-Nightfall-v1.0.0c-Boss-Sweeps-24-Frame-Approval.pdf) ·
[Approval art sources](Cryptid-Nightfall-v1.0.0c-Boss-Sweep-Art-Sources.zip)

![Actual C boss sweeps: visible backgrounds and foreground damage](boss-sweeps-v1.0.0c.png)

Completed gameplay updates/sec on the supplied core:

| Scenario | Normal timing | Max overclock |
|---|---:|---:|
| Chapter1 field | 25.94 | 55.29 |
| Chapter7 field | 23.54 | 51.79 |
| Boss, no firing | 27.14 | 55.49 |
| Field, co-op MG | 26.14 | 54.79 |
| Final boss, co-op MG | 26.89 | 55.49 |
| Chapter6 control, co-op Laser | 22.29 | 48.73 |

This is an animation update, **not steady30 or60 gameplay updates/sec**. Normal
boss throughput is below the archived B result; field rates remain close to B.
Display refresh stays60.0988Hz.24 poses is a sequence count, not24FPS: the full
sweep/recovery takes roughly5–6 seconds Normal and3.5–4.5 seconds Max in these
checks. Transfers stay within the tested blanking budget and every pose appears.
Max increases the emulated CPU budget; keep it separate from normal-SNES timing.
These are scenario averages, not guaranteed minimums or identical replay traces.

[Full v0.9.8–current history and chart PDF](PERFORMANCE-TABLES-v1.0.0c.pdf) ·
[Normal methodology](PERFORMANCE-HISTORY-v1.0.0c.md) ·
[Normal/Light/Compatible/Max PDF](OVERCLOCK-BENCHMARKS-v1.0.0c.pdf) ·
[Benchmark CSV](overclock-benchmarks-v1.0.0c.csv)

45 current-ROM report groups pass. All eight forms publish all24 positions at
Normal and Max timing; all192 packed frames reconstruct exactly and fit sprite
budgets. Checks cover target success/failure, pause, damage budgets, lethal
recovery, actual HUD maps, normal animations/deaths, MG/audio, pickups, water,
layering and saves. All44 benchmark cases have zero late DMA, PPU overflow and
late road commits. The independent clean rebuild is byte-identical;1,627 copied
inputs match the package, which passes CRC and every extracted-byte comparison.
Full manual campaigns and physical gun hardware were not rerun.

The ROM is now **6MiB extended LoROM**. Back up your `.srm`, then copy/rename it
to the new ROM basename. Earlier-ROM savestates are incompatible.

Files in the repository root:

```text
Cryptid_Nightfall_v1.0.0c.sfc
Cryptid_Nightfall_v1.0.0c.zip
CHANGES-v1.0.0c.txt
QA-v1.0.0c.txt, QA-v1.0.0c.json
CHAPTER-RULES-v1.0.0c.md
SPRITE-AND-LEVEL-GUIDE-v1.0.0c.pdf
PERFORMANCE-TABLES-v1.0.0c.pdf
OVERCLOCK-BENCHMARKS-v1.0.0c.pdf
```

The complete project ZIP contains:

```text
Cryptid_Nightfall_v1.0.0c/
  Cryptid_Nightfall_v1.0.0c.sfc, Cryptid_Nightfall_v1.0.0c.sym
  Makefile, hdr.asm, README.txt, QA.txt, SHA256SUMS.txt
  src/                  Full game, native renderer/depth/HUD and SPC/audio
  assets/approved100/   Retained repaired canonical enemy/boss sheets
  assets/approved102/   New native sweeps, provenance and packing metadata
  assets/               Complete linked graphics, palettes, masks and soundbank
  tools/                Conversion, documentation, verification and packaging
  qa/                   Final-ROM tests, reports, logs and actual screenshots
  ...                   Current PDFs, chapter rules, credits and measured history
```

[Checksums](SHA256SUMS.txt) · [Package verification](PACKAGE-v1.0.0c.json) ·
[Rebuild input manifest](REBUILD-v1.0.0c.json)



**v1.0.0b — fixes from the v1.0.0a Max-overclock playtest.**

[Download ROM](https://github.com/rcl0ng/Cryptid-Nightfall/raw/refs/heads/main/Cryptid_Nightfall_v1.0.0b.sfc) ·
[Download complete project ZIP](https://github.com/rcl0ng/Cryptid-Nightfall/raw/refs/heads/main/Cryptid_Nightfall_v1.0.0b.zip)

- Fixes stale ammo HUD updates. Ordinary shots spend one unit; MG shows five per
  full burst, with partial/interrupted bursts charging only real bullets.
- Clears old firing/reload/offscreen state on weapon pickup and simplifies burst
  scheduling. Real MG pickup-to-next-trigger tests pass without pausing.
- Gives boxes and enemies consistent ground-depth layering, including boss
  columns and highway boxes. Projectiles/crosshairs retain foreground slots.
- Preserves remaining field boxes and open rewards into the boss fight. They
  remain openable/collectible; dialogue pauses expiry and play resumes its timer.
- Avoids box/scenery footprints for water entrances, relocates to clear pool
  positions and shows native pools/ripples before and briefly after emergence.
- Repairs dark armor/clothing transparency in the approved sprites. Native
  graphics, masks and bounds rebuild together; original character designs remain.

The five-shot MG feel, grouped sound, shotgun buckshot, Vesper collapse/rise,
UFO crash/beam, chapter weapon/enemy rules and trainer rockets remain in place.
Chapter6 stays flying-only with Shotgun/Rocket/Laser pickups and no normal MG.

[Changes](CHANGES-v1.0.0b.txt) · [QA scope](QA-v1.0.0b.txt) ·
[82-page sprite/animation/level guide](SPRITE-AND-LEVEL-GUIDE-v1.0.0b.pdf) ·
[Chapter rules](CHAPTER-RULES-v1.0.0b.md)

![Repaired dark guard artwork and box layering](sprite-repair-v1.0.0b.png)

Gameplay updates/sec, same supplied core and ROM:

| Scenario | Normal timing | Max overclock |
|---|---:|---:|
| Chapter1 field | 26.14 | 55.19 |
| Chapter7 field | 23.94 | 52.39 |
| Boss, no firing | 41.47 | 58.30 |
| Field, co-op MG | 25.14 | 54.59 |
| Final boss, co-op MG | 28.70 | 58.20 |
| Chapter6 control, co-op Laser | 22.44 | 49.63 |

The depth corrections add work at normal CPU timing. Max remains about50–58 in
these scenarios, but this is not steady60 or a guaranteed minimum. Overclock
results stay separate from the normal-SNES baseline; no30Hz cap was added.

[Full version history and chart PDF](PERFORMANCE-TABLES-v1.0.0b.pdf) ·
[Normal methodology](PERFORMANCE-HISTORY-v1.0.0b.md) ·
[Light/Compatible/Max comparison PDF](OVERCLOCK-BENCHMARKS-v1.0.0b.pdf) ·
[Overclock CSV](overclock-benchmarks-v1.0.0b.csv)

Nineteen current-ROM report groups pass, with separate Max regression reports.
Checks include actual displayed ammo digits, real MG pickup/trigger bursts,
box carryover/open/collect during a boss fight, natural water placement, native
sprite payloads, layer priorities and existing save/weapon/audio behavior.
All44 benchmark cases pass late-DMA, PPU-overflow and road timing checks.
The independent clean rebuild is byte-identical;1143 packaged build inputs
match that rebuilt source. Full campaigns/physical gun hardware were not rerun.

Back up your `.srm` and copy/rename it to the new ROM basename. SRAM format9 is
unchanged; older-ROM savestates are incompatible.

Files in the repository root:

```text
Cryptid_Nightfall_v1.0.0b.sfc
Cryptid_Nightfall_v1.0.0b.zip
CHANGES-v1.0.0b.txt
QA-v1.0.0b.txt
CHAPTER-RULES-v1.0.0b.md
SPRITE-AND-LEVEL-GUIDE-v1.0.0b.pdf
PERFORMANCE-TABLES-v1.0.0b.pdf
OVERCLOCK-BENCHMARKS-v1.0.0b.pdf
```

The complete project ZIP retains:

```text
Cryptid_Nightfall_v1.0.0b/
  Cryptid_Nightfall_v1.0.0b.sfc, Cryptid_Nightfall_v1.0.0b.sym
  Makefile, hdr.asm, README.txt, QA.txt, SHA256SUMS.txt
  src/                  Full game, native rendering/depth and audio source
  assets/approved100/   Repaired isolated native sheets and provenance
  assets/               Graphics, palettes, masks, backgrounds and music
  tools/                Conversion, documentation and packaging tools
  qa/                   Current reports, Max checks, scripts and screenshots
  ...                   Guides, chapter rules, measured history and prior docs
```

[Checksums](SHA256SUMS.txt)

<details>
<summary>Previous builds and archived release notes</summary>


**Latest playable build: v1.0.0a — approved enemy/boss artwork and sprite depth ordering.**

[Download the ROM](https://github.com/rcl0ng/Cryptid-Nightfall/raw/refs/heads/main/Cryptid_Nightfall_v1.0.0a.sfc) ·
[Download the complete project ZIP](https://github.com/rcl0ng/Cryptid-Nightfall/raw/refs/heads/main/Cryptid_Nightfall_v1.0.0a.zip)

The new graphics are now in-game: eight-frame movement, turn/setup/frontal-fire
cycles, ferocious large lunges for melee types, boss projectile casts and
failed-target sweeps. Each native pose is isolated from neighboring review-sheet
fragments. Ordinary enemies retain splats/explosions. Sandstrider keeps its crab
form and frontal fan; the UFO keeps its smooth beam, sideways crash and secret
entrance. Vesper collapses and lies down for the defeat/trigger prompt, then
rises and transforms after dialogue. Other bosses melt vertically at fixed width.

Complete enemy bodies now sort by ground depth. Enemies nearer the bottom draw
in front of those farther back; lunges approach from their original depth toward
the foreground. Projectiles and crosshairs remain ahead of enemy bodies. Native
OAM save/sort/restore preserves complete body pieces and retained rendering.

[82-page native sprite, animation and level guide](SPRITE-AND-LEVEL-GUIDE-v1.0.0a.pdf) ·
[Full performance tables/chart PDF](PERFORMANCE-TABLES-v1.0.0a.pdf) ·
[Chapter weapon/enemy rules](CHAPTER-RULES-v1.0.0a.md) ·
[Changes](CHANGES-v1.0.0a.txt) · [QA scope](QA-v1.0.0a.txt)

Chapter6 remains flying-only and allows Shotgun, Rocket and Laser; no normal MG
pickups. Trainer weapon pickups give rockets. Five-shot MG, grouped audio/ammo
HUD and the smaller shotgun buckshot effect remain in place.

![Human Vesper lies down before the defeat prompt](Vesper-collapse-v1.0.0a.png)

Completed gameplay updates/sec on the supplied core, default CPU timing, no overclock:

| Version | Chapter1 field | Chapter7 field | Boss no fire | Field co-op MG | Highway co-op MG | Final co-op MG |
|---|---:|---:|---:|---:|---:|---:|
| 0.9.8 | 9.72 | 8.71 | 10.62 | - | - | - |
| 0.9.82 | 21.94 | 20.03 | 27.95 | 19.88 | 13.97 | 25.14 |
| 0.9.85 | 30.95 | 29.75 | 52.39 | 26.79 | 22.24 | 30.55 |
| 0.9.87 | 31.55 | 29.85 | 51.48 | 25.34 | 24.49 | 31.15 |
| 0.9.88 | 31.05 | 29.95 | 51.28 | 28.65 | 25.04 | 33.10 |
| 0.9.89 | 31.05 | 29.95 | 51.28 | 28.65 | Not allowed | 32.85 |
| 0.9.9 | 31.05 | 29.95 | 51.28 | 28.65 | Not allowed | 33.10 |
| 1.0.0a | 28.05 | 26.64 | 55.69 | 26.44 | Not allowed | 36.21 |


The new art and depth sorting add field work: this build is slower in the field
than v0.9.9, while the measured boss scenarios improve. It does **not** achieve
steady30 or60 gameplay updates/sec. Display refresh remains about60.10Hz; no30Hz
cap was added. These are bounded scenario measurements, not guaranteed minimums
or identical replay traces across versions. Missing versions are not estimated.

Chapter6 controlled results: no fire **26.94**, co-op Laser **23.74**, Rocket
**27.50**, Laser/Rocket **27.14**, Shotgun **26.24** updates/sec.
[History and methodology](PERFORMANCE-HISTORY-v1.0.0a.md) ·
[Chapter6 CSV](chapter6-loadouts-v1.0.0a.csv)

![Measured update history](updates-history.png)

Separate CPU overclock comparison on the **same v1.0.0a ROM**:

| Scenario | Normal | Light | Compatible | Max |
|---|---:|---:|---:|---:|
| Chapter1 field | 28.05 | 30.15 | 39.67 | 55.99 |
| Chapter7 field | 26.64 | 27.65 | 30.35 | 53.79 |
| Boss, no sustained fire | 55.69 | 56.49 | 58.20 | 58.30 |
| Field, co-op MG | 26.44 | 29.75 | 43.22 | 55.89 |
| Final boss, co-op MG | 36.21 | 44.77 | 57.69 | 58.20 |
| Chapter6 control, co-op Laser | 23.74 | 26.04 | 32.05 | 54.39 |

[All overclock scenarios and chart PDF](OVERCLOCK-BENCHMARKS-v1.0.0a.pdf) ·
[Data/methodology](OVERCLOCK-BENCHMARKS-v1.0.0a.md) ·
[CSV](overclock-benchmarks-v1.0.0a.csv)

Select **Core Options > Reduce Slowdown > Light / Compatible / Max**. Default
is disabled. These settings increase the emulated CPU budget; they do not replace
the normal-SNES baseline. All33 added overclock cases pass the benchmark DMA,
sprite and highway timing checks. Max approaches60 but does not achieve steady60;
rates are averages and are not full-campaign compatibility certification.


Sixteen current-ROM QA groups pass, including eight-pose enemy/boss animation,
all sixteen morph poses, native art/mask checks, MG/audio/HUD, pickup/save rules,
and depth ordering. The visible overlap test matched119 complete lunge draws
across all eight poses as the enemy crossed from behind to foreground. The UFO
beam produced84 distinct draws on consecutive display refreshes, including the
co-op firing stress case. Benchmarks have zero late DMA and PPU overflows.
The clean source rebuild is byte-identical. See the linked QA scope for limits.

Back up your `.srm`, then copy/rename it to match the new ROM basename. Battery
save format remains v9. Earlier-ROM emulator savestates are incompatible.

Files in the repository root:

```text
Cryptid_Nightfall_v1.0.0a.sfc
Cryptid_Nightfall_v1.0.0a.zip
SPRITE-AND-LEVEL-GUIDE-v1.0.0a.pdf
PERFORMANCE-TABLES-v1.0.0a.pdf
OVERCLOCK-BENCHMARKS-v1.0.0a.pdf
overclock-benchmarks-v1.0.0a.csv
CHAPTER-RULES-v1.0.0a.md
CHANGES-v1.0.0a.txt
QA-v1.0.0a.txt
PERFORMANCE-HISTORY-v1.0.0a.md
chapter6-loadouts-v1.0.0a.csv
```

The ZIP preserves the complete project tree:

```text
Cryptid_Nightfall_v1.0.0a/
  Cryptid_Nightfall_v1.0.0a.sfc
  Cryptid_Nightfall_v1.0.0a.sym
  Makefile, hdr.asm, README.txt, QA.txt, SHA256SUMS.txt
  src/                  C, native renderer/ordering and audio source
  assets/
    approved100/        Isolated indexed sprites and import provenance
    ...                 Native graphics, palettes, masks, backgrounds and music
  tools/                Native conversion, documentation and packaging tools
  qa/                   Current reports, tests, instrumentation and screenshots
  ...                   Sprite guide, rules, performance history and prior docs
```

[Checksums](SHA256SUMS.txt) ·
[Archived high-resolution art approval, Revision B](Cryptid-Nightfall-v1.0-Enemy-and-Boss-Art-Approval-Revision-B.pdf)

<details>
<summary>Archived release notes and artwork review</summary>


**v1.0 artwork review, Revision B:** [Download the revised 67-page PDF](Cryptid-Nightfall-v1.0-Enemy-and-Boss-Art-Approval-Revision-B.pdf) ·
[Changes and page index](ART-REVIEW-v1.0-Revision-B.md)

Preserves the first v1.0 PDF's walking/flying artwork and page order. Corrects
forward-facing firing, adds ferocious raised-hand lunges, removes regular body
deaths, retains the UFO crash, and revises Vesper to collapse -> defeat/trigger
-> dialogue -> rise and transform (pages 59-65). **Artwork approval only;
v0.9.9 remains the playable build.**

[Download v0.9.9 shotgun buckshot ROM](https://github.com/rcl0ng/Cryptid-Nightfall/raw/refs/heads/main/Cryptid_Nightfall_v0.9.9.sfc)

[Download v0.9.9 complete project ZIP](https://github.com/rcl0ng/Cryptid-Nightfall/raw/refs/heads/main/Cryptid_Nightfall_v0.9.9.zip)

The shotgun now has a **16-pixel buckshot splash**, half the rocket's 32-pixel
radius. Direct hits deal 3 damage; nearby enemies take 1, once per shell each.
A tighter, shorter impact reuses the existing player effect slots and fire tiles.
Cover and submerged entry remain protected. Bosses and shootable projectiles
keep their existing direct-hit rules. One shell is consumed per shot.

Weapon allowances and enemy rosters remain unchanged: Chapter 6 has Shotgun,
Rocket and Laser, with flying enemies only. Trainer weapon pickups give rockets.

[Updated 42-page sprite/level guide](SPRITE-AND-LEVEL-GUIDE-v0.9.9.pdf) ·
[Performance tables/chart PDF](PERFORMANCE-TABLES-v0.9.9.pdf) ·
[Chapter weapon/enemy rules](CHAPTER-RULES-v0.9.9.md) ·
[Changes](CHANGES-v0.9.9.txt) · [QA scope](QA-v0.9.9.txt)

![Co-op shotgun buckshot (left) and rocket impact (right)](buckshot-v0.9.9.png)

Completed gameplay updates/sec, supplied-core default CPU timing, no overclock:

| Version | Chapter 1 field | Chapter 7 field | Boss, no sustained fire | Field, co-op MG | Highway, co-op MG | Final boss, co-op MG |
|---|---:|---:|---:|---:|---:|---:|
| 0.9.8 | 9.72 | 8.71 | 10.62 | — | — | — |
| 0.9.82 | 21.94 | 20.03 | 27.95 | 19.88 | 13.97 | 25.14 |
| 0.9.85 | 30.95 | 29.75 | 52.39 | 26.79 | 22.24 | 30.55 |
| 0.9.87 | 31.55 | 29.85 | 51.48 | 25.34 | 24.49 | 31.15 |
| 0.9.88 | 31.05 | 29.95 | 51.28 | 28.65 | 25.04 | 33.10 |
| 0.9.89 | 31.05 | 29.95 | 51.28 | 28.65 | Not allowed | 32.85 |
| 0.9.9 | 31.05 | 29.95 | 51.28 | 28.65 | Not allowed | 33.10 |

Chapter 6 controlled co-op shotgun test: **27.40 updates/sec**, compared with
**27.34** on the published v0.9.89 parent. Encounter timing can vary; these
are scenario measurements, not guaranteed minimums. This is a gameplay change,
not a performance optimization. Steady 30 remains unachieved across all scenes.
Display refresh is about 60.10 Hz; this build adds no 30 Hz cap.

[Full measurement notes](UPDATES-HISTORY.md) · [Chapter 6 loadout CSV](chapter6-loadouts-v0.9.9.csv) ·
[Checksums](SHA256SUMS.txt)

Nineteen current-ROM report groups pass. A clean rebuild, including the SPC
source, matches the tested ROM byte-for-byte. ZIP CRC and every extracted file
are verified (1,270 files). The ZIP preserves the complete project tree:

```text
Cryptid_Nightfall_v0.9.9/
  src/       gameplay, native renderers, sound driver (.asm/.spc)
  assets/    native art, music and grouped MG cues
  tools/     build, packaging, rule/PDF and chart generators
  qa/        matching tests, reports, historical controls and core patch
  Makefile
  README.txt
  QA.txt
  CHAPTER-RULES-v0.9.9.md
  PERFORMANCE-HISTORY-v0.9.9.md
  PERFORMANCE-TABLES-v0.9.9.pdf
  SPRITE-AND-LEVEL-GUIDE-v0.9.9.pdf
  Cryptid_Nightfall_v0.9.9.sfc
```

Back up and rename battery `.srm` to the new ROM basename. SRAM remains v9;
older-ROM savestates are incompatible. Human campaign, Wiimote feel and hardware
tests remain outside automated scope.

---

Previous build notes follow.

[Download v0.9.89 Chapter 6 weapon test ROM](https://github.com/rcl0ng/Cryptid-Nightfall/raw/refs/heads/main/Cryptid_Nightfall_v0.9.89.sfc)

[Download v0.9.89 complete project ZIP](https://github.com/rcl0ng/Cryptid-Nightfall/raw/refs/heads/main/Cryptid_Nightfall_v0.9.89.zip)

Chapter 6 MG candidates now alternate **Laser / Rocket Launcher** replacements.
Shotgun remains allowed. Other chapter weapons and enemy rosters are unchanged;
Chapter 6 stays flying-only, and trainer stays rocket-only. Old Chapter 6 MG boss
checkpoints become Laser with proportional ammo: 80 MG rounds correspond to
40 Laser rounds, rounded up for partial magazines and capped at 40.

[Updated 41-page sprite/level guide, including performance tables](SPRITE-AND-LEVEL-GUIDE-v0.9.89.pdf) ·
[Performance tables/chart PDF](PERFORMANCE-TABLES-v0.9.89.pdf) ·
[Chapter weapon/enemy rules](CHAPTER-RULES-v0.9.89.md) ·
[Enemy portraits](enemy-roster-v0.9.89.png)

Completed gameplay updates/sec, normal supplied-core timing, no overclock:

| Version | Chapter 1 field | Chapter 7 field | Boss, no sustained fire | Field, co-op MG | Highway, co-op MG | Final boss, co-op MG |
|---|---:|---:|---:|---:|---:|---:|
| 0.9.8 | 9.72 | 8.71 | 10.62 | — | — | — |
| 0.9.82 | 21.94 | 20.03 | 27.95 | 19.88 | 13.97 | 25.14 |
| 0.9.85 | 30.95 | 29.75 | 52.39 | 26.79 | 22.24 | 30.55 |
| 0.9.87 | 31.55 | 29.85 | 51.48 | 25.34 | 24.49 | 31.15 |
| 0.9.88 | 31.05 | 29.95 | 51.28 | 28.65 | 25.04 | 33.10 |
| 0.9.89 | 31.05 | 29.95 | 51.28 | 28.65 | Not allowed | 32.85 |

Chapter 6 controlled loadout tests:

| Chapter 6 loadout | 0.9.88 control | 0.9.89 |
|---|---:|---:|
| No firing | 28.25 | 28.25 |
| Two lasers | 25.14 | 25.14 |
| Two rocket launchers | 27.70 | 27.70 |
| Laser + rocket launcher | 27.09 | 27.09 |
| Two MGs (parent control only) | 24.99 | Not allowed |

Each loadout restores the same section-start snapshot within its ROM. Laser
triggers are held; rocket triggers pulse 3 refreshes on / 7 off, using the same
moving aim. Invulnerability and large test magazines sustain the bounded test.
The allowed loadouts measure the same on both ROMs: this changes pickup
availability, while rockets do less firing work per second. The historical MG
column retains its original fixture values; it is not filled with laser numbers.

**Steady 30 gameplay updates/sec is not yet achieved across these fixtures.**
No 30 Hz cap is imposed. Display refresh is about 60.10 Hz; gameplay must fit
within two refreshes consistently before a steady-30 target can be met.

![Measured gameplay update history](updates-history.png)

[Full data/method notes](UPDATES-HISTORY.md) · [Chapter 6 CSV](chapter6-loadouts-v0.9.89.csv) ·
[Changes](CHANGES-v0.9.89.txt) · [QA scope](QA-v0.9.89.txt) · [Checksums](SHA256SUMS.txt)

Seventeen current-ROM report groups pass, including 896 selector cases, actual
shared pickup grants and a real two-player old-MG checkpoint reload. A separate
v0.9.88 control uses the same new Chapter 6 benchmark script. The clean rebuild,
including the SPC driver from source, is byte-identical to the tested ROM.
A fresh-checkout build fix keeps SPC700 source out of the SDK's 65816 source scan.
ZIP CRC and every extracted byte are verified (1,259 files).

The ZIP preserves the complete project tree:

```text
Cryptid_Nightfall_v0.9.89/
  src/       gameplay, native renderers, sound driver (.asm/.spc)
  assets/    native art, music and grouped MG cues
  tools/     build, packaging, rule/PDF and chart generators
  qa/        matching tests, reports, historical controls and core patch
  Makefile
  README.txt
  QA.txt
  CHAPTER-RULES-v0.9.89.md
  PERFORMANCE-HISTORY-v0.9.89.md
  PERFORMANCE-TABLES-v0.9.89.pdf
  SPRITE-AND-LEVEL-GUIDE-v0.9.89.pdf
  Cryptid_Nightfall_v0.9.89.sfc
```

Back up and rename battery `.srm` to the new ROM basename. SRAM remains v9;
older-ROM savestates are incompatible. Human campaign play, Windows/Wiimote
feel and hardware testing remain outside the automated scope.

---

Previous progress build notes follow.

[Download v0.9.88 five-shot MG test ROM](https://github.com/rcl0ng/Cryptid-Nightfall/raw/refs/heads/main/Cryptid_Nightfall_v0.9.88.sfc)

[Download v0.9.88 complete project ZIP](https://github.com/rcl0ng/Cryptid-Nightfall/raw/refs/heads/main/Cryptid_Nightfall_v0.9.88.zip)

- Five independently aimed MG shots per burst; at most one queued follow-up tap.
  Holding the trigger still repeats bursts. Ammo is charged only for actual shots.
- One cancellable sound request per burst, with one-to-five-shot cues for low
  ammo and protected co-op MG audio. Ammo text updates at burst completion or
  cancellation; HP/weapon HUD updates remain independent.
- Native shot preparation, sound request handling and ammo formatting.
- Four varied pickup layouts/mixes. A loaded special blocks a replacement
  weapon reward; empty specials allow another immediately. No four-second
  cooldown, one-box quota or forced kill-drop alternation.
- Trainer weapon pickups always give rockets; health stays health.
- Retains v0.9.87 water/entry rendering, detailed water, smooth UFO beam,
  sprite/cursor protections and unchanged chapter enemy rosters.

[Chapter weapon/enemy rules and trainer exception](CHAPTER-RULES-v0.9.88.md) ·
[Enemy ID portrait reference](enemy-roster-v0.9.88.png) ·
[38-page sprite and level guide PDF](SPRITE-AND-LEVEL-GUIDE-v0.9.88.pdf)

Normal new pickups: Chapters 1–3 allow Shotgun, Machine Gun and Rocket Launcher;
Chapters 4–7 add Laser. The first three successful weapon rewards retain the
Shotgun → Machine Gun → Rocket Launcher order. Chapter 6 is flying-only.
The linked rules include every chapter roster, boss and exact weighted cycle.
The 38-page PDF contains all 18 enemy kinds, 8 boss forms, 5 weapons, live/growth/
entry/transition frames and chapter allowances. Static weapon icons and runtime
effects are labeled separately. The PDF is also included in the project ZIP.

**Steady 30 gameplay updates/sec is still not reached across all fixtures.**
Completed gameplay updates/sec, default supplied-core timing, no overclock:

| Version | Chapter 1 field | Chapter 7 field | Boss, no sustained fire | Field, co-op MG | Highway, co-op MG | Final boss, co-op MG |
|---|---:|---:|---:|---:|---:|---:|
| 0.9.8 | 9.72 | 8.71 | 10.62 | — | — | — |
| 0.9.82 | 21.94 | 20.03 | 27.95 | 19.88 | 13.97 | 25.14 |
| 0.9.85 | 30.95 | 29.75 | 52.39 | 26.79 | 22.24 | 30.55 |
| 0.9.87 | 31.55 | 29.85 | 51.48 | 25.34 | 24.49 | 31.15 |
| 0.9.88 MG5 | 31.05 | 29.95 | 51.28 | 28.65 | 25.04 | 33.10 |

![Measured gameplay update history](updates-history.png)

The v0.9.88 row includes the completed five-shot gameplay/audio work. Original
held-trigger scenarios are retained for the historical comparison. A separate
rapid-tap run measures 28.55 field, 25.24 highway and 34.56 final-boss co-op MG
updates/sec. Encounter trajectories differ between versions; unmeasured
versions/fixtures are not estimated. The display refresh is about 60.10 Hz and
is distinct from gameplay throughput. Grouped audio uses nominal four-refresh
spacing; heavy gameplay stalls may cause some audio/hit timing drift.

[Full table/data notes](UPDATES-HISTORY.md) · [PDF chart](updates-history.pdf) ·
[Changes](CHANGES-v0.9.88.txt) · [Performance](PERFORMANCE-v0.9.88.txt) ·
[QA](QA-v0.9.88.txt) · [Checksums](SHA256SUMS.txt)

Seventeen matching report groups pass, including real PCM attack counts,
co-op audio protection, burst queue/ammo/HUD behavior, pickup/chapter rules,
renderer/collision comparisons, saves, bosses/endings, water and UFO beam.
A clean rebuild is byte-identical to the tested ROM; ZIP CRC and all 1,251
extracted files are verified. Human campaign play, Windows/Wiimote feel and
hardware testing remain outside these automated checks.

Back up battery `.srm` and copy/rename it to the new ROM basename. SRAM remains
v9 with v7/v8 migration; prior-ROM savestates are incompatible.

The complete ZIP retains the established tree:

```text
Cryptid_Nightfall_v0.9.88/
  src/       gameplay, native renderers and modified sound driver source
  assets/    native assets, original music sources and grouped MG cues
  tools/     generators, build/packaging helpers and rule/chart exports
  qa/        matching tests, reports, charts and core inspection patch
  Makefile
  README.txt
  QA.txt
  CHAPTER-RULES-v0.9.88.md
  SPRITE-AND-LEVEL-GUIDE-v0.9.88.pdf
  CHANGES-v0.9.88.txt
  PERFORMANCE-HISTORY-v0.9.88.md
  Cryptid_Nightfall_v0.9.88.sfc
```

---

Previous progress build notes follow.

[Download v0.9.87 progress ROM](https://github.com/rcl0ng/Cryptid-Nightfall/raw/refs/heads/main/Cryptid_Nightfall_v0.9.87.sfc)

[Download v0.9.87 complete project ZIP](https://github.com/rcl0ng/Cryptid-Nightfall/raw/refs/heads/main/Cryptid_Nightfall_v0.9.87.zip)

- Cheaper native roadside drawing, pickup geometry, shot broad-phase checks,
  highway walking and actor dispatch, including entry/water bounds and timing.
- Six detailed water-effect frames using the existing palette and sprite count.
- Smooth UFO beam on every visible display refresh, including co-op firing.
  Only the beam's OAM records are refreshed; both crosshairs stay intact and
  its damage/timing remain unchanged. This is visual animation at ~60 Hz,
  **not 60 completed gameplay updates/sec**.
- All chapter placements retained; Chapter 6 remains flying-only.

**Steady 40/60 gameplay updates/sec remains unmet. Results are mixed.**
Measurements use default supplied-core CPU timing, no overclock:

| Version | Chapter 1 | Chapter 7 | Boss, no sustained fire | Field, co-op MG | Highway, co-op MG | Final boss, co-op MG |
|---|---:|---:|---:|---:|---:|---:|
| v0.9.8 | 9.72 | 8.71 | 10.62 | — | — | — |
| v0.9.82 | 21.94 | 20.03 | 27.95 | 19.88 | 13.97 | 25.14 |
| v0.9.85 | 30.95 | 29.75 | 52.39 | 26.79 | 22.24 | 30.55 |
| v0.9.87 | 31.55 | 29.85 | 51.48 | 25.34 | 24.49 | 31.15 |

![Measured gameplay update history](updates-history.png)

Same scenario scripts, including moving aim for sustained firing, but encounter
trajectories differ. Missing historical fixtures are not estimated. Compared
with v0.9.85, highway co-op MG improves ~10%; field co-op MG is ~5% slower in
this fixture. [Complete table/data notes](UPDATES-HISTORY.md) ·
[Performance details](PERFORMANCE-v0.9.87.txt) · [QA scope](QA-v0.9.87.txt) ·
[Checksums](SHA256SUMS.txt)

Twelve check groups pass on the exact clean-rebuilt ROM, including 2,930 native
fixtures/comparisons, 960 pixel-mask checks, all water frames/emerging species,
beam cadence under normal/co-op fire, both cursors, boss/ending continuity and
save migrations. No detected late DMA or sprite overflow in bounded tests.
ZIP CRC and every extracted byte are verified. Human campaign/difficulty,
Windows/Wiimote feel and hardware testing remain outside this automated scope.

[In-game water preview](swamp-water-v0.9.87.png) ·
[In-game UFO beam preview](UFO-beam-v0.9.87.png)

Back up and copy/rename battery `.srm` to the new ROM basename. SRAM remains v9
with v7/v8 migration; prior-ROM savestates are incompatible.

The complete ZIP preserves the established tree:

```text
Cryptid_Nightfall_v0.9.87/
  src/       gameplay and native 65816 renderers
  assets/    native art, generated water reference, editable sources
  tools/     build, art/projection generators and packaging helpers
  qa/        matching tests/reports, charts and core inspection patch
  Makefile
  README.txt
  QA.txt
  PERFORMANCE-v0.9.87.txt
  Cryptid_Nightfall_v0.9.87.sfc
```

---

Previous release notes follow.

[Download v0.9.85 progress ROM](https://github.com/rcl0ng/Cryptid-Nightfall/raw/refs/heads/main/Cryptid_Nightfall_v0.9.85.sfc)

[Download v0.9.85 complete project ZIP](https://github.com/rcl0ng/Cryptid-Nightfall/raw/refs/heads/main/Cryptid_Nightfall_v0.9.85.zip)

v0.9.85 is a measured engine optimization checkpoint. Native actor/boss drawing,
walking/visibility, sprite budgeting, projection, projectile/loot hit scans and
HUD/feedback paths reduce repeated work. It retains the v0.9.82 visual fixes.

**Steady 40/60 gameplay updates per second is not achieved.** Normal core timing,
no overclock:

| Gameplay updates/sec | v0.9.8 | v0.9.82 | v0.9.85 |
|---|---:|---:|---:|
| Chapter 1 | 9.72 | 21.94 | 30.95 |
| Chapter 7 | 8.71 | 20.03 | 29.75 |
| Chapter 7 boss, without sustained fire | 10.62 | 27.95 | 52.39 |
| Chapter 1, co-op Machine Gun | — | 19.88 | 26.79 |
| Highway, co-op Machine Gun | — | 13.97 | 22.24 |
| Final boss, co-op Machine Gun | — | 25.14 | 30.55 |

![Measured gameplay update history](updates-history.png)

Same bounded scenarios; encounter timing differs between builds. These are
completed gameplay updates, not display refresh or duplicate-image counts.
[Performance details](PERFORMANCE-v0.9.85.txt) · [QA scope](QA-v0.9.85.txt) ·
[Chart data](updates-history.csv) · [Checksums](SHA256SUMS.txt)

Clean rebuild is byte-identical to the tested ROM. Eight focused check groups
passed on this image. ZIP CRC and every extracted byte were verified.
Back up and copy/rename battery `.srm` to the new ROM basename. SRAM remains v9
with v7/v8 migration; prior-ROM savestates are incompatible.

The complete ZIP preserves the file tree:

```text
Cryptid_Nightfall_v0.9.85/
  src/       gameplay and native 65816 routines
  assets/    native art, editable sources and references
  tools/     build, art and packaging helpers
  qa/        matching tests/reports, charts and core inspection patch
  Makefile
  README.txt
  QA.txt
  PERFORMANCE-v0.9.85.txt
  Cryptid_Nightfall_v0.9.85.sfc
```

Historical note: v0.9.85 was the baseline for the v0.9.87 engine and animation work.

---

Previous release notes follow.

[Download v0.9.82 ROM](https://github.com/rcl0ng/Cryptid-Nightfall/raw/refs/heads/main/Cryptid_Nightfall_v0.9.82.sfc)

[Download v0.9.82 complete project ZIP](https://github.com/rcl0ng/Cryptid-Nightfall/raw/refs/heads/main/Cryptid_Nightfall_v0.9.82.zip)

- Fix P2's crosshair being overwritten by boss beam graphics.
- Faster displayed boss movement cycles and more frequent attacks, retaining
  readable windups and foreground target challenges.
- Fill splash/ending artwork viewports with corrected proportions; keep all
  ending dialogue within a single panel. New investigation-room GAME OVER screen.
- Native rendering, sprite-budget and input paths; cached HUD/health bars/scenery;
  FastROM execution and guarded hardware division. Sprite overflow protection stays.

**Performance improved; steady 60 gameplay updates/sec is not achieved.**
Default CPU-timing fixtures measure about 22 updates/sec in Chapter 1, 20 in
Chapter 7 and 28 in the final boss, versus about 10/9/11 in v0.9.8. Sustained
co-op Machine Gun firing measures about 20/14/25 in field/highway/final boss.
See [performance measurements and limits](PERFORMANCE-v0.9.82.txt).

Seven focused check groups passed on this exact ROM, including native cursor
pixels, all eight boss movement forms, attack/transformation continuity, all
five endings and 17 dialogue pages, saves and sustained co-op firing. No detected
late DMA or hardware sprite overflow in these bounded runs. Clean rebuild is
byte-identical; ZIP CRC and every extracted byte passed. Full human campaigns,
Windows/Wiimote feel and difficulty still need playtesting. [QA scope](QA-v0.9.82.txt).

Back up your `.srm`, then copy/rename it to match the new ROM basename.
SRAM remains v9 with existing v7/v8 migrations. Use SRAM when upgrading;
older-ROM emulator save states are incompatible.

The ZIP preserves the established project tree:

```text
Cryptid_Nightfall_v0.9.82/
  src/       C gameplay and native 65816 routines
  assets/    native art, editable sources and preserved references
  tools/     art/build/package helpers
  qa/        tests, matching reports/logs/screenshots and core debug patch
  Makefile
  BUILD-ART.txt
  QA.txt
  PERFORMANCE-v0.9.82.txt
  Cryptid_Nightfall_v0.9.82.sfc
```

---

Previous release notes follow.

[Download v0.9.8 ROM](https://github.com/rcl0ng/Cryptid-Nightfall/raw/refs/heads/main/Cryptid_Nightfall_v0.9.8.sfc)

[Download v0.9.8 complete project ZIP](https://github.com/rcl0ng/Cryptid-Nightfall/raw/refs/heads/main/Cryptid_Nightfall_v0.9.8.zip)

- Six distinct walking/flying frames with actual displayed holds, slower travel,
  and a complete movement cycle before the first attack.
- Boss casting, lunge and recovery bridges; approved claw-free sand-crab poses
  with mouth-fired projectiles. Foreground 5 HP targets shield the boss body.
- Target deadlines include pistol misses/reloads. Chapters 1-2 limit overlapping
  attackers; later chapters increase pressure. Co-op retains 75% target time.
- Confined shrinking smoke and stationary boss remnants until trigger. Vesper
  collapses into the exact start of his pulsing Vesperoth transformation.
- Highway edge/horizon entries, a higher smoothly arriving UFO, detailed central
  beam, and longer Damaged feedback. Matching CBI HUD shield minis.
- Full HP checkpoint retries, correct replay Next Chapter, campaign pickup order
  with Shotgun before Rocket Launcher, full weapon label and 10% shorter pickups.

Focused native animation/combat/pacing/save checks passed. The timing model is
not a campaign win-rate estimate; difficulty still needs human playtesting.
Full campaigns and older unreported bugs were not swept again. ZIP CRC and
all extracted bytes passed, and report hashes match the uploaded ROM.

Back up your `.srm`, then copy/rename it to match the new ROM basename.
Battery-save formats v7/v8 migrate to v9; use SRAM when upgrading instead of an
older ROM emulator save state. Source, art tools, balance table and QA evidence
are included in the established project folder structure.

---

Previous release notes follow.

[Download v0.9.7 ROM](https://github.com/rcl0ng/Cryptid-Nightfall/raw/refs/heads/main/Cryptid_Nightfall_v0.9.7.sfc)

[Download v0.9.7 project ZIP](https://github.com/rcl0ng/Cryptid-Nightfall/raw/refs/heads/main/Cryptid_Nightfall_v0.9.7.zip)

Reconstructed from v0.9.63 after the earlier build environment became unavailable.
This is a new build with recreated code/art, not a byte-identical recovery.

- Stronger walking/flying animation with displayed pose holds; larger CBI badges,
  white empty slots, gray boss smoke, foreground charging and consistent crab poses.
- Two-hit boss targets: two early, three later. Co-op has 75% of solo time;
  failed challenges cost 25% maximum HP. The UFO's lunge slot uses a sweeping beam.
- Boss-entry campaign saves, separate replay retries, trigger-to-join, tougher
  overlapping attacks, fewer supplies and conditional last-chance boss healing.
- Five distinct ending screens and 17 original dialogue pages, consistent panels,
  early reveal and a one-second release/press cooldown. Earlier highway stop.

All four focused check groups passed on this ROM. ZIP CRC and extracted bytes
were verified. Full campaigns and old unreported issues were not rerun; balance
and Windows/Wiimote hardware need playtesting. See QA.txt inside the ZIP.
Back up your .srm and rename a copy to the ROM basename. v7 SRAM migrates to v8;
older ROM emulator save states are incompatible. The ZIP retains the project
folder layout and includes source, native/editable assets, tools and QA evidence.

---

Earlier release notes follow.

[Download v0.9.63 ZIP](https://raw.githubusercontent.com/rcl0ng/Cryptid-Nightfall/8cc70cff1eedb7f234a7ccb5d04f459ac110f8c3/Cryptid_Nightfall_v0.9.63.zip)

- Boss casting poses appear before fireballs/rings launch; projectiles draw in
  front. All boss combat phases accept body damage, with much larger HP pools.
- Pickups use the exact accepted HUD weapon art and colors. Compact mechanical
  fire, clustered red/green organic splats and detailed foamy water-entry waves.
- Pale cyan saucer rings, a higher UFO boss, localized32px rocket splash/blast,
  and restored rocket effects/pause text on the Chapter6 highway.
- No armed guards/sentries in Chapter4. Remove laser traveling-ball trails and
  extend the existing dark top-HUD backing across all three adjacent lines.
- Modestly fewer health supplies: one fewer ordinary healing box per chapter,
  at most one boss healing drop per form, existing healing amounts retained.

The ZIP includes the4MiB SNES ROM, source, native/editable assets, tools and
focused QA evidence in the established project folder structure.

Focused native-core checks passed for this release's reported issues: exact
pickup pixels/colors and collection, compact splash/effects, highway pause and
rendering, boss HP/damage, and actual displayed casting poses before launch.
The second Vesper form is included in the casting/HP/damage checks. No late DMA
or sprite overflow in these runs. Full campaigns and older, unreported issues
were not rerun. Windows/Wiimote hardware and difficulty balance need playtesting.
ZIP CRC and every extracted file were verified; report hashes match the ROM.

Back up your `.srm`, then copy/rename it to match the new ROM basename.
The v7 battery-save format is unchanged. Upgrade with SRAM rather than an older
ROM's emulator save state.

---

Earlier release notes follow.

## v0.9.62

[Download v0.9.62 ZIP](https://raw.githubusercontent.com/rcl0ng/Cryptid-Nightfall/6b9a95bc74c7ab2afe994dfc7e7014ad711a71c8/Cryptid_Nightfall_v0.9.62.zip)

- Fixes graphics starvation during firing, including enemies frozen and immune
  while waiting for lunge art. The visible normal sprite stays shootable.
- Fair actor uploads, articulated walking/flying cycles, visible movement before
  first attacks and projectile origins tied to the displayed attacker.
- Mechanical fire bursts; red/green organic droplets spray from the death center
  and use rotated frames to follow upward, outward and downward arcs.
- Rockets make an expanding fire impact and damage nearby enemies around the aim
  point: 56px splash radius, 6 direct damage and 4 splash. Boss direct damage stays6.
- Restores Chapter1's exact darker v0.9.5 music track. Other chapter themes remain.

The ZIP includes the ROM, source, assets, native sprite tools and focused QA
reports, retaining the project folder structure. The release checks passed:
sustained two-player firing, pending-lunge damage, visible attack origins, rocket
splash/impact, material effects and matching sprite masks/bounds. ZIP CRC and all
extracted bytes passed. Full campaigns and older unreported bugs were not rerun.
Testing uses the Linux Snes9x IR Gun debug core; hardware audio reports remain
unconfirmed. See the included QA.txt for scope and exact ROM hash.

Back up your `.srm`, then copy/rename it to match the new ROM basename.
The v7 battery-save format is unchanged. Upgrade with SRAM rather than an older
ROM's emulator save state.

---

Previous release notes:

[Download v0.9.6 ZIP](https://raw.githubusercontent.com/rcl0ng/Cryptid-Nightfall/49a86584cdef2cab15908ca68c0c870c06444c69/Cryptid_Nightfall_v0.9.6.zip)

- Seven chapter-specific music arrangements, a sci-fi highway theme and original
  high-energy industrial final-boss music.
- Smooth anatomical Vesper transformation with sixteen poses and a pulsing
  sequence; clearer boss movement, casting, counters and longer death sequences.
- Foreground projectiles, lunges, detached parts and drops; restored sand-crab
  attack poses, both-hand Vesper casting and broader UFO damage windows.
- Detailed wider weapon icons, C credit coin/count, independent badge slots and
  exactly three adjacent center HUD rows: level, credits, badges. Clears stale CONT?.
- More detailed highway-only drones, wing-only moths, shoulder trees and sparse
  highway signs, all moving with the road. The Strange Saucer crashes into a
  persistent mangled sideways wreck in front of the detailed base entrance.
- Timed pulsing badges, a shared supply budget split between boxes and enemy
  drops, faster encounter pacing and difficulty-specific health recovery.

The ZIP includes the 4 MiB SNES ROM, source, native assets, editable references,
sprite/music tools, documentation and QA evidence, retaining the project folder
layout used in v0.8.6. Extract before loading the ROM. Existing IR Gun controls,
Machine Gun tap bursts/held rapid fire, five endings and GAME OVER flow remain.

Release gameplay checks cover the HUD, foreground rendering, morph/final fights,
UFO crash/entrance and field/highway drops. Solo/co-op full campaigns passed on
an earlier candidate; they were not repeated after the final graphics changes.
The final build differs from the tested gameplay image only in its displayed
version label and header checksums, verified byte-for-byte. Original hashes and
validation limits are documented in QA.txt. ZIP CRC and extracted bytes passed.
Testing uses the Linux Snes9x IR Gun core; Windows/Wiimote hardware still needs
playtesting. Intermittent hardware audio freeze/extra laser reports are unconfirmed.

Back up your battery save (`.srm`), then copy/rename it to match the new ROM
basename. Existing v7 progress, scores and checkpoints carry over unchanged.
Use SRAM to upgrade rather than an older ROM's emulator save state.

[Previous v0.9.5 ZIP](https://raw.githubusercontent.com/rcl0ng/Cryptid-Nightfall/a6285aa005ffc7e43007a3b474d969ee7709d8c2/Cryptid_Nightfall_v0.9.5.zip)

[Previous v0.9.2 ZIP](https://raw.githubusercontent.com/rcl0ng/Cryptid-Nightfall/6a7f3e886e125e2e3faf0ce335d8883d34953662/Cryptid_Nightfall_v0.9.2.zip)

[Previous v0.9.1 ZIP](https://raw.githubusercontent.com/rcl0ng/Cryptid-Nightfall/c0be4ca16c53372e05369835ed12fcb03a3a2e05/Cryptid_Nightfall_v0.9.1.zip)

[Previous v0.9.0 ZIP](https://github.com/rcl0ng/Cryptid-Nightfall/raw/refs/heads/main/Cryptid_Nightfall_v0.9.0.zip)

ZIP checksums: [SHA256SUMS.txt](SHA256SUMS.txt).

</details>

</details>

</details>

</details>

</details>
