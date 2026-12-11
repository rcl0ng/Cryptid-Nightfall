# CPU overclock benchmarks - v1.0.0c

Completed gameplay updates/sec; same ROM and supplied snes9x_ir_gun core.
Normal = CPU overclock disabled. Light/Compatible/Max use snes9x_overclock_cycles.

| Scenario | Normal | Light | Compatible | Max |
|---|---:|---:|---:|---:|
| Chapter1 field | 25.94 | 29.25 | 36.56 | 55.29 |
| Chapter7 field | 23.54 | 27.24 | 30.05 | 51.79 |
| Chapter7 boss, no fire | 27.14 | 31.45 | 51.48 | 55.49 |
| Chapter1 co-op MG | 26.14 | 27.60 | 41.67 | 54.79 |
| Highway route sample, co-op Laser | 22.19 | 24.59 | 29.95 | 49.08 |
| Final boss, co-op MG | 26.89 | 27.34 | 41.62 | 55.49 |
| Chapter6 control, no fire | 25.24 | 27.45 | 31.05 | 55.39 |
| Chapter6 control, co-op Laser | 22.29 | 24.79 | 29.80 | 48.73 |
| Chapter6 control, co-op Rocket | 26.49 | 27.50 | 38.21 | 56.09 |
| Chapter6 control, Laser + Rocket | 24.44 | 27.50 | 32.00 | 55.84 |
| Chapter6 control, co-op Shotgun | 25.64 | 27.19 | 34.31 | 55.59 |

Overclocking increases the emulated CPU budget; these results do not replace normal-SNES timings.
Each profile starts fresh from the same scripted setup. Its Chapter6 controls restore a common
section-start snapshot within that profile. Timing changes can alter encounter trajectories,
so this is a scenario comparison rather than an identical instruction-by-instruction replay.
All44 benchmark cases have zero late DMA, PPU range/time overflow and late highway commits.
Max approaches display refresh in these tests, but does not achieve steady60 gameplay updates/sec.
These rates are averages, not guaranteed minimums or full-campaign compatibility certification.
Display refresh remains60.0988Hz. No ROM modifications or30Hz cap are used.

Core setting: Reduce Slowdown > Disabled / Light / Compatible / Max.
ROM SHA256: 46cbf84d504c12bf420bf58748dfd22c5a02c8a29f8f8683b178e31af71bb5eb
Core SHA256: a7995f01a20fd7a54ded76cb653e9490fb32d5a0288b9642f832e978c03e6d27
