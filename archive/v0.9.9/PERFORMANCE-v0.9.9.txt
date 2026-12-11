# Gameplay update history - v0.9.9

Completed gameplay updates/sec, supplied core default CPU timing, no overclock.

| Version | Chapter 1 field | Chapter 7 field | Boss, no sustained fire | Field, co-op MG | Highway, co-op MG | Final boss, co-op MG |
|---|---:|---:|---:|---:|---:|---:|
| 0.9.8 | 9.72 | 8.71 | 10.62 | — | — | — |
| 0.9.82 | 21.94 | 20.03 | 27.95 | 19.88 | 13.97 | 25.14 |
| 0.9.85 | 30.95 | 29.75 | 52.39 | 26.79 | 22.24 | 30.55 |
| 0.9.87 | 31.55 | 29.85 | 51.48 | 25.34 | 24.49 | 31.15 |
| 0.9.88 | 31.05 | 29.95 | 51.28 | 28.65 | 25.04 | 33.10 |
| 0.9.89 | 31.05 | 29.95 | 51.28 | 28.65 | Not allowed | 32.85 |
| 0.9.9 | 31.05 | 29.95 | 51.28 | 28.65 | Not allowed | 33.10 |

## Chapter 6 controlled loadouts

| Loadout | 0.9.89 control | 0.9.9 |
|---|---:|---:|
| No firing | 28.25 | 28.35 |
| Two lasers | 25.14 | 25.24 |
| Two rocket launchers | 27.70 | 27.45 |
| Laser + rocket launcher | 27.09 | 27.55 |
| Two shotguns | 27.34 | 27.40 |

Each loadout restores the same section-start snapshot within that ROM. Aim movement is the same.
Laser/MG held; shotgun/rocket trigger3 refreshes on,7 off. Large test magazines and invulnerability
sustain the fixture. Sprite timing and encounter trajectories vary between versions. These are
scenario measurements, not identical instruction-by-instruction replays or guaranteed minimums.
Buckshot adds bounded work only on shotgun shots plus its existing-slot impact rendering.
This is a gameplay update, not a performance optimization. Steady30 is not achieved in all scenes.
Display refresh remains about60.10 Hz. There is no new30 Hz cap.
Chapter6 weapon/enemy rules remain unchanged from0.9.89: no MG, flying enemies only.

Current ROM SHA256: b1d61085e83caec4e9c073a4632d6c68decb18ac9f59c0d422eab3a2b080d827
