# CPU overclock benchmarks - v1.0.1b

Completed gameplay updates/sec; same ROM and supplied snes9x_ir_gun core.
Normal = CPU overclock disabled. Light/Compatible/Max use snes9x_overclock_cycles.

| Scenario | Normal | Light | Compatible | Max |
|---|---:|---:|---:|---:|
| Chapter1 field | 23.04 | 27.34 | 33.66 | 53.19 |
| Chapter7 field | 26.14 | 27.65 | 30.05 | 55.09 |
| Chapter7 boss, no fire | 42.07 | 46.48 | 57.09 | 57.09 |
| Chapter1 co-op MG | 24.84 | 27.29 | 39.31 | 54.64 |
| Highway route sample, co-op Laser | 20.08 | 23.54 | 30.00 | 47.63 |
| Final boss, co-op MG | 28.55 | 30.80 | 48.33 | 57.09 |
| Chapter6 control, no fire | 23.94 | 27.14 | 30.05 | 55.29 |
| Chapter6 control, co-op Laser | 19.78 | 23.89 | 29.65 | 52.34 |
| Chapter6 control, co-op Rocket | 24.19 | 26.84 | 32.30 | 53.54 |
| Chapter6 control, Laser + Rocket | 23.24 | 26.09 | 30.15 | 53.34 |
| Chapter6 control, co-op Shotgun | 23.59 | 26.54 | 32.40 | 54.54 |

Overclocking increases the emulated CPU budget; these results do not replace normal-SNES timings.
Each profile starts fresh from the same scripted setup. Its Chapter6 controls restore a common
section-start snapshot within that profile. Timing changes can alter encounter trajectories,
so this is a scenario comparison rather than an identical instruction-by-instruction replay.
All44 benchmark cases have zero late DMA, PPU range/time overflow and late highway commits.
Max approaches display refresh in these tests, but does not achieve steady60 gameplay updates/sec.
These rates are averages, not guaranteed minimums or full-campaign compatibility certification.
Display refresh remains60.0988Hz. No ROM modifications or30Hz cap are used.

Core setting: Reduce Slowdown > Disabled / Light / Compatible / Max.
ROM SHA256: 1338247c8ba03b18c78ab2ac31e9d47ffa62520b44746b3a62b6fe417434131e
Core SHA256: a7995f01a20fd7a54ded76cb653e9490fb32d5a0288b9642f832e978c03e6d27
