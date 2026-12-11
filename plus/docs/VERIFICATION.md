# v0.3 verification report

Tests use the final native Linux QA core at 1920×1080 with complete stereo audio and rendering. These accelerated scenarios shorten encounters; they do not replace a human campaign playthrough. The Windows x64 release DLL is cross-built from the same mechanics/renderer without the QA fixture API.

## Automated results

- Controller/pickup/badge: **74 passed**.
- Boss/transform/entrance: **70 passed**.
- Persistence/ending/hitbox/melt: **119 passed**.
- Retained v0.1a corrections and continuous boss motion: **71 passed**.
- Case-name keyboard/creation/random suggestions: **18 passed**.
- Main-menu routes: **9 passed**.
- Post-boss statistics and usage persistence: **12 passed**.
- v0.1b feedback/reload cooldown: **33 passed**.
- v0.2 movement/health/scenes/boss badges/OG sounds: **167 passed**.
- v0.2 full lunges/water attacks/flyer reversals/rendered boss centers/target geometry: **39 passed**.
- Actual UFO defeat-to-hidden-entrance dialogue: **4 passed**.

- v0.3 facing/stride/boss breathing/beam/pacing/badge scheduling: **267 passed**.
- Co-op join encounter scaling: **9 passed**.
- Smooth sweep return for all eight boss forms: **8 passed**.

Total: **900 unique checks passed**. Machine-readable suite counts: `qa/verification-v03.json`.

New tests verify both wolf art banks, distance-driven strides at two depths, all chapter/mode/player pacing combinations, planted casts/recovery, smooth boss walking, torso pixel changes with fixed feet, and queued boss badges through savestate restore. The UFO beam reaches each solo/co-op lane once after a visible pass in all three modes. Ring damage remains separately classified; retained projectile tests verify all three rings are independently shootable. Sweep return checks cover all eight forms. The retained boss suite was rerun after the final return-path adjustment.

The new scenarios use real trigger input to open each half-HP boss crate and clear its three targets, verify collection/timeout and a live-countdown savestate round trip, and exclude the human Vesper phase. Badge 3 is absent from Stage 2. Tests cover fully offscreen arrivals at three camera positions, actual source water age 0→60→walking/attack, complete continuous lunges at different camera offsets, both highway travel directions, the approved baseball slide, all health strengths/difficulties, original story/ending scene IDs, compact independently shootable ring volleys, and five actual MG shots plus five sound events.

Retained scenarios cover MG-to-pistol recovery, both reload shortcuts, saved zero credits, chapter-menu credit preservation, both Game Over retry allowances, all five ending gates, fourteen completion cards, eighteen enemy alpha hitboxes, fixed-width melts, normal/desperation sweeps, Vesper collapse/transformation/checkpoint, original rosters, highway signs and crate-free final approaches. Boss markers are checked against the actual rendered body for all three tiers and all eight boss forms. Crab/Warden/Vesper rendered-center traces exclude target/sweep choreography and show no erratic position snaps.

Original scene IDs and source hashes: `SCENE-MAP-v0.2.json`. Preserved sound edit/runtime hashes: `assets/music/original-weapon-sfx.json`. Scene and sprite PDFs were rendered and visually inspected; text bounds fit their pages.

## Performance (v0.3)

The simulation remains fixed at 60 Hz. Each 240-call sample advances exactly 240 updates and emits 192,000 stereo sample frames (800 per update). These are complete CPU render/audio/mechanics timings in a headless Linux host, measured without concurrent build, encoding or test jobs. They are not Windows presentation FPS, physical Wiimote latency or VirtualHere/network measurements. The cloud host can introduce scheduling variation.

| Chapter | Scenario | Mean ms | p95 ms | p99 ms | Max ms |
|---|---|---:|---:|---:|---:|
| 1 | stage | 2.58 | 3.60 | 4.42 | 4.94 |
| 1 | boss | 3.25 | 4.54 | 5.17 | 7.78 |
| 2 | stage | 3.45 | 6.23 | 6.95 | 33.47 |
| 2 | boss | 3.51 | 5.06 | 5.54 | 6.05 |
| 3 | stage | 2.63 | 3.50 | 4.50 | 7.84 |
| 3 | boss | 3.17 | 4.56 | 6.03 | 12.34 |
| 4 | stage | 3.52 | 4.60 | 5.73 | 8.73 |
| 4 | boss | 3.76 | 4.73 | 5.06 | 5.60 |
| 5 | stage | 3.12 | 3.67 | 3.88 | 5.10 |
| 5 | boss | 3.67 | 4.96 | 5.28 | 5.44 |
| 6 | stage | 5.71 | 7.71 | 8.33 | 11.73 |
| 6 | boss | 6.05 | 8.19 | 8.40 | 9.42 |
| 7 | stage | 3.47 | 4.12 | 6.06 | 7.44 |
| 7 | boss | 4.23 | 6.17 | 8.35 | 12.62 |

All measured means and p95 values fit the 16.67 ms CPU-work budget; one sampled Chapter 2 call exceeded it. This indicates CPU headroom here, not a guarantee of hitch-free Windows presentation. Timings and platform details are recorded in `qa/performance-v03.json`.

| Highway CPU mean | v0.0.1a1 | v0.1a | v0.2 | v0.3 |
|---|---:|---:|---:|---:|
| stage | 13.60 ms | 6.02 ms | 5.60 ms | 5.71 ms |
| boss | 12.80 ms | 5.39 ms | 5.23 ms | 6.05 ms |

Historical measurements were taken in separate sessions and are indicative rather than a controlled same-run comparison. The revised UFO beam and impact cue add rendering work. The road retains native-resolution actors, sky, HUD/effects and 2×2 material sampling. Original bends, signs and the distant UFO remain.

## Distribution validation and limits

The package is checked for ZIP CRC integrity and SHA256, manifest/core version, a clean recorded source commit, Windows x64 imports/exports, CRLF launcher, both hybrid device IDs (5377), XML, illustrated guides and required notices. Its actual downloaded texture set is loaded through every field section, boss form and chapter story scene on Linux. Unused development highway/sweep paintings and generic dialogue-01..06 images are omitted; original-referenced story assets replace them. Download JPEG encoding is recorded in the artwork manifest; transparency remains lossless PNG.

Windows/RetroBat runtime, physical Lichtknarre/vJoy Wiimotes over VirtualHere, target-PC audio/presentation pacing and a human start-to-finish campaign remain untested here. New development savestates can be incompatible with older native cores; preserve the named-case save directory and keep per-version backups.

## Enemy HP and scoring

Runtime HP below was read in Chapter 5 on Rookie / Agent / Veteran. Scenario-specific rules may alter encounter behavior. All actual HP removed earns 25 points per HP; ordinary kills retain 100 bonus points. Kind IDs correspond to the illustrated guide.

| Kind | Rookie | Agent | Veteran |
|---|---:|---:|---:|
| 0 | 3 | 3 | 4 |
| 1 | 1 | 1 | 1 |
| 2 | 2 | 2 | 3 |
| 3 | 1 | 1 | 1 |
| 4 | 2 | 2 | 3 |
| 5 | 2 | 2 | 3 |
| 6 | 2 | 2 | 3 |
| 7 | 2 | 2 | 3 |
| 8 | 2 | 3 | 4 |
| 9 | 2 | 2 | 3 |
| 10 | 2 | 3 | 4 |
| 11 | 3 | 3 | 4 |
| 12 | 2 | 2 | 3 |
| 13 | 2 | 3 | 4 |
| 14 | 1 | 1 | 1 |
| 15 | 1 | 1 | 1 |
| 16 | 1 | 1 | 1 |
| 17 | 1 | 1 | 1 |

## Visual review and remaining checks

A diagnostic audit recorded 15 scenarios and 15,220 simulated frames at 60 fps (960×540 captures from 1920×1080 output): Chapters 1/3/4/5, seven non-UFO boss forms, three UFO player/mode combinations and badge interruption. Crab/Warden/Vesper, co-op Agent UFO and badge interruption were recaptured after the final sweep-return adjustment; eight focused return tests cover every form. The earlier clips remain useful for unchanged field movement and target/cast timing. Fixture chapter selection and protected HP in non-UFO clips support uninterrupted observation; these are silent diagnostic recordings, not a Windows campaign playthrough.

Enemy 04 now faces consistently through both eight-key walk banks. Sample ground cycles cover about one body length rather than several. Boss recovery uses dedicated held poses; horizontal movement stops during casts, recovery and targets. A subtle two-second torso breath preserves the lower body and aiming geometry. The beam is visibly charged before its lateral pass; ordinary ring hits use a separate concentric cue.

Reviewed representative native captures of all eight boss forms before/during/after sweeps, Vesper prone and transformation, UFO approach/crash/hidden-entrance dialogue, natural water emergence, the baseball slide, compact triple rings and approved controller/case/statistics screens. Rendered and inspected the revised 49-page illustrated guide and nine-page Chapter 7 guide. This is not frame-by-frame approval of every art cell or every possible overlap.

- Target Windows RetroBat launch/configuration recognition and audio/video pacing remain to be tested.
- Physical Lichtknarre/vJoy Wiimote aim, VirtualHere transport and two-player latency remain to be tested.
- A human full-campaign balance/credit progression playthrough and long-duration stability remain to be tested.
- Exhaustive sprite overlap/occlusion permutations remain outside these scenario checks.

The package validation uses the Linux QA host with the actual download assets; it does not execute the Windows DLL or RetroBat.
