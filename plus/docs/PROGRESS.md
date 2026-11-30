# Cryptid Nightfall Plus v0.1a progress

Source checkpoint for the complete seven-chapter update, including the approved controller menus, bottom-aligned case menu and trigger-only post-boss statistics screen. The current downloadable ZIP is still v0.0.1a1 until the v0.1a package is built and verified. The SNES main branch is unchanged.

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

## Remaining release checklist

1. Final visual and regression checks against this source checkpoint.
2. Final uncontended Linux CPU timing measurements; these do not establish Windows presentation FPS.
3. Windows x64 cross-build, updated illustrated guide, RetroBat ZIP, checksums and GitHub package upload.
4. Creator playtest on Windows/RetroBat with physical Lichtknarre/vJoy Wiimotes and VirtualHere; not available in this environment.

Approved menu/statistics captures are in `qa/approval-v01a`. Scenario scripts include `qa/v01a.py`, `qa/results_screen.py`, `qa/case_names.py` and `qa/menu_routes.py`, in addition to the campaign/boss/release suites.
