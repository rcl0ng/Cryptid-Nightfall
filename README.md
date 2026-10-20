# Cryptid: Nightfall

[Download v0.9.1 ZIP](https://raw.githubusercontent.com/rcl0ng/Cryptid-Nightfall/c0be4ca16c53372e05369835ed12fcb03a3a2e05/Cryptid_Nightfall_v0.9.1.zip)

v0.9.1 fixes the Chapter 4-2 offscreen-enemy stall and orphaned health bars,
adds the new title art and clearer boss casting/lunge poses, spells Machine Gun
in the HUD, and distinguishes chapter and running scores for solo and co-op.
Co-op results show each player's chapter score, each player's running score,
the combined chapter score, and the combined running game score.

The ZIP contains the SNES ROM, source, native assets, editable sprite references,
tools, documentation, and matching QA evidence in the same project folder layout
as v0.8.6. Extract it before loading the ROM.

Complete seven-chapter solo/co-op campaigns, the supplied 4-2 encounter
regression, score persistence, boss damage checks and ZIP validation passed.
Tests use the Linux Snes9x IR Gun core; Windows/Wiimote hardware needs playtesting.
The original intermittent audio freeze remains unconfirmed and is not claimed fixed.

Back up your battery save (`.srm`) before upgrading. Rename/copy it to match the
new ROM basename in your emulator's save folder. Progress migrates; older saves
have no cumulative score history, so new totals start at the continued checkpoint.
Use SRAM to upgrade, not an emulator save state from an older ROM build.

[Previous v0.9.0 ZIP](https://github.com/rcl0ng/Cryptid-Nightfall/raw/refs/heads/main/Cryptid_Nightfall_v0.9.0.zip)

ZIP SHA-256 checksums are recorded in [SHA256SUMS.txt](SHA256SUMS.txt).
