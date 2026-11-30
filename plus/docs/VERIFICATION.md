# v0.1b verification report

Tests ran against the final native Linux QA core at 1920×1080 with complete stereo audio and rendering. These are accelerated scenarios, not a human campaign playthrough. The Windows x64 release DLL is cross-built from the same mechanics/renderer without the fixture API.

## v0.1b hotfix

The original comic burst is reinterpreted as a transparent ivory/crimson impact graphic. Lost-credit notices have compact text-sized margins and no legacy text beside them. The one-second (60-update) reload deadline starts at credit loss and is never extended by drawing or a boss sweep. An early held Reload must be released and pressed again; direct Reload and offscreen-trigger reload use fresh button edges. Solo/P1/P2, simultaneous damage/loss, expiry, exact deadline, boss-sweep hold/recovery, and retired co-op notices are covered.

## Automated results

- Controller/pickup/badge: 74 checks passed.
- Boss/transform/entrance: 70 checks passed.
- Persistence/ending/hitbox/melt: 119 checks passed.
- v0.1a corrections and continuous boss motion: 71 checks passed.
- Case-name keyboard/creation: 16 checks passed.
- Main-menu routes: 9 checks passed.
- Post-boss statistics and usage persistence: 12 checks passed.

- v0.1b feedback, reload cooldown and sweep edge cases: 33 checks passed.

Total: **404 checks passed**.

Checks cover both-player inputs, MG exhaustion/pistol recovery, reload shortcuts, saved zero credits, all five ending gates, fourteen completion cards, all eighteen enemy body hitboxes, normal/desperation sweeps, fixed-width melts, Vesper collapse/transformation, UFO entrance, original rosters, signs, guard slide, waterline emergence, crate/background pan and crate-free final approaches. A 720-update trace of every boss form has no position jump greater than the deliberate three-pixel windup step and retains a fixed simulation floor.

New menu routes and case keyboards work without IR selection. Post-boss results have no menu choices; either player's fresh Trigger advances one chapter. Per-agent spent credits and shared Game Over retry counts survive named-case reloads and savestate round trips. New cases do not inherit another case's counters. Earlier case files have no historical usage data; new counters start at zero. Retry Chapter restores the full allowance; Retry Checkpoint grants 2 solo / 4 co-op; chapter-menu visits preserve the saved balance.

## Performance (v0.1a baseline)

The following timings were measured for v0.1a. This feedback hotfix has not been rebenchmarked; they are retained as a historical baseline, not presented as new v0.1b measurements.

The game remains fixed at 60 Hz. Every measured 240-call interval advanced exactly 240 simulation updates and emitted 192,000 stereo sample frames (800 per update). These are CPU work timings in a headless Linux host, without concurrent build/test jobs. They are not Windows presentation FPS or physical-controller/network measurements. The cloud host can still introduce scheduling variation.

| Chapter | Scenario | Mean ms | p95 ms | p99 ms | Max ms |
|---|---|---:|---:|---:|---:|
| 1 | stage | 3.43 | 5.19 | 6.70 | 9.20 |
| 1 | boss | 4.02 | 6.42 | 14.65 | 17.69 |
| 2 | stage | 3.55 | 4.74 | 8.95 | 21.77 |
| 2 | boss | 3.63 | 5.35 | 7.66 | 11.18 |
| 3 | stage | 3.61 | 5.41 | 6.98 | 28.14 |
| 3 | boss | 3.31 | 4.32 | 8.85 | 10.51 |
| 4 | stage | 3.91 | 5.95 | 15.51 | 18.62 |
| 4 | boss | 3.34 | 4.60 | 5.21 | 5.75 |
| 5 | stage | 3.30 | 4.21 | 6.47 | 9.81 |
| 5 | boss | 3.57 | 5.11 | 7.87 | 9.75 |
| 6 | stage | 6.02 | 8.61 | 13.32 | 17.90 |
| 6 | boss | 5.39 | 7.50 | 10.71 | 11.62 |
| 7 | stage | 3.75 | 4.77 | 6.17 | 8.54 |
| 7 | boss | 3.36 | 4.62 | 4.96 | 5.35 |

All measured means are below the 16.67 ms work budget; some individual calls exceed it. Their cause has not been profiled, so these results do not prove hitch-free Windows presentation.

| Highway CPU comparison | v0.0.1a1 mean ms | v0.1a mean ms |
|---|---:|---:|
| stage | 13.60 | 6.02 |
| boss | 12.80 | 5.39 |

The highway keeps native-resolution actors, sky, HUD and effects while sampling road materials in 2×2 blocks. Artwork is prewarmed on scene entry. Original bends, signs and the distant UFO remain.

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

Reviewed representative native captures of all eight boss forms before/during/after sweeps, Vesper prone and transformation, UFO entrance approach and crash smoke, water emergence, guard slide, dialogue and approved controller/case/statistics screens. Inspected the revised 43-page illustrated PDF in rendered form, including the new damage/reload page. This is not frame-by-frame approval of every art cell or every possible overlap.

- Remaining: target Windows RetroBat launch/configuration recognition and audio/video pacing.
- Remaining: physical Lichtknarre/vJoy Wiimote aim, VirtualHere transport and two-player latency.
- Remaining: a human full-campaign balance/credit progression playthrough and long-duration stability.
- Remaining: exhaustive sprite overlap/occlusion permutations.

Release validation inspects the x64 DLL imports (KERNEL32.dll and msvcrt.dll only) and absence of QA exports, ZIP CRCs, required assets/docs, marker, XML, DLL checksum and CRLF launcher. A final packaged-content scenario check uses the Linux QA host with the actual package assets; it does not execute the Windows DLL.

## Distribution validation

The final package passes 40 additional packaging/content checks (`qa/package_checks.py`), including metadata/configuration, checksum matching and actual packaged-asset loads for all 14 stages and eight boss forms. `tools/package.py` checks all archive CRCs. Its BUILD.json identifies the source commit and records a clean source tree plus the release DLL SHA256. The companion .zip.sha256 identifies the downloadable archive. The 43-page illustrated guide includes chapter rosters, weapons, animations and approved menus/statistics. These checks do not execute RetroBat or the Windows DLL.
