# v0.4 verification report

The native Linux QA core renders 1920×1080 and complete 48 kHz stereo audio. The Windows x64 release DLL is cross-built from the same source without QA fixture exports. Accelerated scenarios and diagnostic recordings do not replace a human campaign playthrough.

## Automated results

**1,114 gameplay/UI checks passed on the final optimized QA core.** Machine-readable counts: `qa/verification-v04.json`; individual assertions: `qa/reports-v04.json`.

| Suite | Passed |
|---|---:|
| controller_pickup_badge | 74 |
| boss_transform_entrance | 70 |
| release_regressions | 119 |
| v01a | 71 |
| case_names | 18 |
| menu_routes | 9 |
| results_screen | 12 |
| feedback_v01b | 33 |
| v02 | 167 |
| v02_continuity | 39 |
| v02_entrance | 4 |
| v04 | 448 |
| v04_join | 21 |
| v04_attack | 21 |
| sweep_return | 8 |

New checks cover all 18 movement banks in both directions, hit-flash recovery, real attack-to-walk recovery in 2-2/3-1/3-2/5-2, depth-independent cadence, calm boss intros, visible breathing with fixed feet/aiming geometry, every chapter/mode/player endurance curve and live co-op joining. Natural arrivals verify full visibility before attacks and bounded, decreasing first-attack waits across Chapters 1/4/7 on all modes. Agent samples waited 60/40/26 updates after full visibility; Rookie 80/60/53; Veteran 48/33/18.

Earned-drop checks cover actual weapon pickups in all chapter rosters, trainer rockets, pending/loaded-special suppression, low-HP-only healing, quarter/third/half shared amounts, cooldown and stage cap. Boss-badge tests use actual P1/P2 trigger input to open and clear three targets during both boss challenges and sweeps for every eligible form and mode. Human Vesper correctly reserves Badge 3 for Vesperoth. UFO lane damage is gated by the visible beam, once per lane, and triple rings remain separately classified.

Retained scenarios cover MG exhaustion to pistol, reload/credit-loss shortcuts, one-second fresh-edge revive, case/credit persistence, both Game Over retry allowances, five actual-badge ending gates, completion cards, original rosters and sounds, alpha hitboxes, water only in 3-1, continuous lunges, guard slide, signs, crate-free final approaches, fixed-width melts, eight sweep returns and Vesper collapse/transformation/checkpoint. The actual UFO defeat reaches the hidden-entrance dialogue.

## Visual review

Recorded **24 continuous silent diagnostic clips / 4,848 updates** at 60 captured frames/sec, downsampled to 960×540 from native output. Coverage: the four reported recovery stages, both wolf directions, all eight boss intros and target poses, UFO sweep with a live badge, and the full entrance approach. Reviewed sampled contact sheets and denser movement strips. These use fixtures and protected HP for uninterrupted observation, not a Windows playthrough.

After the final clipping/road optimization, **150 sampled rendered frames are bit-identical** to the earlier working v0.4 renderer (`qa/render-parity-v04.json`). This includes regular fields, both road sections, UFO sweep/badge rendering and 35 entrance positions. Three additional import checks rebuild the facade JPEG, alpha and metadata byte-for-byte from source (`qa/entrance-import-v04.json`). The optimization keeps door clipping separate from the common sprite path and shades repeating road material strips once per row. Artwork, projection and road animation are preserved.

Opening v0.4 title, three healing labels, entrance crest/arrival/doors, native boss and controller captures were inspected. The full illustrated guide has 51 pages; Chapter 7 guide has nine. PDF text bounds fit the pages and representative revised pages were rendered and inspected. This is not approval of every possible sprite overlap or every art cell.

## Complete-update CPU timings

Simulation remains **60 Hz**; every 240-call sample advances 240 updates and emits 192,000 stereo sample frames. These isolated Linux timings include CPU rendering, mechanics and audio, with no concurrent build/encoding/test jobs. They are **not Windows presentation FPS, physical-controller latency or guaranteed minimum throughput**. Cloud scheduling can create long outliers.

| Chapter | Scenario | Mean ms | p95 ms | p99 ms | Max ms |
|---|---|---:|---:|---:|---:|
| 1 | stage | 3.82 | 5.84 | 8.84 | 32.31 |
| 1 | boss | 5.33 | 7.03 | 12.04 | 28.63 |
| 2 | stage | 4.29 | 7.30 | 8.94 | 11.70 |
| 2 | boss | 4.79 | 6.86 | 8.85 | 12.87 |
| 3 | stage | 3.27 | 4.45 | 5.09 | 11.11 |
| 3 | boss | 5.06 | 7.73 | 9.15 | 11.71 |
| 4 | stage | 3.73 | 5.48 | 6.65 | 8.35 |
| 4 | boss | 5.46 | 7.40 | 11.54 | 23.45 |
| 5 | stage | 3.94 | 5.03 | 5.86 | 8.82 |
| 5 | boss | 4.81 | 6.83 | 7.80 | 10.19 |
| 6 | stage | 6.53 | 9.56 | 11.23 | 12.35 |
| 6 | boss | 6.80 | 8.95 | 10.11 | 10.93 |
| 7 | stage | 4.26 | 5.25 | 6.53 | 8.19 |
| 7 | boss | 5.22 | 6.74 | 9.32 | 13.16 |

Chapter 7's generic boss sample is human Vesper; Vesperoth is covered in functional/visual tests. Raw timings/platform: `qa/performance-v04.json`. Means and percentiles characterize these bounded encounters; they do not prove a hitch-free campaign.

## Controlled full UFO sweep comparison

Same host, interleaved v0.3 / v0.4 / v0.4-live-badge runs, 12 rounds after warmup. Each round measures the whole 100-update sweep, with complete rendering/audio and 80,000 stereo samples. The live-badge variant keeps all three badge targets active throughout. The old and new cores use the same unchanged UFO/road source textures. No texture-loading or frontend presentation time is included.

| Core / scenario | Mean ms | p95 ms | p99 ms | Max ms | Calls over 16.67 ms |
|---|---:|---:|---:|---:|---:|
| v0.3 | 7.11 | 10.70 | 15.45 | 62.28 | 9 / 1200 |
| v0.4 | 6.36 | 8.58 | 11.89 | 43.09 | 3 / 1200 |
| v0.4-live-badge | 7.15 | 11.07 | 16.89 | 45.65 | 13 / 1200 |

The no-badge v0.4 sweep mean is 10.5% lower than v0.3 in this controlled run. Outliers are reported rather than hidden; target-PC playtesting remains necessary. The optimized beam composites non-overlapping bands once, while visible crossing still controls damage. Data and per-round samples: `qa/sweep-performance-v04.json`.

## Distribution validation

The distribution checker validates the ZIP CRC and SHA256, version/clean source metadata, Windows x64 imports/exports, CRLF launcher, hybrid device 5377 on both ports, XML and required guides/licenses. It loads the actual download's encoded artwork through every field, boss and story scene, plus the new facade/door and UFO sweep routes on Linux. The unused entrance-01 development sheet is omitted; entrance-00 door panels and the new lossless-alpha facade remain. Packaging results are recorded separately in `qa/package-verification-v04.json` after assembly. The package also includes QA-RESULTS-v0.4.json, CPU-TIMINGS-v0.4.json and UFO-SWEEP-TIMINGS-v0.4.json in Documentation for offline review.

The package records a source commit in BUILD.json. Source texture colors are download-encoded as JPEG quality 86; transparency remains lossless PNG. Original story IDs/hashes are in SCENE-MAP-v0.2.json, entrance provenance in ENTRANCE-v0.4.json and original SFX edit/runtime hashes in the music manifest and sound credits.

## Enemy HP and scoring

HP values below are read in Chapter 5 as Rookie / Agent / Veteran (scenario rules can affect behavior). All actual HP removed awards 25 points per HP; ordinary kills retain 100 bonus points. Kind IDs match the illustrated guide.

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
| 14 | 2 | 3 | 4 |
| 15 | 1 | 1 | 1 |
| 16 | 1 | 1 | 1 |
| 17 | 1 | 1 | 1 |

## Creator testing remaining

Windows/RetroBat launch and target-PC audio/video pacing; physical Lichtknarre/vJoy Wiimotes over VirtualHere; a human full-campaign balance/credit playthrough; longer stability and unusual overlap combinations. The Linux package checks do not execute the Windows DLL. Preserve named-case files and per-version backups; development savestates may be incompatible with earlier cores.
