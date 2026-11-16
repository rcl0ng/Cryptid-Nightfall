# v1.0.1b to v1.0.2 gameplay throughput

| Scenario | B Normal | v1.0.2 Normal | Change | B Max | v1.0.2 Max |
|---|---:|---:|---:|---:|---:|
| Chapter1 field | 23.04 | 24.34 | +5.6% | 53.19 | 53.69 |
| Chapter7 field | 26.14 | 26.94 | +3.1% | 55.09 | 55.79 |
| Boss, no firing | 42.07 | 39.87 | -5.2% | 57.09 | 57.09 |
| Field, co-op MG | 24.84 | 24.39 | -1.8% | 54.64 | 54.54 |
| Highway route, co-op Laser | 20.08 | 21.79 | +8.5% | 47.63 | 49.63 |
| Vesper, co-op MG | 28.55 | 28.20 | -1.2% | 57.09 | 57.04 |
| Chapter6 control, no firing | 23.94 | 24.94 | +4.2% | 55.29 | 55.29 |
| Chapter6 control, co-op Laser | 19.78 | 21.34 | +7.9% | 52.34 | 53.79 |
| Chapter6 control, co-op Rocket | 24.19 | 24.84 | +2.7% | 53.54 | 54.04 |
| Chapter6 control, Laser + Rocket | 23.24 | 23.54 | +1.3% | 53.34 | 54.74 |
| Chapter6 control, co-op Shotgun | 23.59 | 24.14 | +2.3% | 54.54 | 52.84 |

Bounded scenario averages, not identical encounter replays or guaranteed minimums.
Small score graphics and compact badge arcs replace temporary background text/map edits.
No global update-rate cap or reduced actor limit was introduced.
Throughput varies by scenario; tables retain slower cases as well as improvements.
All44 current benchmark cases pass late DMA, PPU range/time overflow and late highway commit checks.
Normal timing does not reach steady30 or60 gameplay updates/sec. Display refresh remains60.0988Hz.
Max increases the emulated CPU budget; it is reported separately from normal SNES timing.
Actual physical Wiimotes, vJoy, VirtualHere and RetroBat networking were not available to test.

## Actual Vesperoth ordinary attack pressure

Agent co-op, 1200 display refreshes (about 20 seconds), invulnerable agents, no firing.
Target challenges disabled only in this isolated fixture. HP and player damage are unchanged.
The historical final MG scenario above is human Vesper; this fixture tests the mutant form.

| Profile / HP | B cycles | New cycles | B projectiles | New projectiles | B updates/s | New updates/s |
|---|---:|---:|---:|---:|---:|---:|
| Normal / full | 4 | 6 | 5 | 12 | 39.06 | 31.90 |
| Normal / low | 5 | 6 | 10 | 20 | 37.46 | 30.55 |
| Max / full | 6 | 8 | 6 | 18 | 57.09 | 55.64 |
| Max / low | 6 | 9 | 14 | 30 | 56.64 | 55.09 |

Separate Veteran low-HP checks require continued projectile attacks at both Normal and Max.

ROM SHA256: db32dae4a82b6aed8564edf9313c30440e3a89bd18ef8c6b01cff21031e7d6ae
