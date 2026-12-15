# AcroGraph — Roadmap

The v0.11.7 UX candidate is for local evaluation. Checked items are implemented in
the candidate or inherited from the preceding version; they are not a public release
or a complete cross-browser validation.

## v0.11.4 — Release foundation

- [x] Public Resources replaces links to the private research directory.
- [x] Public user guide, contribution templates and roadmap.
- [x] Outward route curves; preserve edge direction, closure and notation.
- [x] Joint email composer with `[AcroGraph]` subject.
- [ ] Review embedded database provenance, rights and public distribution terms.
- [ ] Confirm licensing with each applicable rights holder; bundle the full LNCL text.
- [ ] Review target browsers and GitHub Pages; publish only a reviewed snapshot.

## v0.11.5 — UX / provenance

- [x] Workspaces: Explore, Flyer Studio, Free Fly, Library, Resources.
- [x] Explore: Machines, Poses, Related movements, Transitions, Graph atlas, Query lab.
- [x] Explicit active states for Machine list and expandable Details.
- [x] Visual route builder for machine and sequence drafts; edit/remove pose and T occurrences, undo; retain text notation.
- [x] Filter machine list and transition index by notation assertion author.
- [x] Transition index: full ordered T, components, directed pairs, exact T and missing/unresolved T; preserve rotation frame and dialect.
- [x] Player transport with Previous / Play / Next / Loop / Advanced.
- [x] Free Fly is a separate navigation entry using the same Studio engine.
- [x] Free Fly destination-family filter, route copy, saved-draft delete; existing undo and recall.
- [x] Orb execution selector and share links for unchanged public machine records.
- [x] SVG favicon, public documentation links, contact copy buttons.
- [ ] Complete mobile and accessibility review.
- [ ] Separate independent notation-dialect filter in all relevant views.
- [ ] Render public Markdown as integrated HTML.
- [ ] Complete Free Fly compact game UI (roughly five primary controls; advanced options behind +); route occurrence CRUD and direct articulation editing.
- [ ] Finish player-first CSS, accessible toggle indicators and exports; keep advanced academic controls optional.
- [ ] Promote the visual one-line pose/T builder with direct text entry as an alternative.
- [ ] Test all Studio modes, import/merge, route rendering and shared links on target browsers.

## v0.12 — Pose-to-motion core engine / progressive notation

- [ ] Accept pose-name-only sequences and explicit `[?]` without mandatory rotations.
- [ ] First retrieve exact directed pose-pair + T occurrences from reviewed source records.
- [ ] Rank alternative graph paths, retaining pose identity, side, frame, dialect, provenance and ambiguity.
- [ ] Rank by documented occurrence frequency where appropriate; label graph-derived and geometry-guessed T separately and require review.
- [ ] Support documented implicit pose-side defaults and compare source/destination flyer frames (including nose direction); do not infer a unique physical path from orientation alone.
- [ ] Reuse Free Fly orientation anchors and BFS to propose editable orientation transitions if no exact match exists.
- [ ] Record transition origin separately: author-declared, graph-derived, orientation candidate, unresolved.
- [ ] Never silently replace `[?]` with `[0]` or rewrite authored notation.
- [ ] Preserve candidate and original side by side; add per-transition verification notes.
- [ ] Convert between frame conventions only when the mapping is documented.
- [ ] Separate ordered rotations and compound interpretations; never assume they commute.
- [ ] Add contact and articulation constraints only when supported by evidence.
- [ ] Use the shared core in the player, machine/sequence builder, Free Fly and graph queries.
- [ ] Import/export portable, versioned candidate records.

## Free Fly — Game mode

- [ ] Make render + destination family / pose + current path the default play view.
- [ ] Keep common controls compact; put frame, query, calibration and diagnostics behind Advanced.
- [ ] Permit insertion, removal and replacement of path occurrences with explicit revalidation.
- [ ] Recognize known machine subsequences/cycles as the user flies; preserve exact T and frame requirements.
- [ ] Distinguish exact route matches from pose-only resemblance and BFS hypotheses.
- [ ] Allow users to save a route as a sequence or submit it as a machine candidate.
- [ ] Let users edit articulation interactively without overwriting the reviewed root pose.

## Pose atlas

- [x] Link the 22 THAG basic pose records to the source catalog.
- [ ] Review additional native and paper-derived pose records, variants and root families.
- [ ] Attach reference pictures and URLs with credit and permission.
- [ ] Show the 3D skeleton alongside reference image and articulation dials.
- [ ] Save reviewed articulation states as reusable pose configurations.
- [ ] Improve pose/machine/sequence navigation and reference discoverability.

## Media / sharing / THAG integration

- [ ] Composite Watch/Shell layers into a recording canvas.
- [ ] Add start/stop WebM capture with MediaRecorder and codec detection.
- [ ] Test SVG, WebGL, canvas overlay and synchronized phase capture.
- [ ] Export MP4 where natively supported; otherwise local FFmpeg conversion.
- [ ] Export GIF previews and still PNGs for THAG.
- [ ] Publish Acrobot flight renders and Orb SVG assets to THAG.
- [ ] Embed or link reviewed machine/orb views from THAG; support stable share URLs.
- [ ] Prepare pre-release announcement, LinkedIn testimonial and THAG update.

## Research, credit and licensing

- [ ] Coordinate-convention / XYZ–ZYX explanation and Zenodo paper.
- [ ] Preserve the source dialect, formulas and C contact matrix.
- [ ] Separate contributor datasets and licensing metadata.
- [x] Ivo permits LNCL for his submitted machine set (maintainer-provided correspondence, 2026-12-15). Preserve attribution.
- [ ] Review remaining third-party rights, references, embedded data and complete canonical license before making public.
- [ ] Document graph-methodology links to OKCompressor and human-first licensing rationale.
- [ ] Publish OSI Rant separately and link it after publication.
- [ ] Keep private research separate; publish only reviewed research artifacts.

## Next experiments — proposals, not release gates

- Flight Academy: identify rendered basic poses with eight distinct answer options, feedback and explanations; later recognize machines from animation, notation or graph. Separate name recognition from physically verified competence.
- Endless Flight / Graph Walker: follow reviewed directed edges, continue from shared internal nodes, traverse machines and prefer uncovered edges; stop on unresolved transitions; seeded/reproducible walk, no claim of physical feasibility. Save full path or contiguous selection as a sequence; candidate machine requires closure and review. Review Sequences UX for recall/edit/export.
- AcrobaTV / weekend football parody: opt-in easter egg with a local SVG ball, original animations, fake broadcast clearly labeled satire, no real stream. Optional weekend/date reveal for 28 Dec (Spain's Día de los Inocentes). Keep normal site accessible. Use same graph walker for background animation.
- Pose articulation: edit separate candidate poses; link credited reference photos and video URLs/timecodes; compare rendered and reference states; share small GIF/SVG or video samples.
- Research: compare sequential versus compound rotation with identical starting frame and pose, explicit intrinsic/extrinsic convention and order; show where endpoints/intermediates differ, record SO(3) matrices/quaternions, translation/contact constraints separately. Prepare Zenodo methods note only after reproducible tests, plus LinkedIn/IG demos and outreach to robotics developers.
- Ivo's two new transcriptions: test incoming email/JSON → reviewed diff → attributed DB update → embedded regeneration → release; ask after public demo link.
- Project contact: [THAG contact](https://theacroguru.com/contact/); Ivo for notation submissions, THAG in CC. Verify delivery before public release.
- LNCL v1.3 discussion: incoming contribution grant, fork continuity, provenance, existing grants, commercial sublicensing and dispute/exit handling. Invite issues; not an enacted license.

## v0.11.7 mini-sprint candidate (2026-12-15)

- Explore: Machines, Poses, Sequences, Data & export, Related movements, Graph atlas, Query lab.
- Free Fly: prominent Where next; 4 choices per page; registered edges first, evidence frequency or alphabetical; family and search filters. Evidence frequency is count of source occurrences, not movement probability.
- Autopilot prototype: registered playable edges only; least-visited preference; 32-step draft cap; pause, step and save/export via existing draft controls. Dead ends stop explicitly. Not endless streaming.
- Academy: Ivo notation and illustrative unnamed poses with eight choices and score; future Guru Shorts, AYI source comparisons, machine recognition from formula, graph or playback.
- Next: infinite walker with bounded history and range export, AcrobaTV original satirical assets, articulation and media refs, community issues, reproducible SO(3) comparison and AcroBot research.
- Project contact: [THAG contact](https://theacroguru.com/contact/); Ivo for notation submissions, THAG in CC. Verify delivery before public release.

## v0.11.7 — mini-sprint status

- [x] Sequences and Data & export within Explore; Academy top-level.
- [x] Player-first Free Fly, destination search and evidence-frequency ranking.
- [x] Academy notation and visual pose quiz prototypes.
- [x] Bounded Autopilot (32 registered playable transitions per draft).
- [ ] Target browser regression, persistent drafts, full Sequential/Compound comparison.
- [ ] Two new Ivo transcriptions as first contribution workflow trial.
- [ ] Academy machine recognition, Guru Shorts and AYI comparison, with source attribution.
- [ ] Endless walking and selected-range sequence export; AcrobaTV is a separate optional presentation.
- [ ] Contact delivery, rights clearance, canonical license verification, public Pages and THAG cross-links.

## Robotics research — proposed interface specifications

- [ ] Articulated body schema: joint IDs, parent frames, axes, rest transforms, limits, units, pose-to-joint mapping.
- [ ] Contact schema: partner/body-part IDs, support type, relative frame, contact onset/release, unknown state and evidence.
- [ ] Sequential vs compound SO(3) tests: frame convention, composition order, quaternion/matrix equivalence, reproducible render fixtures.
- [ ] Separate kinematic visualization, feasibility, balance and dynamics. No physical or robot execution validation claimed.
- [ ] Collaborative UX checks: clean browser, keyboard/mobile, draft export/import, notation correction, provenance, contribution via issue/email/PR and two new transcriptions.

### Stable deep links and social cards

- [x] Existing machine and Orb URL parameters (public, unchanged machine records).
- [ ] Extend URL routing to pose IDs, atlas filters, published sequence IDs and lessons; validate unknown IDs and browser history.
- [ ] Copy/share controls for reviewed records; never serialize private local drafts into URLs by default.
- [ ] Generate static share landing pages with canonical URLs, titles, descriptions and credited Orb PNG previews for Facebook/LinkedIn; retain SVG export and the project favicon.
- [ ] Link reviewed records from THAG; test navigation, refresh, back/forward and mobile.

## Collaboration and notation research

See [next development sprints](NOTATION_COLLAB_ROADMAP.md).
