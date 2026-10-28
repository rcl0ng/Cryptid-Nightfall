# Gameplay update history - v0.9.89

Completed gameplay updates/sec; default supplied-core CPU timing, no overclock.

| Version | Chapter 1 field | Chapter 7 field | Boss, no sustained fire | Field, co-op MG | Highway, co-op MG | Final boss, co-op MG |
|---|---:|---:|---:|---:|---:|---:|
| 0.9.8 | 9.72 | 8.71 | 10.62 | — | — | — |
| 0.9.82 | 21.94 | 20.03 | 27.95 | 19.88 | 13.97 | 25.14 |
| 0.9.85 | 30.95 | 29.75 | 52.39 | 26.79 | 22.24 | 30.55 |
| 0.9.87 | 31.55 | 29.85 | 51.48 | 25.34 | 24.49 | 31.15 |
| 0.9.88 | 31.05 | 29.95 | 51.28 | 28.65 | 25.04 | 33.10 |
| 0.9.89 | 31.05 | 29.95 | 51.28 | 28.65 | Not allowed | 32.85 |

## Chapter 6 controlled weapon tests

Each loadout restores the same section-start snapshot within that ROM. Same moving aim.
Lasers are held; rocket triggers pulse 3 refreshes on / 7 off. Invulnerability and large test
magazines keep the stress case active. These are loadout scenarios, not an identical weapon comparison.

| Chapter 6 loadout | 0.9.88 control | 0.9.89 |
|---|---:|---:|
| No firing | 28.25 | 28.25 |
| Two lasers | 25.14 | 25.14 |
| Two rocket launchers | 27.70 | 27.70 |
| Laser + rocket launcher | 27.09 | 27.09 |
| Two MGs (parent control only) | 24.99 | Not allowed |

The allowed loadouts have the same measured rates on both ROMs. This build changes
which weapons are available; it does not optimize the renderer. Rockets fire less often,
so they do less per-shot work per second. No firing still falls below steady 30.

Normal Chapter 6 MG candidates alternate Laser/Rocket replacements. Shotgun remains allowed.
An old Chapter 6 MG boss checkpoint becomes a Laser with proportional ammo (80 MG ->40 Laser).
Trainer remains rocket-only and Chapter 6 remains flying-only.

Historical fixtures share scenario scripts, but encounter timing varies. Missing measurements
are not estimated. The Chapter 6 MG column is not replaced with a laser number.
Steady30/40/60 gameplay updates/sec is not achieved across all cases.
Display refresh remains about 60.10 Hz; this build does not impose a 30 Hz cap.

Current ROM SHA256: f3b7fd257ba8f9f7ddea128ae16a1203ad72ad3e70b883735b8db026082bef8d.
