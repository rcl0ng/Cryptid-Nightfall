# v1.0 enemy and boss artwork - Revision B

[Download the revised 67-page PDF](Cryptid-Nightfall-v1.0-Enemy-and-Boss-Art-Approval-Revision-B.pdf)

This revises the **first v1.0 approval PDF**, not an earlier game build. Character
identities, original walking/flying artwork, chapter allowances, page order and
bookmarks are retained. 48 movement regions were compared pixel-for-pixel with
the original v1.0 PDF and match exactly. Pages 2, 4, 5 and 6 also match entirely.

Only the requested revisions are changed:

- Projectile preparation and release face the player, with two turn-in poses
  before setup. Shots travel toward the camera; no sideways tracer is baked
  into the body art.
- Regular enemy lunges raise arms/hands fully overhead before a ferocious
  forward strike. Other creatures raise their appropriate claws, forelegs,
  wings or talons.
- Regular body-death drawings are removed. Existing green/red splats and
  explosions handle regular deaths. Shooter-only enemies keep no lunge bank.
- UFO melting is removed. The PDF shows the existing v0.9.9 sideways crash,
  wreck and secret entrance, captured from the unchanged published ROM.
- Human Vesper melting is replaced by an 8-pose collapse ending lying down.
- Vesper sequence: HP depleted -> collapse/lie down -> apparent defeat screen
  -> player's trigger pull -> reveal dialogue -> rise from lying and transform
  into Vesperoth -> second fight. The revised 16-frame transition starts lying
  down and shows him pushing up, kneeling and standing before mutation finishes.
- Other bosses and final Vesperoth retain the approved vertical melting/smoke.
- Ordinary boss lunges remain removed from the plan. Failed targets trigger
  the sweep, the crab's forward-perspective projectile fan or the UFO beam.

Key pages retain their original numbering:

| Section | Pages |
|---|---:|
| Clickable contents | 2 |
| All regular enemies | 7-42 |
| Highway variants | 43-46 |
| Sand crab | 53-54 |
| UFO beam / existing crash and entrance | 57-58 |
| Human Vesper / collapse | 59-60 |
| Vesperoth | 61-62 |
| Lying-to-rising Vesper-to-Vesperoth transition | 63-65 |
| Existing death / projectile effects | 66 |

**Artwork approval only; no v1.0 ROM has been built.** v0.9.9 remains the playable
build. Native palette/tile conversion, animation wiring and game tests follow
artwork approval. The collapse endpoint must be reused as transformation frame 01
in the native build so there is no jump cut between lying and rising.

Validation: 67 pages, 31 contents links, unchanged bookmarks/page order, 48 original
movement regions pixel-identical, no out-of-bounds text. New targeted strips were
visually inspected; selected revised PDF pages were rendered and inspected.
The v0.9.9 ROM checksum remains unchanged. PDF viewport framing does not redraw
or recolor the original movement artwork. Contact-sheet slots remain review pose
budgets, not a claim of a finished native sprite export or measured performance.

[Original edition A PDF](Cryptid-Nightfall-v1.0-Enemy-and-Boss-Art-Approval.pdf) ·
[Revision manifest](ART-REVIEW-v1.0-Revision-B-manifest.json) ·
[Validation](ART-REVIEW-v1.0-Revision-B-validation.json)

PDF SHA256: `6952f3a14227f9a37d6487ef77292a776834fcaec8611bd22b0449f8e48a147b`
