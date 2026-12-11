# Cryptid Nightfall Plus — v0.3 test candidate

A complete seven-chapter native PC/libretro remake with painted horror artwork, 1920×1080 output, richer stereo music and independent hybrid aiming for two players.

**[Download the v0.3 RetroBat Windows x64 package](Cryptid_Nightfall_Plus_v0.3_RetroBat_Windows_x64.zip)** · [SHA256 checksum](Cryptid_Nightfall_Plus_v0.3_RetroBat_Windows_x64.zip.sha256)

[Complete illustrated guide](plus/docs/PLUS-GUIDE.pdf) · [Chapter 7 sprite guide](plus/docs/CHAPTER7-ENEMY-SPRITE-GUIDE-v0.3.pdf) · [v0.3 changes](plus/docs/CHANGELOG-v0.3.md) · [Verification and timings](plus/docs/VERIFICATION.md)

v0.3 corrects Enemy 04's mixed-facing walk cycle, ties ground strides to distance and plants bosses during casts/recovery. Boss targets have subtle breathing. The UFO's charged lateral beam is distinct from its compact triple-ring volley, and sweep damage follows the visible beam crossing each player lane. The boss badge crate remains visible and can queue its three-target challenge. Boss HP increases progressively by chapter, with target rewards based on the prior HP scale. Chapters 1–3 are easier, Chapter 4 is medium and pressure rises through Chapters 5–7 across Rookie, Agent and Veteran. The shared title/core/package version is 0.3; creator credit is RC Long.

The Windows x64 DLL is cross-built. **900 gameplay/UI checks and 64 package checks passed.** Fourteen Linux CPU samples averaged 2.58–6.05 ms/update at a fixed 60 Hz simulation; these measurements do not measure Windows presentation FPS. Moving captures and detailed results are documented in the verification report. Windows/RetroBat, physical Lichtknarre/vJoy Wiimotes over VirtualHere and a human campaign playthrough still need creator testing. Preserve the named-case save directory when updating.

- [Plus source and build instructions](plus/README.md)
- [Progress report](plus/docs/PROGRESS.md)
- [Chapter weapon/enemy allowances and current overrides](plus/docs/BASELINE-RULES.md)
- [Original scene IDs and source hashes](plus/docs/SCENE-MAP-v0.2.json)
- [Previous v0.2 package](Cryptid_Nightfall_Plus_v0.2_RetroBat_Windows_x64.zip)
- [Previous v0.1b package](Cryptid_Nightfall_Plus_v0.1b_RetroBat_Windows_x64.zip)

Original weapon/player/enemy sounds, health rules, saved credits, continue behavior, original rosters, five endings and Vesper/Vesperoth progression remain. The SNES edition stays on [`main`](https://github.com/rcl0ng/Cryptid-Nightfall/tree/main).

![Original-composition title remaster](plus/assets/source/title.png)
