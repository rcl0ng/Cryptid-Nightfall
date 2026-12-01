# Cryptid Nightfall Plus — v0.1b test candidate

A complete seven-chapter native PC/libretro remake of Cryptid Nightfall, using painted horror artwork, 1920×1080 output, richer stereo music, and independent hybrid Wiimote aiming for two players.

**[Download the v0.1b RetroBat Windows x64 package](Cryptid_Nightfall_Plus_v0.1b_RetroBat_Windows_x64.zip)**

[SHA256 checksum](Cryptid_Nightfall_Plus_v0.1b_RetroBat_Windows_x64.zip.sha256)

[Chapter 7 enemy sprite review — PDF](plus/docs/CHAPTER7-ENEMY-SPRITE-GUIDE-v0.1b.pdf) — numbered current-build frames, facing references and guard slide; the incorrect guard in-between sheet is marked.

[Previous v0.1a candidate](Cryptid_Nightfall_Plus_v0.1a_RetroBat_Windows_x64.zip) · [Earlier v0.0.1a1 candidate](Cryptid_Nightfall_Plus_v0.0.1a1_RetroBat_Windows_x64.zip) · [Earlier WIP snapshot](Cryptid_Nightfall_Plus_v0.0.1a1_RetroBat_Windows_x64_WIP.zip) · [Illustrated guide](plus/docs/PLUS-GUIDE.pdf) · [Verification and timings](plus/docs/VERIFICATION.md)

The complete campaign is included. Automated Linux scenarios passed; Windows/RetroBat runtime, physical Wiimotes/VirtualHere and a human campaign playthrough remain to be verified. Read the included installation notes and verification report. The original SNES edition remains on [`main`](https://github.com/rcl0ng/Cryptid-Nightfall/tree/main).

- [Plus source and build instructions](plus/README.md)
- [Current progress and remaining release checks](plus/docs/PROGRESS.md)
- [Original chapter weapon and enemy rules](plus/docs/BASELINE-RULES.md)
- [HD artwork sources](plus/assets/source)

![Original-composition title remaster](plus/assets/source/title.png)

The remake retains the original campaign, HUD arrangement, five endings, enemy and weapon rosters, five-shot MG behavior, guard slide, and Vesper/Vesperoth sequence. New work includes badge crates and perimeter targets, scrolling named save files, a persistent leaderboard, a highway entrance approach, and a low-damage desperation sweep at roughly 20% boss HP.

v0.1b adds the OG-inspired comic DAMAGED graphic and a compact, single credit-loss notice. Reload unlocks after one second and needs a fresh press; held buttons cannot bypass it.

The v0.1a update corrects boss motion and animation scaling, restores original damage effects, revises menus for D-pad navigation, adds named-case suggestions and trigger-only post-boss statistics, and reduces highway CPU work. v0.1b passes 404 automated gameplay/UI checks and 40 distribution checks. The v0.1a baseline highway stage CPU mean is 6.02 ms, compared with 13.60 ms in a1; these are Linux CPU measurements, not Windows presentation FPS.
