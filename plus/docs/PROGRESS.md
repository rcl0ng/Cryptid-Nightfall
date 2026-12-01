# Cryptid Nightfall Plus v0.2 progress

The complete campaign test candidate includes all approved v0.2 gameplay, artwork, sound and case-creation changes. See CHANGELOG-v0.2.md for the itemized list. The original SNES main branch remains unchanged.

## Completed

- Corrected guard artwork and the approved feet-first baseball slide; direction-aware movement, fully offscreen entries and opposing highway co-op arrivals.
- Continuous native-anchor lunges, completed water reveal, no lower puddle semicircle, and no water entries outside 3-1.
- Stable boss foot registration, body-anchored target markers, no stray gold marker and higher projectile pressure.
- Correct small saucer art and tighter three-ring volleys; all rings remain independently shootable.
- Half-HP boss crate for Badge 3, three perimeter targets and collection on the last hit. Chapter 7 uses Vesperoth. Stage 1/2 keep badges 1/2.
- Larger shared health pickups with one-third / one-half max-HP recovery, capped for living agents; none in Chapters 1-2.
- Original weapon, player-damage and enemy sound edits. MG keeps five shots and five reports per burst.
- SNES-referenced conversation and ending artwork, exact scene map, Chapter 6 crashed-UFO/hidden-entrance conversation and speaker line breaks.
- Random initial case-name suggestion, no immediate repeat and no x/50 counter. D-pad browsing/custom typing retained.
- All 616 automated gameplay/UI checks passed, including actual trigger-driven boss badges and the complete UFO defeat-to-dialogue route.
- Windows x64 release DLL cross-built without the QA fixture exports. The full guide is 47 pages; the corrected Chapter 7 guide is 9 pages. Both PDFs were rendered and inspected.

## Final distribution checks

The finished package is validated against its actual asset set, all fourteen field sections, all boss forms and every chapter conversation. See VERIFICATION.md and the SHA256 sidecar for final distribution details and Linux CPU measurements.

## Creator playtest

Windows/RetroBat runtime, physical Lichtknarre/vJoy Wiimotes over VirtualHere, audio/presentation pacing on the target PC and a human campaign playthrough remain to be tested on the creator's setup. Automated scenario checks shorten encounters and cannot replace that playthrough. Preserve the named-case save directory when updating; development savestates can become incompatible.
