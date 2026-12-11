# CPU overclock benchmarks - v1.0.0e

Completed gameplay updates/sec; same ROM and supplied snes9x_ir_gun core.
Normal = CPU overclock disabled. Light/Compatible/Max use snes9x_overclock_cycles.

| Scenario | Normal | Light | Compatible | Max |
|---|---:|---:|---:|---:|
| Chapter1 field | 21.94 | 25.74 | 31.95 | 51.79 |
| Chapter7 field | 20.83 | 24.94 | 30.05 | 48.28 |
| Chapter7 boss, no fire | 27.14 | 31.75 | 51.48 | 55.49 |
| Chapter1 co-op MG | 22.84 | 25.04 | 35.26 | 51.99 |
| Highway route sample, co-op Laser | 20.03 | 22.94 | 29.65 | 46.08 |
| Final boss, co-op MG | 26.79 | 27.34 | 41.62 | 55.49 |
| Chapter6 control, no fire | 22.74 | 26.14 | 29.65 | 54.79 |
| Chapter6 control, co-op Laser | 20.03 | 22.39 | 29.60 | 46.83 |
| Chapter6 control, co-op Rocket | 23.94 | 26.09 | 31.15 | 54.69 |
| Chapter6 control, Laser + Rocket | 23.29 | 26.84 | 30.40 | 54.94 |
| Chapter6 control, co-op Shotgun | 22.84 | 25.64 | 32.25 | 51.89 |

Overclocking increases the emulated CPU budget; these results do not replace normal-SNES timings.
Each profile starts fresh from the same scripted setup. Its Chapter6 controls restore a common
section-start snapshot within that profile. Timing changes can alter encounter trajectories,
so this is a scenario comparison rather than an identical instruction-by-instruction replay.
All44 benchmark cases have zero late DMA, PPU range/time overflow and late highway commits.
Max approaches display refresh in these tests, but does not achieve steady60 gameplay updates/sec.
These rates are averages, not guaranteed minimums or full-campaign compatibility certification.
Display refresh remains60.0988Hz. No ROM modifications or30Hz cap are used.

Core setting: Reduce Slowdown > Disabled / Light / Compatible / Max.
ROM SHA256: 085f4c6bcbe8462b150b062fcd9ebce8830e5a8e14c5d40ea62812e894611e16
Core SHA256: a7995f01a20fd7a54ded76cb653e9490fb32d5a0288b9642f832e978c03e6d27
