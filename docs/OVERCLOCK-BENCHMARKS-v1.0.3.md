# CPU overclock benchmarks - v1.0.3

Completed gameplay updates/sec; same ROM and supplied snes9x_ir_gun core.
Normal = CPU overclock disabled. Light/Compatible/Max use snes9x_overclock_cycles.

| Scenario | Normal | Light | Compatible | Max |
|---|---:|---:|---:|---:|
| Chapter1 field | 24.24 | 27.75 | 34.76 | 53.29 |
| Chapter7 field | 26.04 | 27.75 | 30.05 | 50.88 |
| Chapter7 boss, no fire | 38.46 | 45.07 | 56.99 | 57.09 |
| Chapter1 co-op MG | 24.44 | 25.94 | 38.26 | 53.74 |
| Highway route sample, co-op Laser | 21.94 | 23.89 | 29.90 | 50.23 |
| Vesper, co-op MG | 28.10 | 29.90 | 48.18 | 57.14 |
| Chapter6 control, no fire | 24.44 | 26.94 | 30.45 | 55.39 |
| Chapter6 control, co-op Laser | 21.39 | 23.29 | 30.05 | 47.58 |
| Chapter6 control, co-op Rocket | 23.99 | 24.04 | 30.45 | 52.59 |
| Chapter6 control, Laser + Rocket | 19.98 | 23.09 | 30.30 | 54.04 |
| Chapter6 control, co-op Shotgun | 20.63 | 24.84 | 29.80 | 54.64 |

Overclocking increases the emulated CPU budget; these results do not replace normal-SNES timings.
Each profile starts fresh from the same scripted setup. Its Chapter6 controls restore a common
section-start snapshot within that profile. Timing changes can alter encounter trajectories,
so this is a scenario comparison rather than an identical instruction-by-instruction replay.
All44 benchmark cases have zero late DMA, PPU range/time overflow and late highway commits.
Max approaches display refresh in these tests, but does not achieve steady60 gameplay updates/sec.
These rates are averages, not guaranteed minimums or full-campaign compatibility certification.
Display refresh remains60.0988Hz. No ROM modifications or30Hz cap are used.

Core setting: Reduce Slowdown > Disabled / Light / Compatible / Max.
ROM SHA256: 74965b3ea8e4c8bdd1ee5574dfa52edcc099a653a14225de58804854b0483c36
Core SHA256: a7995f01a20fd7a54ded76cb653e9490fb32d5a0288b9642f832e978c03e6d27
