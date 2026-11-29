# v0.0.1a1 WIP package checkpoint

A Windows RetroBat test package is being uploaded at the creator's explicit request before the remaining release checks are complete. The core and title identify this build as v0.0.1a1. This is a separate native Plus build; the SNES main branch is preserved.

# Plus v0.0.1 progress checkpoint — 29 November 2026

This checkpoint preserves current development; it is not a completed release. No finished Plus package has been published.

## Implemented

- Native 1920×1080 libretro renderer and fixed 60 Hz mechanics; no SNES CPU or graphics emulation.
- New backgrounds, enemy/boss art, expanded movement/attack poses, sweeps, a 48-key Vesper transformation and five ending paintings.
- Original musical themes with sampled stereo instrumentation, a spacious new Blackwood arrangement and fast Vesperoth track.
- Two independent absolute-aim hybrid controllers, five-shot MG behavior, shared health rules and the original stage rosters.
- Named scrolling case files beyond the original three slots; persistent leaderboard via Select/Minus on the title.
- New stage crate layouts, badge crates with 0/2/3 target rules, touching target rings/countdowns, no health in Chapters 1–2, and weapon-pickup admission checks.
- Ground-depth scaling and sorting; this is receiving additional input and visual checks.
- One desperation challenge per boss/form at approximately 20% remaining HP. It has an 18-refresh live target window and deals one HP per player on the resulting sweep, subject to existing invulnerability rules. Ordinary target tiers remain in place.

## Verified so far

The controller regression suite created and reopened six named case files through the UI. Both players passed independent aim, five-shot MG exhaustion, immediate pistol firing, and reload checks. Health and weapon-reservation rules, final-arena crate removal, badge countdowns and last-target collection, and save-state integrity passed.

All eight normal boss scenarios reached live targets, timed out into a sweep, restored their ordinary poses, and dealt equal damage to the two players. The Vesper collapse/trigger gate, completed transformation, dedicated music switch, and UFO-to-entrance/complete transition passed the scenario tests. Visual corrections and the new desperation tests are still being checked across all bosses.

Linux and Windows x64 cores compile. The Windows DLL statically links the compiler/thread runtime and imports only standard Windows system libraries. Windows runtime and physical Wiimote/network testing have not been performed here.

## User's eight release checks

1. **Checked:** match background horizons and composition to the originals. Original backgrounds were decoded for side-by-side review, and twelve field paintings were revised.
2. **Pending:** verify shared ground placement, scale and scrolling for enemies, covers, crates and loose rewards in every stage.
3. **Reopened:** the first cryptid-lineup title was rejected. A replacement follows the original poster composition, extended to 16:9; in-game verification is underway.
4. **Pending:** finish visual boss, recoil, sweep, transformation, transparency and highway-entrance checks, including the new desperation challenge.
5. **Pending:** full campaign/ending/checkpoint/credit/save-persistence coverage.
6. **Pending:** final aiming, alpha-hitbox, area-weapon and pickup checks after perspective changes.
7. **Pending:** complete render/audio/mechanics performance measurements against the 60 Hz target.
8. **Pending:** final Windows/RetroBat packaging, updated guide, checksums and published download.

Authored animation keys and runtime interpolation are separate: ordinary loops use base and in-between art, boss sweeps currently have 24 painted keys with smooth native motion, and the Vesper transformation has 48 painted keys. The UFO beam is drawn natively to avoid a rectangular beam-image backdrop.

Recent a1 changes: the title now uses the original poster composition, extended to16:9; seven sprite sheets received alpha/padding repairs; regular boss defeat width is held fixed during vertical melting; Vesper keeps his prone/rise sequence and the UFO keeps its crash. These visual changes are not yet through the complete final test pass.
