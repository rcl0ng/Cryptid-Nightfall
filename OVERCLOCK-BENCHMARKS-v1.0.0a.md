# CPU overclock benchmarks - v1.0.0a

Completed gameplay updates/sec; same ROM and supplied snes9x_ir_gun core.
Normal = CPU overclock disabled. Light/Compatible/Max use snes9x_overclock_cycles.

| Scenario | Normal | Light | Compatible | Max |
|---|---:|---:|---:|---:|
| Chapter1 field | 28.05 | 30.15 | 39.67 | 55.99 |
| Chapter7 field | 26.64 | 27.65 | 30.35 | 53.79 |
| Chapter7 boss, no fire | 55.69 | 56.49 | 58.20 | 58.30 |
| Chapter1 co-op MG | 26.44 | 29.75 | 43.22 | 55.89 |
| Highway route sample, co-op Laser | 23.64 | 26.04 | 31.75 | 54.24 |
| Final boss, co-op MG | 36.21 | 44.77 | 57.69 | 58.20 |
| Chapter6 control, no fire | 26.94 | 27.95 | 37.36 | 56.99 |
| Chapter6 control, co-op Laser | 23.74 | 26.04 | 32.05 | 54.39 |
| Chapter6 control, co-op Rocket | 27.50 | 27.70 | 42.67 | 57.29 |
| Chapter6 control, Laser + Rocket | 27.14 | 27.95 | 39.57 | 57.49 |
| Chapter6 control, co-op Shotgun | 26.24 | 28.15 | 38.56 | 56.89 |

Overclocking increases the emulated CPU budget; these results do not replace normal-SNES timings.
Each profile starts fresh from the same scripted setup. Its Chapter6 controls restore a common
section-start snapshot within that profile. Timing changes can alter encounter trajectories,
so this is a scenario comparison rather than an identical instruction-by-instruction replay.
All44 benchmark cases have zero late DMA, PPU range/time overflow and late highway commits.
Max approaches display refresh in these tests, but does not achieve steady60 gameplay updates/sec.
These rates are averages, not guaranteed minimums or full-campaign compatibility certification.
Display refresh remains60.0988Hz. No ROM modifications or30Hz cap are used.

Core setting: Reduce Slowdown > Disabled / Light / Compatible / Max.
ROM SHA256: b326612c67a48780cc34c95daf65f1356366927c492446d5384cf475715bf15f
Core SHA256: a7995f01a20fd7a54ded76cb653e9490fb32d5a0288b9642f832e978c03e6d27
