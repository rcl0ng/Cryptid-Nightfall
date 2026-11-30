# Third-party components

`src/libretro.h` is the libretro API header, distributed under its own license in the header.

`src/stb_image.h` and `src/stb_vorbis.c` are from the stb project, revision `5736b15f7ea0ffb08dd38af21067c314d6a3aae9`. Their public-domain/MIT dual license is included in each source file.

The music uses the project's original Nightfall compositions. Full-resolution instrument samples are rendered offline with FluidSynth and FluidR3 GM. FluidSynth is not linked into the core. The applicable FluidR3 license/attribution is bundled with the package.

New artwork was generated for this project from the user's approved Type A direction and original character references. Generated source art and runtime asset derivatives are identified separately in the asset manifests.

Local stb integration changes: speaker-position macros from stb_vorbis are undefined after inclusion to avoid Windows header collisions. The PNG tRNS check explicitly rejects channel counts above three before writing the three-channel transparency array.

The v0.1a player and enemy hit effects adapt the original game recordings. `SOUND-CREDITS.txt` retains individual freesound.org authors, source links and CC0/CC BY licenses; this file is bundled in the RetroBat package. The in-game credit is SFX: freesound.org. The DejaVu Serif Bold font uses the bundled DejaVu license.
