# v1.0.0e to v1.0.1a performance comparison

Gameplay updates per second; supplied snes9x_ir_gun core.

| Scenario | E normal | A normal | Gain | E Max | A Max |
|---|---:|---:|---:|---:|---:|
| Chapter 1 field | 21.94 | 25.64 | +16.9% | 51.79 | 53.39 |
| Chapter 7 field | 20.83 | 27.45 | +31.8% | 48.28 | 56.89 |
| Boss, no firing | 27.14 | 39.57 | +45.8% | 55.49 | 57.09 |
| Field, co-op MG | 22.84 | 24.99 | +9.4% | 51.99 | 54.49 |
| Highway route, co-op Laser | 20.03 | 21.84 | +9.0% | 46.08 | 54.19 |
| Final boss, co-op MG | 26.79 | 28.55 | +6.6% | 55.49 | 57.09 |
| Chapter 6 control, no firing | 22.74 | 25.64 | +12.8% | 54.79 | 55.49 |
| Chapter 6 control, co-op Laser | 20.03 | 22.24 | +11.0% | 46.83 | 55.04 |
| Chapter 6 control, co-op Rocket | 23.94 | 26.14 | +9.2% | 54.69 | 54.59 |
| Chapter 6 control, Laser + Rocket | 23.29 | 23.69 | +1.7% | 54.94 | 55.19 |
| Chapter 6 control, co-op Shotgun | 22.84 | 25.04 | +9.6% | 51.89 | 54.34 |

The E normal baseline was rerun with the same supplied core and reproduced every archived case exactly.
These are bounded scenario averages, not identical encounter replays or guaranteed minimums.
The four changes preserve E difficulty, enemy/weapon rules, attack timing, badge rules and native art.
No update-rate cap, removed attacks, lower actor limits or weakened sprite-budget checks were added.
Display refresh remains 60.0988 Hz. Normal timing does not reach steady 30 or 60 gameplay updates/sec.
Max increases the emulated CPU budget; it remains a separate profile and is not a normal-SNES result.
All 44 A benchmark cases have zero late DMA, PPU range/time overflow and late highway commits.

## Implementation and cost

1. Cache depth/occlusion only while actor position, projected floor and cover geometry remain unchanged.
2. Build a priority-ordered active sprite list before expensive scanline budget tests; retain all safety checks.
3. Cache unchanged badge/counter/feedback HUD output and eight ordinary boss poses per arena/form.
4. Use native scalar, cover-pixel, HP-bar removal and paired RLE loops.

The boss cache uses 49,152 bytes of existing WRAM. It warms once during the arena intro or form change,
then supplies exact native pose bytes to the existing bounded DMA path. ROM remains 6 MiB.
Attack, recoil, collapse, morph and huge sweep art/transfer rules remain unchanged.

| Matched-state kernel | Reference ms | Optimized ms | Cost reduction |
|---|---:|---:|---:|
| 2048B native RLE | 8.8871 | 7.0663 | 20.49% |
| 4096B native RLE | 21.6386 | 19.5951 | 9.44% |
| 6144B native RLE | 33.0432 | 30.3866 | 8.04% |
| Sparse sprite-budget scan | 2.1430 | 1.0452 | 51.23% |
| Unchanged badge HUD | 0.4644 | 0.1265 | 72.77% |
| Repeated boss idle pose | 28.6077 | 0.4519 | 98.42% |

Normal CPU; same-ROM retained E paths; mastercycle profiler; excludes main-loop wait and warm-up; includes identical QA call overhead. Not an overall gameplay speedup.

ROM SHA256: c95dfd89cc1a602b0a4ed8f3640ebe99c8388eeb5d0e36b15cb5e9c6e790d11b
