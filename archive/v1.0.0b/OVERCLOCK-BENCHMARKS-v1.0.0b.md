# CPU overclock benchmarks - v1.0.0b

Completed gameplay updates/sec; same ROM and supplied snes9x_ir_gun core.
Normal = CPU overclock disabled. Light/Compatible/Max use snes9x_overclock_cycles.

| Scenario | Normal | Light | Compatible | Max |
|---|---:|---:|---:|---:|
| Chapter1 field | 26.14 | 29.35 | 36.76 | 55.19 |
| Chapter7 field | 23.94 | 27.14 | 30.25 | 52.39 |
| Chapter7 boss, no fire | 41.47 | 52.39 | 58.20 | 58.30 |
| Chapter1 co-op MG | 25.14 | 28.30 | 41.97 | 54.59 |
| Highway route sample, co-op Laser | 22.29 | 24.84 | 29.95 | 49.88 |
| Final boss, co-op MG | 28.70 | 30.85 | 55.44 | 58.20 |
| Chapter6 control, no fire | 25.54 | 27.45 | 31.45 | 55.99 |
| Chapter6 control, co-op Laser | 22.44 | 24.89 | 29.90 | 49.63 |
| Chapter6 control, co-op Rocket | 26.84 | 27.70 | 38.96 | 56.34 |
| Chapter6 control, Laser + Rocket | 23.89 | 27.45 | 31.70 | 55.89 |
| Chapter6 control, co-op Shotgun | 25.64 | 27.55 | 35.31 | 55.69 |

Overclocking increases the emulated CPU budget; these results do not replace normal-SNES timings.
Each profile starts fresh from the same scripted setup. Its Chapter6 controls restore a common
section-start snapshot within that profile. Timing changes can alter encounter trajectories,
so this is a scenario comparison rather than an identical instruction-by-instruction replay.
All44 benchmark cases have zero late DMA, PPU range/time overflow and late highway commits.
Max approaches display refresh in these tests, but does not achieve steady60 gameplay updates/sec.
These rates are averages, not guaranteed minimums or full-campaign compatibility certification.
Display refresh remains60.0988Hz. No ROM modifications or30Hz cap are used.

Core setting: Reduce Slowdown > Disabled / Light / Compatible / Max.
ROM SHA256: cb756317f4243d5b174672e4872c63efff61bdd01eb99d263d1b7de4ace3390d
Core SHA256: a7995f01a20fd7a54ded76cb653e9490fb32d5a0288b9642f832e978c03e6d27
