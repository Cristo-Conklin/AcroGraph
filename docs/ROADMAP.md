# AcroGraph — Roadmap

The v0.11.5 UX candidate is for local evaluation. Checked items are implemented in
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
- [ ] Confirm permission and attribution for Ivo's 25 machine notations; do not infer MIT.
- [ ] Document graph-methodology links to OKCompressor and human-first licensing rationale.
- [ ] Publish OSI Rant separately and link it after publication.
- [ ] Keep private research separate; publish only reviewed research artifacts.

## Free Flight — Player refinement

- [ ] Playback speed selector visible in player mode.
- [ ] Preserve timeline, speed and execution mode.
- [ ] Complete flight path CRUD and revalidation.
- [ ] Improve machine recognition feedback.
- [ ] Firefox and mobile regression testing.
