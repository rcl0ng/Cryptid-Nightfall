# Cryptid: Nightfall

[Download v0.9.5 ZIP](https://raw.githubusercontent.com/rcl0ng/Cryptid-Nightfall/a6285aa005ffc7e43007a3b474d969ee7709d8c2/Cryptid_Nightfall_v0.9.5.zip)

v0.9.5 adds compact bottom-corner weapon/ammo HUDs, a tighter top HUD,
centered solo feedback, faster reloads and a loaded pistol after special depletion.

- Highway enemies follow stable flight paths. Moths have a dedicated wing-only
  design; saucer drones and the UFO fire three expanding, individually destructible
  sonic rings. Green road signs and trees lead to a wooded base approach.
- The UFO crashes toward the horizon, revealing the base. Road motion stops at
  the entrance before the defeat prompt. Its HP bar stays in the visible sky.
- Bosses have consistent sand-crab art, pale hit highlights, shorter casting
  warnings, spinning blue charges, two-hit fireballs and stronger attack patterns.
  Boss pickups use sprites without moving background repairs.
- Vesper's first defeat is a fake-out. A fresh trigger starts dialogue and a
  thirteen-step pulsing transformation into Vesperoth, the Hollow Ascendant,
  followed by a full second fight.
- Five original dry-humor endings share a consistent black dialogue band.
  Best and Trainer have separate splash illustrations; Trainer is the meta-humor route.
- Team defeat shows a GAME OVER sprite and short sting. After two seconds,
  Press Reload to Continue appears. A fresh reload opens the retry menu;
  held reload cannot skip the cooldown, and a surviving co-op partner keeps playing.

The ZIP includes the 4 MiB SNES ROM, source, native assets, editable references,
sprite tools, documentation and matching QA evidence, in the same project folder
layout as v0.8.6. Extract it before loading the ROM. The existing IR Gun core and
Machine Gun tap-burst/held-rapid-fire behavior are retained.

Full solo/co-op campaigns, all 21 badges, both final forms, the old 4-2 regression,
4,000-frame UFO stress test, ending pages, weapon guards, boss-drop background
checks, save import, art rebuild, byte-identical clean build and archive validation
passed. Final runs recorded no late graphics uploads or hardware sprite overflow.
Testing uses the Linux Snes9x IR Gun core; Windows/Wiimote hardware needs playtesting.

The extra laser sound was not reproduced as an extra accepted firing event.
Audio queues are more tightly bounded, and both-player empty/depletion tests pass.
The hardware laser report and original intermittent audio freeze remain unconfirmed.

Back up your battery save (`.srm`), then copy/rename it to match the new ROM
basename. Existing v7 progress, scores and checkpoints carry over unchanged.
Use SRAM to upgrade rather than an older ROM's emulator save state.

[Previous v0.9.2 ZIP](https://raw.githubusercontent.com/rcl0ng/Cryptid-Nightfall/6a7f3e886e125e2e3faf0ce335d8883d34953662/Cryptid_Nightfall_v0.9.2.zip)

[Previous v0.9.1 ZIP](https://raw.githubusercontent.com/rcl0ng/Cryptid-Nightfall/c0be4ca16c53372e05369835ed12fcb03a3a2e05/Cryptid_Nightfall_v0.9.1.zip)

[Previous v0.9.0 ZIP](https://github.com/rcl0ng/Cryptid-Nightfall/raw/refs/heads/main/Cryptid_Nightfall_v0.9.0.zip)

ZIP checksums: [SHA256SUMS.txt](SHA256SUMS.txt).
