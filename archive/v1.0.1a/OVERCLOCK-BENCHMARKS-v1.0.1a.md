# CPU overclock benchmarks - v1.0.1a

Completed gameplay updates/sec; same ROM and supplied snes9x_ir_gun core.
Normal = CPU overclock disabled. Light/Compatible/Max use snes9x_overclock_cycles.

| Scenario | Normal | Light | Compatible | Max |
|---|---:|---:|---:|---:|
| Chapter1 field | 25.64 | 28.65 | 36.36 | 53.39 |
| Chapter7 field | 27.45 | 28.35 | 33.15 | 56.89 |
| Chapter7 boss, no fire | 39.57 | 46.18 | 56.99 | 57.09 |
| Chapter1 co-op MG | 24.99 | 27.09 | 39.36 | 54.49 |
| Highway route sample, co-op Laser | 21.84 | 24.74 | 30.05 | 54.19 |
| Final boss, co-op MG | 28.55 | 32.00 | 52.49 | 57.09 |
| Chapter6 control, no fire | 25.64 | 27.55 | 31.05 | 55.49 |
| Chapter6 control, co-op Laser | 22.24 | 24.54 | 30.05 | 55.04 |
| Chapter6 control, co-op Rocket | 26.14 | 27.19 | 33.00 | 54.59 |
| Chapter6 control, Laser + Rocket | 23.69 | 27.55 | 31.75 | 55.19 |
| Chapter6 control, co-op Shotgun | 25.04 | 26.59 | 34.56 | 54.34 |

Overclocking increases the emulated CPU budget; these results do not replace normal-SNES timings.
Each profile starts fresh from the same scripted setup. Its Chapter6 controls restore a common
section-start snapshot within that profile. Timing changes can alter encounter trajectories,
so this is a scenario comparison rather than an identical instruction-by-instruction replay.
All44 benchmark cases have zero late DMA, PPU range/time overflow and late highway commits.
Max approaches display refresh in these tests, but does not achieve steady60 gameplay updates/sec.
These rates are averages, not guaranteed minimums or full-campaign compatibility certification.
Display refresh remains60.0988Hz. No ROM modifications or30Hz cap are used.

Core setting: Reduce Slowdown > Disabled / Light / Compatible / Max.
ROM SHA256: c95dfd89cc1a602b0a4ed8f3640ebe99c8388eeb5d0e36b15cb5e9c6e790d11b
Core SHA256: a7995f01a20fd7a54ded76cb653e9490fb32d5a0288b9642f832e978c03e6d27
