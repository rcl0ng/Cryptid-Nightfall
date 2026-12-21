# Cryptid Nightfall Plus v0.4

This candidate addresses the v0.3 playtest reports of sliding movement, frantic intro bosses, excessive healing and weapons in crates, and the slow UFO sweep.

- Replaced distance-linked walking with a steady time clock and explicit recovery into locomotion. All 18 enemy kinds use the actual base/in-between art while moving. Kept the werewolf facing correction and armed guard baseball slide.
- Increased ground movement 35%, shortened first-attack waits and replaced inherited SNES viewport gates with full rendered visibility. Chapter-scaled quotas and attack pressure ramp across every difficulty; later bosses have more endurance. Small saucers have 2/3/4 HP by mode.
- Slowed boss intro dialogue animation to 10 updates per key. Boss targets have visible torso breathing while feet and aiming geometry stay fixed. Combat walking remains animated; casts/recovery stay planted.
- Moved weapon rewards and conditional healing to enemy kills. Preserved weapon/chapter allowances, trainer rockets, loaded-special suppression and one pending weapon. Added quarter healing to third/half variants; healing is limited to low HP, two per stage and a cooldown. None in Chapters 1–2.
- Reduced ordinary crates to one early score cache; staggered six barrels through stage progress. Final field approaches remain crate-free.
- Made boss badge crates and their three targets usable immediately during target challenges **and sweeps**, including UFO. Kept collection independent of boss targets and preserved the Vesperoth placement.
- Replaced repeated UFO-beam blends with non-overlapping bands, reused exact shaded road strips per row, and separated door clipping from the common sprite path; kept visible lane crossing as the damage gate and kept compact triple-ring volleys distinct.
- Rebuilt the secret-entrance facade and continuous crest-to-arrival projection. It tracks road width, stops above the HUD, slides the doors open and retains the crashed UFO/smoke foreground.
- Updated opening/title version, marker, DLL, package and guides to v0.4; creator remains RC Long.

Original chapter rosters, story/ending references, MG bursts, reload shortcuts, original SFX, saved credits, continues and case files are retained. See BASELINE-RULES.md for precise rules and VERIFICATION.md for checks, CPU measurements and platform limits.
