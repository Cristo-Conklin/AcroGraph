# AcroGraph — collaboration, notation and visual verification

2026-12-15 · Proposed next development sprints. This is a roadmap, not a change to the canonical database, grammar or rotation engine.

## P0 — Make collaboration maintainable

- [x] Contributor Studio beta: local profile, single/batch submissions, JSON/Issue/email interchange and deterministic intake.
- [x] First real Attitude export; existing-machine conflict detected and a maintainer proposal retargeted to `site_machine_attitude` without changing the submitted notation. The proposal is reviewable; semantic integration remains pending.
- [x] Main-branch ruleset created (maintainer report); enforcement still to be verified.
- [ ] Run SHA256 integrity, standalone/embedded Studio synchronization and contribution intake unit tests on every PR to main. Once the first successful run is visible, require the `AcroGraph validation` check in the ruleset. No mandatory external service or Copilot review.
- [ ] Suggest an existing machine or alias match as a variant, with an explicit choice; do not silently retarget. Preserve submitted source, credits, reference URLs and author roles. Support review-side correction and export of a deterministic PR package (files, manifest, diff, test receipt and PR description).
- [ ] Review Ivo's preferred workflow (web, GitHub Desktop, fork, local export). Keep the live site on main; work on separate branches and review before merge. A local profile is not repository write authorization.
- [ ] Separate evidence intake from semantic graph integration; regenerate derived CSV and embedded data only from accepted records. Test grouped machine/variant selection, Free Fly, Autopilot and Studio. Do not mark the evidence PR as an active movement-graph update.

## P1 — Pose families, modifiers and notation options

Design hypothesis: a pose name should identify a reusable pose family, not necessarily a rigid orientation or a unique contact state. Distinguish:

- Base pose or family ID, original source name and aliases.
- Explicit and implicit modifiers: side/hand/foot, mono/bilateral support, inside/outside, alignment, orientation and contact state. Missing does not mean neutral or known.
- Reference frame: world, flyer-local, base-relative and, if needed, a defined contact frame. Record axis conventions and rotation order; an axis label is not a permanent absolute property of a pose.
- Execution path: ordered occurrences, transforms, contacts and possible intermediate states. A pose occurrence may differ from the same named family elsewhere.
- Notation dialect: preserve original expression, author, source, version and unresolved tokens. Offer multiple display/entry modes (Ivo, THAG/Guru shortcuts, Alysa and AYI, subject to source review). Do not impose one practitioner's shorthand or silently expand another's. Keep engine representation separate from the authored notation.

Keep alternative notations of one execution distinct from alternative executions of a machine. In the picker, group by machine family, then select execution and notation independently where a mapping is established. Unknown mappings remain explicit; AI-derived alternatives are candidates rather than source transcriptions.

### Regression / discussion cases

| Case | What to investigate |
| --- | --- |
| RIS in Frontisserie vs Ballerina | Same named pose with potentially different orientation/range of motion. Compare Ivo's `Z aligned` convention with explicit reference frames and implicit modifiers. No equivalence asserted. |
| BB / mono BB / `RIBB L (Z)` | Determine whether existing BB plus side, support and alignment modifiers can represent the occurrence. Preserve the authored token; do not require a separate canonical pose merely to accept notation. |
| MST L/R vs 4 Step | Maintainer reports a direct L/R representation versus a route through Star. Compare compact notation, explicitly expanded intermediate states and actual execution variants. The archived v0.11.7 4 Step formula is `MS R [X/2] MRS2F L [0] MRST R [X/4] IBB L (Z) [X/4] MS R`; this alone does not establish equivalence to MST. Recover the exact MST source and conventions before making a mapping. |
| Front Bird / inside defaults; lateral bird vs side bird | Recover THAG shorthand rules and D. Scott source distinctions; do not invent definitions or assume that a side label fixes a world axis. |

### Visual verification gate

- [ ] Show source notation alongside expanded symbolic trace and rendered states; visibly distinguish authored, implicit/inferred, and unresolved intermediates. Allow optional expanded/compact views rather than forcing extra symbols into every formula.
- [ ] For each proposed equivalence compare pose families, initial/end frames, orientation trajectories (rotation order, SO(3) matrices/quaternions with tolerances), and intermediate occurrences. Compare contacts where known; mark unknown otherwise.
- [ ] Add fixtures for equal endpoints but different routes, noncommuting rotations, frame changes, left/right variants and a named pose with multiple orientations. Keep the existing renderer and ordered/compound modes as regression targets.
- [ ] Practitioner review against referenced execution videos/timecodes or other approved source evidence. Rendering can verify a specified geometric model, not prove physical execution, balance or safe contact. Record limitations and provenance.

## P2 — Knowledge integration and learning

- [ ] Inventory Alysa, AYI, AcrobatIvo and THAG sources, exact notation/shortcut conventions, examples, creator/notator/performer/media credits and reuse terms before importing. No unverified equivalence or blanket grant.
- [ ] Add independent notation preference in Studio/Academy and an optional side-by-side comparison. Preserve the original expression on export and round-trip; unknown modifiers must survive.
- [ ] Guru Academy: THAG/Guru Shorts, full source explanations, optional hints, and source links; compare recognition of pose, formula and graph without claiming physical competence.
- [ ] Stable machine/variant/notation deep links, Orb previews and sharing; later articulated joint/contact models for AcroBot.

**Acceptance gate:** no silent change of existing formulas, pose IDs, active graph routes or license terms. Review one real case at a time; keep the original evidence and the normalized candidate separately. These items extend the existing [roadmap](ROADMAP.md).
