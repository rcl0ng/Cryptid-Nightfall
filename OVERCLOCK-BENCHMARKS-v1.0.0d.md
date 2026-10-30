# CPU overclock benchmarks - v1.0.0d

Completed gameplay updates/sec; same ROM and supplied snes9x_ir_gun core.
Normal = CPU overclock disabled. Light/Compatible/Max use snes9x_overclock_cycles.

| Scenario | Normal | Light | Compatible | Max |
|---|---:|---:|---:|---:|
| Chapter1 field | 22.94 | 27.14 | 34.76 | 53.89 |
| Chapter7 field | 21.64 | 26.04 | 30.05 | 51.79 |
| Chapter7 boss, no fire | 27.04 | 30.65 | 51.18 | 55.49 |
| Chapter1 co-op MG | 24.79 | 25.84 | 41.67 | 54.79 |
| Highway route sample, co-op Laser | 21.34 | 24.34 | 29.65 | 49.48 |
| Final boss, co-op MG | 26.94 | 27.19 | 39.62 | 55.49 |
| Chapter6 control, no fire | 23.44 | 26.74 | 29.55 | 55.19 |
| Chapter6 control, co-op Laser | 20.68 | 24.19 | 29.65 | 50.23 |
| Chapter6 control, co-op Rocket | 26.34 | 26.89 | 33.76 | 54.39 |
| Chapter6 control, Laser + Rocket | 23.49 | 26.84 | 30.65 | 54.79 |
| Chapter6 control, co-op Shotgun | 24.59 | 26.54 | 32.75 | 53.69 |

Overclocking increases the emulated CPU budget; these results do not replace normal-SNES timings.
Each profile starts fresh from the same scripted setup. Its Chapter6 controls restore a common
section-start snapshot within that profile. Timing changes can alter encounter trajectories,
so this is a scenario comparison rather than an identical instruction-by-instruction replay.
All44 benchmark cases have zero late DMA, PPU range/time overflow and late highway commits.
Max approaches display refresh in these tests, but does not achieve steady60 gameplay updates/sec.
These rates are averages, not guaranteed minimums or full-campaign compatibility certification.
Display refresh remains60.0988Hz. No ROM modifications or30Hz cap are used.

Core setting: Reduce Slowdown > Disabled / Light / Compatible / Max.
ROM SHA256: 005c9ee48d4dfdfbf1edee1d23504e8fb8b72b0f5978e6c59a583f20f7f5d4a7
Core SHA256: a7995f01a20fd7a54ded76cb653e9490fb32d5a0288b9642f832e978c03e6d27
