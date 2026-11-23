# v1.0.2 to v1.0.3 gameplay throughput

| Scenario | v1.0.2 Normal | v1.0.3 Normal | Change | v1.0.2 Max | v1.0.3 Max |
|---|---:|---:|---:|---:|---:|
| Chapter1 field | 24.34 | 24.24 | -0.4% | 53.69 | 53.29 |
| Chapter7 field | 26.94 | 26.04 | -3.3% | 55.79 | 50.88 |
| Boss, no firing | 39.87 | 38.46 | -3.5% | 57.09 | 57.09 |
| Field, co-op MG | 24.39 | 24.44 | +0.2% | 54.54 | 53.74 |
| Highway route, co-op Laser | 21.79 | 21.94 | +0.7% | 49.63 | 50.23 |
| Vesper, co-op MG | 28.20 | 28.10 | -0.3% | 57.04 | 57.14 |
| Chapter6 control, no firing | 24.94 | 24.44 | -2.0% | 55.29 | 55.39 |
| Chapter6 control, co-op Laser | 21.34 | 21.39 | +0.2% | 53.79 | 47.58 |
| Chapter6 control, co-op Rocket | 24.84 | 23.99 | -3.4% | 54.04 | 52.59 |
| Chapter6 control, Laser + Rocket | 23.54 | 19.98 | -15.1% | 54.74 | 54.04 |
| Chapter6 control, co-op Shotgun | 24.14 | 20.63 | -14.5% | 52.84 | 54.64 |

Bounded scenario averages, not identical encounter replays or guaranteed minimums.
Native full shields/cross rings avoid recurring badge tile DMA; stage3-7 pacing is faster.
No global update-rate cap or reduced actor limit was introduced.
Throughput varies by scenario; tables retain slower cases as well as improvements.
All44 current benchmark cases pass late DMA, PPU range/time overflow and late highway commit checks.
Normal timing does not reach steady30 or60 gameplay updates/sec. Display refresh remains60.0988Hz.
Max increases the emulated CPU budget; it is reported separately from normal SNES timing.
Actual physical Wiimotes, vJoy, VirtualHere and RetroBat networking were not available to test.

## Actual Vesperoth ordinary attack pressure

Agent co-op, 1200 display refreshes (about 20 seconds), invulnerable agents, no firing.
Target challenges disabled only in this isolated fixture. Vesperoth HP increases15%; player damage is unchanged.
The historical final MG scenario above is human Vesper; this fixture tests the mutant form.

| Profile / HP | v1.0.2 cycles | New cycles | v1.0.2 projectiles | New projectiles | v1.0.2 updates/s | New updates/s |
|---|---:|---:|---:|---:|---:|---:|
| Normal / full | 6 | 6 | 12 | 12 | 31.90 | 32.05 |
| Normal / low | 6 | 6 | 20 | 21 | 30.55 | 30.40 |
| Max / full | 8 | 8 | 18 | 18 | 55.64 | 55.64 |
| Max / low | 9 | 9 | 30 | 30 | 55.09 | 55.09 |

Separate Veteran low-HP checks require continued projectile attacks at both Normal and Max.

ROM SHA256: 74965b3ea8e4c8bdd1ee5574dfa52edcc099a653a14225de58804854b0483c36
