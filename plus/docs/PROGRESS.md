# Cryptid Nightfall Plus v0.1b progress

v0.1b is a focused feedback hotfix for the complete seven-chapter Plus campaign. It adds an OG-inspired comic damage graphic, removes duplicate legacy credit-loss text, tightens the message margins, and requires one second plus a fresh Reload press before recovery. The v0.1a campaign/menu improvements below are retained. The SNES main branch is unchanged.

## v0.1b verification

- Focused checks cover solo/P1/P2, simultaneous notices, expiry, early/held reloads, exact unlock timing and credit loss during boss sweeps.
- The credit-loss deadline starts once; drawing or finishing a sweep never restarts it.
- A retired co-op agent retains a native Out of Credits / Please Wait notice.
- Updated captures: `qa/approval-v01b`.
- All 404 automated scenario checks passed; Windows DLL and 43-page guide are built. Target Windows/Wiimote testing remains with the creator.

## Implemented

- Registered enemy/boss animation cells and continuous boss movement, with no periodic floor snap. Guard slide retained.
- Original-style D-pad menus, main menu, unlimited named cases, initials keyboard, CAP and 50 suggested names. Trigger selects; Reload goes back.
- Reflowed dialogue, translucent HUD/dialogue panels, larger blast zones and damage/credit-loss feedback.
- Original player/enemy damage sounds, dark menu/clear music and automatic credits after every ending.
- Crates follow the 2D panorama; smaller world crates/badges, reserved crate-free final field viewport, waterline emergence and exploding barrels.
- Original chapter rosters and weapon rules, opposing co-op arrivals, triple saucer rings and larger shootable projectiles.
- Cheaper highway material sampling, restored signs/distant UFO and smoother entrance approach.
- Retry Chapter restores the full allowance; Retry Checkpoint gives 2 solo / 4 co-op. Chapter-menu visits and resumed saves preserve the saved balance, including zero.
- Post-boss results show per-agent chapter/game scores, accuracy, hits/shots and credits used, plus shared continues used. Pull Trigger to Continue is the only action. Usage totals are saved per chapter in each case; historical usage before this feature cannot be reconstructed.

## Release checklist

1. **Complete:** 404 automated checks passed, including all 33 feedback/cooldown checks and retained campaign/UI regressions.
2. **v0.1a timing baseline:** 14 uncontended CPU timing scenarios measured. Highway stage mean 6.02 ms vs 13.60 ms previously; Windows presentation remains unmeasured.
3. **Complete:** Windows x64 DLL, 43-page illustrated guide, hotfix captures, licenses and updated controls are included in the v0.1b RetroBat package. Archive CRCs and 40 distribution/content checks are validated before upload.
4. **Pending creator playtest:** Windows/RetroBat with physical Lichtknarre/vJoy Wiimotes and VirtualHere. No such hardware is available here.

See VERIFICATION.md for all test counts, timings and limits. Approved menu/statistics captures are in `qa/approval-v01a`.
