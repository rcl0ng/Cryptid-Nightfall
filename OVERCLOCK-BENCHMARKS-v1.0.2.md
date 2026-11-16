# CPU overclock benchmarks - v1.0.2

Completed gameplay updates/sec; same ROM and supplied snes9x_ir_gun core.
Normal = CPU overclock disabled. Light/Compatible/Max use snes9x_overclock_cycles.

| Scenario | Normal | Light | Compatible | Max |
|---|---:|---:|---:|---:|
| Chapter1 field | 24.34 | 28.15 | 35.36 | 53.69 |
| Chapter7 field | 26.94 | 28.05 | 30.15 | 55.79 |
| Chapter7 boss, no fire | 39.87 | 46.78 | 57.09 | 57.09 |
| Chapter1 co-op MG | 24.39 | 26.99 | 38.86 | 54.54 |
| Highway route sample, co-op Laser | 21.79 | 24.34 | 29.80 | 49.63 |
| Vesper, co-op MG | 28.20 | 29.35 | 48.43 | 57.04 |
| Chapter6 control, no fire | 24.94 | 27.65 | 30.65 | 55.29 |
| Chapter6 control, co-op Laser | 21.34 | 24.54 | 30.00 | 53.79 |
| Chapter6 control, co-op Rocket | 24.84 | 27.09 | 33.05 | 54.04 |
| Chapter6 control, Laser + Rocket | 23.54 | 27.45 | 30.50 | 54.74 |
| Chapter6 control, co-op Shotgun | 24.14 | 25.99 | 32.60 | 52.84 |

Overclocking increases the emulated CPU budget; these results do not replace normal-SNES timings.
Each profile starts fresh from the same scripted setup. Its Chapter6 controls restore a common
section-start snapshot within that profile. Timing changes can alter encounter trajectories,
so this is a scenario comparison rather than an identical instruction-by-instruction replay.
All44 benchmark cases have zero late DMA, PPU range/time overflow and late highway commits.
Max approaches display refresh in these tests, but does not achieve steady60 gameplay updates/sec.
These rates are averages, not guaranteed minimums or full-campaign compatibility certification.
Display refresh remains60.0988Hz. No ROM modifications or30Hz cap are used.

Core setting: Reduce Slowdown > Disabled / Light / Compatible / Max.
ROM SHA256: db32dae4a82b6aed8564edf9313c30440e3a89bd18ef8c6b01cff21031e7d6ae
Core SHA256: a7995f01a20fd7a54ded76cb653e9490fb32d5a0288b9642f832e978c03e6d27
