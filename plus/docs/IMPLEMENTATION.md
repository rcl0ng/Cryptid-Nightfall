# v0.0.1 scope and verification

## Approved scope

- Complete seven-chapter remake, including both Vesper forms and every ending.
- Original top and bottom HUD arrangement; updated artwork and typography.
- Painted cinematic horror, with new backgrounds, characters, effects, menus and dialogue artwork.
- Original musical themes with new sounds, stereo presentation and richer arrangements.
- Native 1920×1080 output and fixed 60 Hz simulation, independent of SNES emulation.
- Independent full-screen absolute aim and trigger/reload on both hybrid controllers.
- RetroBat package modeled on the supplied Neo-Air-Hockey Plus package.
- Text dialogue now; future voice capability without changing the dialogue script.

## Approach

Preserve the v1.0.3 C mechanics and data, replace SNES-specific rendering, input, sound, storage and upload scheduling with portable native implementations. Keep an unmodified source reference and record intentional differences. Native animation publication must acknowledge frames actually rendered, so existing visible-windup and target timing rules continue to work.

## Release gates

Compile Windows x64 and Linux cores. Exercise every chapter/section/boss, endings, retries, badge challenges, five-shot MG exhaustion, two-player input and save restoration. Check drawn output for every chapter and boss, HUD/target layering, alpha edges, clip boundaries, highway behavior and dialogue transitions. Measure complete render/audio/simulation callbacks, disclose the test environment, and reserve physical Wiimote/VirtualHere validation for the user's system.

Do not describe an internal fixture or a partial conversion as the complete release.
