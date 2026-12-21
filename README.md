# Cryptid: Nightfall

**Latest Plus build: v0.4 — steady movement animation, enemy weapon/health drops, live boss badges during sweeps and a rebuilt secret entrance.**

[Download Plus v0.4 for RetroBat / Windows x64](https://github.com/rcl0ng/Cryptid-Nightfall/blob/plus/Cryptid_Nightfall_Plus_v0.4_RetroBat_Windows_x64.zip) ·
[SHA256 checksum](https://github.com/rcl0ng/Cryptid-Nightfall/blob/plus/Cryptid_Nightfall_Plus_v0.4_RetroBat_Windows_x64.zip.sha256) ·
[Plus source and build notes](https://github.com/rcl0ng/Cryptid-Nightfall/tree/plus)

Cryptid Nightfall Plus is the native 1920×1080 PC/libretro remake, with painted horror artwork, richer stereo music and independent hybrid aiming for two players. Plus development and downloads are on the **`plus` branch**; the original SNES edition is on **`main`**. Their version numbers are separate.

v0.4 adds time-based walking/recovery, calm boss intros and target breathing, faster enemy attacks and progressive boss endurance across all modes. Weapons and conditional quarter/third/half healing drop from enemies under the original chapter allowances. Boss badge crates and targets stay usable during both challenges and sweeps. The UFO/road renderer is optimized and the secret entrance approaches from the road crest. The opening/title/core version is 0.4; creator credit is RC Long.

Plus v0.4 passed **1,114 gameplay/UI checks and 71 package checks** on Linux, with 150 rendered-frame parity checks and three entrance import checks. A controlled full UFO sweep used about **10.5% less CPU time** than v0.3 on the test host. The Windows x64 DLL is cross-built; Windows/RetroBat, physical Wiimotes and a human campaign playthrough still need creator testing. Both PDFs and detailed test/timing reports are included in the 97.4 MiB package.

[Plus illustrated guide](https://github.com/rcl0ng/Cryptid-Nightfall/blob/plus/plus/docs/PLUS-GUIDE.pdf) ·
[Chapter 7 sprite guide](https://github.com/rcl0ng/Cryptid-Nightfall/blob/plus/plus/docs/CHAPTER7-ENEMY-SPRITE-GUIDE-v0.4.pdf) ·
[Plus changes](https://github.com/rcl0ng/Cryptid-Nightfall/blob/plus/plus/docs/CHANGELOG-v0.4.md) ·
[Verification and timings](https://github.com/rcl0ng/Cryptid-Nightfall/blob/plus/plus/docs/VERIFICATION.md)

[Older builds and archive index](archive/README.md) · [Current SNES documentation](docs/README.md) · [Screenshots and charts](media/README.md)

## Original SNES edition

**Latest SNES build: v1.0.3 — approved dark badges, lightgun initials, shot accuracy and modest difficulty progression.**

[Download ROM](Cryptid_Nightfall_v1.0.3.sfc?raw=true) ·
[Download complete source/assets ZIP](Cryptid_Nightfall_v1.0.3.zip?raw=true) ·
[Previous v1.0.2 ROM](archive/v1.0.2/Cryptid_Nightfall_v1.0.2.sfc?raw=true)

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

[Previous/current comparison PDF](docs/PERFORMANCE-COMPARISON-v1.0.3.pdf) ·
[Comparison table](docs/PERFORMANCE-COMPARISON-v1.0.3.md) ·
[Full v0.9.8–current history/chart PDF](docs/PERFORMANCE-TABLES-v1.0.3.pdf) ·
[Normal/Light/Compatible/Max PDF](docs/OVERCLOCK-BENCHMARKS-v1.0.3.pdf) ·
[Benchmark CSV](docs/overclock-benchmarks-v1.0.3.csv)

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

[Changes](docs/CHANGES-v1.0.3.txt) · [QA scope](docs/QA-v1.0.3.txt) ·
[111-page native sprites/animations/weapons/HP/points guide](docs/SPRITE-AND-LEVEL-GUIDE-v1.0.3.pdf) ·
[Weapon/enemy chapter rules](docs/CHAPTER-RULES-v1.0.3.md)

![Native approved badge variants](media/v1.0.3/badge-native-v1.0.3.png)

**Back up your `.srm`**, then copy/rename it to `Cryptid_Nightfall_v1.0.3.srm`.
The original format 10 campaign prefix remains compatible with v1.0.2. Initials
and accuracy use an independent extension at SRAM byte 512. Keep separate
per-version battery saves. Earlier-ROM savestates are incompatible; use battery
saves and checkpoints between versions.

Repository layout:

```text
README.md
Cryptid_Nightfall_v1.0.3.sfc
Cryptid_Nightfall_v1.0.3.zip
SHA256SUMS.txt
docs/       Current SNES guides, chapter rules, QA and performance reports
media/      Screenshots, charts and artwork previews grouped by version
archive/    Older builds and matching documents grouped by version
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
[Checksums](SHA256SUMS.txt) · [Package verification](docs/PACKAGE-v1.0.3.json) ·
[Clean rebuild input manifest](docs/REBUILD-v1.0.3.json)

[All older builds](archive/README.md) · [Archived release notes](archive/RELEASE-NOTES.md)
