# Cryptid Nightfall Plus v0.3

- Enemy 04 walking cells 4-7 are normalized to the same facing as 0-3 in both base and in-between banks, before runtime bounds and alpha-hit sampling. Full cycles mirror correctly for left/right travel.
- Ground movement is scaled to body size, and walk pose progression follows actual distance. Flying cycles retain a separate steady wing cadence. The approved guard baseball slide remains.
- Bosses plant during casts, recovery, target challenges and recoil. Walking advances in smooth native pixels with a distance-driven pose cycle. Recovery uses its dedicated art without two-frame neutral flashes; casts and recoil have readable minimum holds.
- Target breathing is a subtle two-second upper-torso deformation with interpolated sampling; lower body, feet, hit geometry and targets remain anchored. UFO targets use an emitter pulse and hover.
- The UFO charges its emitter, then sends a bright beam across the screen. Sweep damage follows the last visibly rendered beam crossing each player's lane. Triple rings remain a separate compact shootable volley, with a distinct concentric impact cue.
- The third-badge crate remains visible during boss target challenges and sweeps. Opening during a boss challenge queues the badge countdown until the boss task ends. The last of three targets still collects it; Chapter 7 uses Vesperoth.
- Boss HP is 125/130/135/145/155/165/175 percent of the v0.2 base by chapter, in Rookie, Agent and Veteran and solo/co-op. Target-success damage uses the pre-endurance base so the bigger HP bar produces longer fights.
- Chapter pressure progresses from easy Chapters 1-3 to medium Chapter 4 and increasingly busy Chapters 5-7. Encounter quotas, spawn/attack spacing and overlap scale on top of each mode. Original enemy/weapon allowances, shared health, credits, continues and original sound edits remain.
- Title, core and package share version 0.3. Creator credit is exactly RC Long.

See VERIFICATION.md for automated results, actual moving captures, measured CPU timings and Windows/hardware testing limits.
