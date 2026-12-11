# Gameplay updates per second - v1.0.3

Supplied core, normal SNES CPU timing, no overclock. Display refresh is60.0988Hz.

| Version | Ch1 field | Ch7 field | Boss idle | Field co-op MG | Highway MG | Vesper co-op MG |
|---|---:|---:|---:|---:|---:|---:|
| 0.9.8 | 9.72 | 8.71 | 10.62 | - | - | - |
| 0.9.82 | 21.94 | 20.03 | 27.95 | 19.88 | 13.97 | 25.14 |
| 0.9.85 | 30.95 | 29.75 | 52.39 | 26.79 | 22.24 | 30.55 |
| 0.9.87 | 31.55 | 29.85 | 51.48 | 25.34 | 24.49 | 31.15 |
| 0.9.88 | 31.05 | 29.95 | 51.28 | 28.65 | 25.04 | 33.10 |
| 0.9.89 | 31.05 | 29.95 | 51.28 | 28.65 | Not allowed | 32.85 |
| 0.9.9 | 31.05 | 29.95 | 51.28 | 28.65 | Not allowed | 33.10 |
| 1.0.0a | 28.05 | 26.64 | 55.69 | 26.44 | Not allowed | 36.21 |
| 1.0.0b | 26.14 | 23.94 | 41.47 | 25.14 | Not allowed | 28.70 |
| 1.0.0c | 25.94 | 23.54 | 27.14 | 26.14 | Not allowed | 26.89 |
| 1.0.0d | 22.94 | 21.64 | 27.04 | 24.79 | Not allowed | 26.94 |
| 1.0.0e | 21.94 | 20.83 | 27.14 | 22.84 | Not allowed | 26.79 |
| 1.0.1a | 25.64 | 27.45 | 39.57 | 24.99 | Not allowed | 28.55 |
| 1.0.1b | 23.04 | 26.14 | 42.07 | 24.84 | Not allowed | 28.55 |
| 1.0.2 | 24.34 | 26.94 | 39.87 | 24.39 | Not allowed | 28.20 |
| 1.0.3 | 24.24 | 26.04 | 38.46 | 24.44 | Not allowed | 28.10 |

These are measured bounded scenarios, not identical frame-for-frame replays or guaranteed minimums.
Historical numbers are archived measurements; unmeasured versions are omitted rather than estimated.
Final co-op MG in earlier tables is human Vesper; actual Vesperoth pressure is measured separately.
Large sweeps use bounded transfers. This build does not reach steady30 or60 gameplay updates/sec.
The engine still accounts for elapsed display refreshes when updating movement and timers; no30Hz cap was added.

## Chapter6 controlled loadouts

| Loadout | v0.9.9 | v1.0.3 |
|---|---:|---:|
| No firing | 28.35 | 24.44 |
| Two lasers | 25.24 | 21.39 |
| Two rocket launchers | 27.45 | 23.99 |
| Laser + rocket | 27.55 | 19.98 |
| Two shotguns | 27.40 | 20.63 |

Within each ROM, loadouts restore the same section-start savestate; large magazines and invulnerability sustain the test. Laser held; rocket/shotgun triggers3 refreshes on,7 off. Moving aim is unchanged.
All current benchmark cases require zero late DMA, PPU range/time overflow and late road commits.

ROM SHA256: 74965b3ea8e4c8bdd1ee5574dfa52edcc099a653a14225de58804854b0483c36
