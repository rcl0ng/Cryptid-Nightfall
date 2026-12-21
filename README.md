# Cryptid Nightfall Plus — v0.4 test candidate

A complete seven-chapter native PC/libretro remake with painted horror artwork, 1920×1080 output, richer stereo music and independent hybrid aiming for two players.

**[Download the v0.4 RetroBat Windows x64 package](Cryptid_Nightfall_Plus_v0.4_RetroBat_Windows_x64.zip)** · [SHA256 checksum](Cryptid_Nightfall_Plus_v0.4_RetroBat_Windows_x64.zip.sha256)

[Complete illustrated guide](plus/docs/PLUS-GUIDE.pdf) · [Chapter 7 sprite guide](plus/docs/CHAPTER7-ENEMY-SPRITE-GUIDE-v0.4.pdf) · [v0.4 changes](plus/docs/CHANGELOG-v0.4.md) · [Verification and timings](plus/docs/VERIFICATION.md)

v0.4 replaces distance-linked walking with a steady animation clock, resumes movement after attacks, calms boss intro animation and adds visible target breathing. Ground enemies move faster and begin attacks sooner once fully visible; quotas and boss endurance rise through the later chapters on every mode. Weapons and low-HP healing now come from enemy kills, with quarter/third/half healing and original chapter restrictions. The half-HP boss badge can open and be collected during targets **and sweeps**. The UFO beam has a cheaper compositor, and a new entrance facade emerges over the road crest and approaches at road scale. Title, core and package share 0.4; creator credit is RC Long.

The Windows x64 DLL is cross-built. **1,114 gameplay/UI checks and 71 package checks passed.** Continuous diagnostic captures and Linux CPU measurements are documented in the [verification report](plus/docs/VERIFICATION.md). **Windows/RetroBat, physical Lichtknarre/vJoy Wiimotes over VirtualHere and a human campaign playthrough still need creator testing.** Preserve the named-case save directory when updating.

- [Plus source and build instructions](plus/README.md)
- [Progress report](plus/docs/PROGRESS.md)
- [Chapter weapon/enemy allowances and current overrides](plus/docs/BASELINE-RULES.md)
- [Original scene IDs and source hashes](plus/docs/SCENE-MAP-v0.2.json)
- [Previous v0.3 package](Cryptid_Nightfall_Plus_v0.3_RetroBat_Windows_x64.zip)
- [Previous v0.2 package](Cryptid_Nightfall_Plus_v0.2_RetroBat_Windows_x64.zip)
- [Previous v0.1b package](Cryptid_Nightfall_Plus_v0.1b_RetroBat_Windows_x64.zip)

Original weapon/player/enemy sounds, shared healing, saved credits, continue behavior, original rosters, five endings and Vesper/Vesperoth progression remain. The SNES edition stays on [`main`](https://github.com/rcl0ng/Cryptid-Nightfall/tree/main).

![Original-composition title remaster](plus/assets/source/title.png)
