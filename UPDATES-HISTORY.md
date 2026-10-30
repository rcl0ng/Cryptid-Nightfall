# Gameplay updates per second - v1.0.0d

Supplied core, normal SNES CPU timing, no overclock. Display refresh is60.0988Hz.

| Version | Chapter1 field | Chapter7 field | Boss no fire | Field co-op MG | Highway co-op MG | Final co-op MG |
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

These are measured bounded scenarios, not identical frame-for-frame replays or guaranteed minimums.
Historical numbers are archived measurements; unmeasured versions are omitted rather than estimated.
Large sweeps use bounded transfers. This build does not reach steady30 or60 gameplay updates/sec.
The engine still accounts for elapsed display refreshes when updating movement and timers; no30Hz cap was added.

## Chapter6 controlled loadouts

| Loadout | v0.9.9 | v1.0.0d |
|---|---:|---:|
| No firing | 28.25 | 23.44 |
| Two lasers | 25.14 | 20.68 |
| Two rocket launchers | 27.70 | 26.34 |
| Laser + rocket | 27.09 | 23.49 |
| Two shotguns | 27.04 | 24.59 |

Within each ROM, loadouts restore the same section-start savestate; large magazines and invulnerability sustain the test. Laser held; rocket/shotgun triggers3 refreshes on,7 off. Moving aim is unchanged.
All current benchmark cases require zero late DMA, PPU range/time overflow and late road commits.

ROM SHA256: 005c9ee48d4dfdfbf1edee1d23504e8fb8b72b0f5978e6c59a583f20f7f5d4a7
