# Cryptid Nightfall Plus — v0.2 test candidate

A complete seven-chapter native PC/libretro remake of Cryptid Nightfall, with painted horror artwork, 1920×1080 output, richer stereo music and independent hybrid Wiimote aiming for two players.

**[Download the v0.2 RetroBat Windows x64 package](Cryptid_Nightfall_Plus_v0.2_RetroBat_Windows_x64.zip)** · [SHA256 checksum](Cryptid_Nightfall_Plus_v0.2_RetroBat_Windows_x64.zip.sha256)

[Complete illustrated guide — PDF](plus/docs/PLUS-GUIDE.pdf) · [Updated Chapter 7 sprite guide — PDF](plus/docs/CHAPTER7-ENEMY-SPRITE-GUIDE-v0.2.pdf) · [Changes](plus/docs/CHANGELOG-v0.2.md) · [Verification and timings](plus/docs/VERIFICATION.md)

v0.2 corrects guard identity and the baseball slide, offscreen entry, backwards movement, water emergence, lunges and boss target placement. It restores OG weapon sounds and SNES-referenced chapter scenes, including the Chapter 6 hidden entrance. Badge 3 now appears in a half-HP boss crate before its three-target challenge; Chapter 7 uses Vesperoth. Health variants restore one-third or one-half HP to both living agents. Saucer rings form a tighter group, and new case names start at a random suggestion without an x/50 counter.

**616 gameplay/UI checks and 64 distribution checks passed.** Linux CPU means ranged from 2.91–5.60 ms per update; the simulation targets 60 Hz. See the timing report for outliers and measurement limits.

The Windows x64 core is cross-built. Automated Linux scenarios and package checks are described in the verification report; Windows/RetroBat, physical Lichtknarre/vJoy Wiimotes over VirtualHere, and a human campaign playthrough remain to be verified. Copy the package's RetroBat folder contents into your existing RetroBat installation and retain your saves.

- [Plus source and build instructions](plus/README.md)
- [Progress report](plus/docs/PROGRESS.md)
- [Original chapter weapon/enemy allowances and Plus overrides](plus/docs/BASELINE-RULES.md)
- [Original scene IDs and source hashes](plus/docs/SCENE-MAP-v0.2.json)
- [HD artwork sources](plus/assets/source)
- [Previous v0.1b package](Cryptid_Nightfall_Plus_v0.1b_RetroBat_Windows_x64.zip)
- [Previous v0.1a package](Cryptid_Nightfall_Plus_v0.1a_RetroBat_Windows_x64.zip)
- [Earlier v0.0.1a1 package](Cryptid_Nightfall_Plus_v0.0.1a1_RetroBat_Windows_x64.zip)

The original SNES edition remains on [`main`](https://github.com/rcl0ng/Cryptid-Nightfall/tree/main). Plus retains its campaign, HUD arrangement, five endings, chapter rosters, five-shot MG behavior and Vesper/Vesperoth sequence.

![Original-composition title remaster](plus/assets/source/title.png)
