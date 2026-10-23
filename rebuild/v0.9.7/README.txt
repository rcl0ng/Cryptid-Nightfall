CRYPTID: NIGHTFALL v0.9.63

SNES lightgun game by Ron Long, developed with Codex and PVSnesLib.
Extract and open Cryptid_Nightfall_v0.9.63.sfc in your existing Snes9x IR Gun
setup. Controls and v7 battery-save format are unchanged. Back up your .srm,
then copy/rename it to match the new ROM basename. Upgrade using SRAM rather
than an older ROM's emulator save state.

Weapon pickups now use the actual HUD gun sprites and colors. Death effects
are compact: coherent mechanical fire and small red/green organic droplets.
Water entries use foamy waves; sonic rings are pale cyan. Rocket splash and
its visible blast are localized to a32px damage radius. Chapter6 displays
rocket effects and pause text, and its boss flies higher.

Boss bodies take damage throughout combat, with substantially larger HP pools.
Casting attacks wait for the casting pose to appear on screen before launching;
projectiles draw ahead of the boss. Chapter4 excludes armed guards/sentries.
The top HUD backing covers all three adjacent rows. Laser ball trails are gone.
Health supplies are modestly reduced: one fewer ordinary healing box per chapter
and at most one healing drop per boss form. Healing amounts are unchanged.

Source, native/editable assets, tools and focused QA evidence are included.
See CHANGES-v0.9.63.txt, BUILD-ART.txt and QA.txt. Historical art/tool references
are preserved as source history, not extra release-validation claims.
