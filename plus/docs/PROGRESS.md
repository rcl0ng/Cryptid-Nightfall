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

## Release checklist

1. **Complete:** 371 automated checks passed; representative boss, transformation, entrance, water, dialogue and approved UI captures reviewed.
2. **Complete:** 14 uncontended CPU timing scenarios measured. Highway stage mean 6.02 ms vs 13.60 ms previously; Windows presentation remains unmeasured.
3. **Complete:** Windows x64 DLL cross-built; 42-page illustrated guide, sound credits, campaign rules, RetroBat configuration and checksum included. Archive integrity and 39 packaging/content checks passed. The versioned package is published on the plus branch.
4. **Pending creator playtest:** Windows/RetroBat with physical Lichtknarre/vJoy Wiimotes and VirtualHere. No such hardware is available here.

See VERIFICATION.md for all test counts, timings and limits. Approved menu/statistics captures are in `qa/approval-v01a`.
