# v1.0.1a to v1.0.1b gameplay throughput

| Scenario | A Normal | B Normal | Change | A Max | B Max |
|---|---:|---:|---:|---:|---:|
| Chapter1 field | 25.64 | 23.04 | -10.1% | 53.39 | 53.19 |
| Chapter7 field | 27.45 | 26.14 | -4.8% | 56.89 | 55.09 |
| Boss, no firing | 39.57 | 42.07 | +6.3% | 57.09 | 57.09 |
| Field, co-op MG | 24.99 | 24.84 | -0.6% | 54.49 | 54.64 |
| Highway route, co-op Laser | 21.84 | 20.08 | -8.1% | 54.19 | 47.63 |
| Final boss, co-op MG | 28.55 | 28.55 | +0.0% | 57.09 | 57.09 |
| Chapter6 control, no firing | 25.64 | 23.94 | -6.6% | 55.49 | 55.29 |
| Chapter6 control, co-op Laser | 22.24 | 19.78 | -11.1% | 55.04 | 52.34 |
| Chapter6 control, co-op Rocket | 26.14 | 24.19 | -7.5% | 54.59 | 53.54 |
| Chapter6 control, Laser + Rocket | 23.69 | 23.24 | -1.9% | 55.19 | 53.34 |
| Chapter6 control, co-op Shotgun | 25.04 | 23.59 | -5.8% | 54.34 | 54.54 |

Bounded scenario averages, not identical encounter replays or guaranteed minimums.
B adds per-HP score accounting and two bounded floating number slots; their work has a cost.
Cached popup drawing and native decimal HUD formatting reduce repeated text work.
Some field/highway cases are slower than A. Boss idle improves; MG remains close to A.
All44 B benchmark cases pass late DMA, PPU range/time overflow and late highway commit checks.
Normal timing does not reach steady30 or60 gameplay updates/sec. Display refresh remains60.0988Hz.
Max increases the emulated CPU budget; it is reported separately from normal SNES timing.
Actual physical Wiimotes, vJoy, VirtualHere and RetroBat networking were not available to test.

ROM SHA256: 1338247c8ba03b18c78ab2ac31e9d47ffa62520b44746b3a62b6fe417434131e
