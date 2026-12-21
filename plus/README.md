# Cryptid Nightfall Plus v0.4 — campaign test candidate

The complete seven-chapter game uses the preserved SNES v1.0.3 mechanics with native HD rendering and audio. Read [the progress report](docs/PROGRESS.md) and [verification report](docs/VERIFICATION.md) for measured checks and target-hardware limitations.

## Build

The checked-in runtime artwork and Ogg music are sufficient to build and run the core. Python 3 generates the native C translation unit; a C99 compiler and standard math library build it.

```sh
make
```

This creates `build/cryptid_nightfall_plus_libretro.so`. Load `CryptidNightfallPlus.game` with that core; keep the adjacent `assets` directory. Output is 1920×1080 XRGB8888, simulation is fixed at 60 Hz, and audio is 48 kHz stereo. Sustaining real time depends on the frontend and machine; see the verification report for Linux CPU timings.

For Windows x64, install MinGW-w64 and run `make windows`. Set `MINGW_CC` if the compiler has a different name. A RetroBat folder with the core, marker and assets will be provided with the finished build.

## Controllers

Select **Wiimote IR Hybrid (left analog + buttons)** for both ports. The core uses the full shared screen for both players. Plain RetroPad device selection also accepts absolute left-stick coordinates. An explicit relative-aim device and standard libretro light guns are supported separately.

| Input | Action |
|---|---|
| Left analog X/Y | Absolute full-screen aim |
| RetroPad B | Trigger / accept |
| RetroPad A | Reload / back |
| Start | Begin / pause; P2 joins during solo play |
| Select / Minus | Leaderboard on title; menu/back elsewhere |
| D-pad | Menu, case-file and name-keyboard navigation |

This matches the user's Lichtknarre → vJoy → VirtualHere → RetroBat setup at the libretro input boundary. Physical controllers and network latency still need testing on that setup.

## Source and assets

- `reference/snes-v1.0.3`: preserved mechanics and binary geometry metadata.
- `src`: native adapters, renderer, audio, case files and leaderboard.
- `tools/port.py`: reproducible translation and an explicit override manifest.
- `assets/source`: original new painted artwork.
- `assets/art`: JPEG color plus lossless PNG alpha runtime textures.
- `assets/music`: 48 kHz stereo Ogg arrangements and effects.
- `qa`: headless host, controller regressions, boss scenarios and captures.

Rebuilding artwork requires Pillow, NumPy and SciPy: `make assets`. Rebuilding music additionally needs FluidSynth, FluidR3 GM and FFmpeg. The generated runtime files are included, so those tools are not required for normal code builds.

See [third-party notices](docs/THIRD-PARTY.md), [FluidR3 license](docs/FluidR3-GM-LICENSE.txt), and [font license](docs/DejaVu-LICENSE.txt).

The final Linux QA core passed **1,114 gameplay/UI checks**; see the verification report for full scope, CPU timings and platform limits.

The v0.4 changes are listed in [CHANGELOG-v0.4.md](docs/CHANGELOG-v0.4.md), with the revised [Chapter 7 sprite guide](docs/CHAPTER7-ENEMY-SPRITE-GUIDE-v0.4.pdf) and [original scene map](docs/SCENE-MAP-v0.2.json).
