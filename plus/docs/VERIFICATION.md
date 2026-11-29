# v0.0.1a1 verification report

These tests used the native Linux QA core at 1920×1080 with complete stereo audio and rendering. They are accelerated scenarios, not a human start-to-finish campaign playthrough. The release Windows DLL is built from the same mechanics and renderer with the fixture API excluded.

## Automated results

- Controller/pickup/badge: 67 checks passed.
- Boss/transform/entrance: 70 checks passed.
- Persistence/ending/hitbox/melt: 119 checks passed.

The post-upload correction removes a duplicated highway clock update. A regression verifies 60 road ticks for 60 simulation calls. Saved zero-credit balances survive named-case reloads, post-loss retry allowances are 2/4, all five ending gates select different source scene IDs, and all 14 completion cards accept fresh trigger edges. All 18 enemy types accept alpha-body hits and rocket damage. Every ordinary melting boss retains fixed width while losing height.

## Performance

The game advertises 60 Hz. Each measured 240-call interval advanced exactly 240 simulation updates and emitted 192,000 stereo sample frames (800 per update). The timings below measure CPU work, not presented FPS. Samples are short and include occasional cold texture loads; the shared cloud host and frontend/driver overhead limit extrapolation to Windows.

| Chapter | Scenario | Mean ms | p95 ms | p99 ms | Max ms |
|---|---|---:|---:|---:|---:|
| 1 | stage | 4.94 | 4.97 | 48.12 | 60.47 |
| 1 | boss | 3.30 | 4.18 | 5.94 | 80.61 |
| 2 | stage | 4.51 | 4.70 | 9.11 | 67.63 |
| 2 | boss | 3.38 | 4.65 | 4.85 | 36.56 |
| 3 | stage | 4.21 | 5.16 | 6.41 | 11.77 |
| 3 | boss | 2.87 | 3.86 | 5.02 | 41.08 |
| 4 | stage | 3.88 | 4.16 | 24.81 | 33.95 |
| 4 | boss | 3.64 | 5.04 | 6.35 | 38.63 |
| 5 | stage | 4.29 | 5.09 | 7.93 | 15.43 |
| 5 | boss | 3.55 | 4.31 | 5.52 | 51.46 |
| 6 | stage | 13.60 | 16.33 | 35.07 | 56.88 |
| 6 | boss | 12.80 | 14.99 | 19.30 | 42.79 |
| 7 | stage | 4.86 | 5.55 | 27.44 | 41.51 |
| 7 | boss | 3.25 | 4.25 | 10.55 | 54.14 |

At 60 Hz the work budget is 16.67 ms per update. Every measured mean is below that; isolated spikes exceed it. This is evidence of average CPU headroom, not proof of a hitch-free 60 FPS Windows build. Preloading artwork is a future optimization for those spikes.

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

Reviewed current rendered title, stage completion cards, five ending paintings, ordinary/sweep/returned boss captures, Vesper transformation, UFO entrance and fixed-width melts. No claim is made of a frame-by-frame inspection of every art cell or every overlap permutation.

- Remaining: Windows RetroBat launch and configuration recognition on the target installation.
- Remaining: physical Lichtknarre/vJoy Wiimote aim, VirtualHere transport and two-player latency.
- Remaining: human full-campaign balance/credit progression and final title-art approval.
- Remaining: exhaustive sprite overlap/occlusion cases and long-duration stability.

The ZIP integrity, XML, marker, DLL checksum, CRLF launcher and standard Windows imports are checked separately during packaging. The package is a complete campaign test candidate with these limits, not a certified final release.
