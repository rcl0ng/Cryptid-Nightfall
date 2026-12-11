# Cryptid Nightfall Plus v0.3 progress

The complete campaign test candidate includes the approved v0.3 motion, boss endurance and pacing changes. See CHANGELOG-v0.3.md for details. The original SNES main branch remains unchanged.

## Completed

- Corrected Enemy 04 mixed-facing cells in both art banks; native ground strides follow distance. Approved guard baseball slide retained.
- Calmer boss walking, planted cast/recovery/target poses, readable pose holds and smooth vertical sweep returns.
- Target breathing with fixed feet and aiming geometry; UFO emitter pulse and hover.
- Distinct compact three-ring volley and charged lateral beam. All rings remain independently shootable; sweep damage follows the visible pass over player lanes.
- Persistent half-HP Badge 3 crate. Opening during a boss challenge queues the three-target countdown; Chapter 7 uses Vesperoth.
- Progressively higher boss HP (+25–75% by chapter) on all modes and player counts. Target rewards use the earlier HP base. Easy Chapters 1–3, medium Chapter 4, rising encounter and attack pressure through Chapters 5–7.
- Shared v0.3 title/core/package version and exact RC Long credit.
- All 900 unique automated gameplay/UI checks passed. Moving animation audit: 15 scenarios, 15,220 frames, with focused final return-path checks for every boss form.
- Windows x64 release DLL cross-built without fixture exports. Updated full guide: 49 pages; Chapter 7 sprite guide: 9 pages. Representative PDF pages and native title/credit/attack captures inspected.
- Fourteen CPU timing scenarios complete: means 2.58–6.05 ms/update, all p95 values below 16.67 ms. Full table and measurement limits are in VERIFICATION.md.

## Distribution checks

The package checks its actual texture set across fourteen field sections, eight boss forms and every chapter conversation, plus Windows DLL exports/imports, manifest, XML, launcher, notices, version, SHA256 and ZIP integrity. Final package results are recorded in qa/distribution-v03.json after assembly.

## Creator playtest

Windows/RetroBat runtime, physical Lichtknarre/vJoy Wiimotes over VirtualHere, audio/presentation pacing on the target PC and a human campaign playthrough remain to be tested. Automated scenarios shorten encounters and cannot replace that playthrough. Preserve the named-case save directory when updating; development savestates can become incompatible.
