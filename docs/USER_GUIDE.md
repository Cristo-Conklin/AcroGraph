# AcroGraph — Quick user guide

This guide covers the v0.11.7 UX candidate. The project is experimental.
[Roadmap](ROADMAP.md) · [Contributing](../CONTRIBUTING.md)

## 1. Explore

### Poses

Start with the [22 THAG basic poses](https://theacroguru.com/poses/).
The registry also contains native and paper-derived entries; not every record
is a root or a validated pose. Inspect names, source links, codes, families,
variants and references before treating similarly named poses as equivalent.
Pose images are not bundled. Local image linking is documented in
`ops/README.md`; only distribute images with permission and attribution.
Interactive articulation editing in the pose registry is on the roadmap.

### Machines

Use Machine list to show or hide the library. Filter by name, category,
origin and notation assertion author. Expand Details for additional data.
A machine is an ordered route of pose occurrences and T operators. A cycle
explicitly returns to its starting pose.

Edit a local draft through the clickable pose/T chips or type/paste native
notation. Add poses using the picker. Click a chip to edit or remove that
occurrence; inspect a pose or undo the last change. Save with the existing
machine controls. Use the same approach in Explore → Sequences for linear
routes. Original formulas and source dialects should remain identifiable.
A missing or `[?]` operator is not an explicit `[0]`.

### Related movements and Transitions

Related movements groups records by exact pose, family or other shared
features. Transitions opens the same live index focused on T operators.
Select complete ordered T, individual T component, directed pose pair,
exact directed pair plus T, or missing/unresolved T.
Filter by notation assertion author and rotation frame, or search a fraction
such as `X/4`. Select a group to see the machines and specific occurrences.

Ordered rotations, compound/vector rotations and different frames are not
interchangeable. The index retrieves recorded expressions, not safe
physical transitions. It does not invent T for missing operators.

### Graph atlas

Choose Orbs (periodic table) or Relationship graph. Select a machine tile to
inspect the machine or open Studio. The Orb execution selector distinguishes
ordered and derived compound representations where available. Export SVG
or JSON. Share links identify unchanged public machine records and execution
mode; local edits must be exported separately. Orbs are geometric summaries,
not videos or safety validation.

### Query lab

Search for ordered poses and transition patterns using the existing query
controls. Results run locally.

## 2. Flyer Studio — player

Open Studio from a machine or sequence. Use Previous, Play/Stop, Next,
Loop and Advanced. A selected route may autoplay when loaded from the
workbench. Advanced and the research inspector expose the existing frame,
camera, comparison, rendering and diagnostic controls.
Watch / Shell / Split and Skeleton / Volumetric SVG / Rigid 3D / Continuous
mesh are different views of the model. Compare ordered and compound
execution only where the representation supports it. The old v0.3 preview
is no longer part of the normal machine view.

## 3. Free Fly — explore movement

Free Fly has its own top-level entry and shares the Studio renderer.
Choose a root/family or exact start pose; set dialect/frame deliberately.
Select a destination family, choose an outgoing edge and inspect the path.
Modes: Exact registered; Roots + inherited variants; All orientation targets.
Use keys 1–4, paging, undo, reset, save/recall, copy path and JSON export
as available. Amber diamonds/dashes denote hypotheses.
The route match display uses the existing graph data; a resemblance or
orientation match is not proof of a physically feasible machine.
Full occurrence-level path editing, simplified game controls and
pose-to-motion inference for arbitrary `[?]` operators are planned.


**Cockpit navigation:** On desktop the player and Where next panel sit side by side; on mobile they stack vertically. Use **↓ Path & details** to inspect the route, formula and match, saved paths/export or start/discovery settings. Use **↑ Where next?** to return to the destination controls. Autopilot and Step remain accessible above the choices.

## 4. Save, export, share and restore

Local edits and saved sequences are browser-local, not automatically
published to GitHub. Export regularly.

1. Open Explore → Data & export.
2. Select Export JSON to save the complete current database. Copy JSON is
   useful for small excerpts; CSV exports are available for individual views.
3. Before sending a full export, inspect it for personal information, private
   research and third-party material. For a submission, identify the changed
   records, attach a reviewed export or share a small relevant excerpt.
4. To import, first export your own backup. Choose a JSON file or paste a
   database dump. Review the counts and conflicts shown before importing.
5. Merge incoming preserves conflicting locally edited records by default.
   Only select Override conflicting local records if you intend to overwrite
   them. Replace database discards the current local database after confirmation.
6. Importing changes this browser's working data, not the repository.
   Reload and review affected poses, routes and graphs before sharing.

## 5. Contribute

In Resources use GitHub Issues, Pull requests, Open email, Copy addresses
or Copy submission. The last two also work without a configured mail app.
Include the `[AcroGraph]` subject, a machine/pose name or ID, what changed,
source/dialect/frame (if known), references and your attribution.

If submitting an exported JSON, see the [contribution workflow](../CONTRIBUTING.md).
Do not replace the repository database blindly: the workbench, standalone
JSON and Studio contain synchronized representations that must be reviewed.

## Limits

No physical-safety certification, validated automatic contact/translation
planner or complete mobile/browser regression. Do not execute a movement
based solely on a generated render. Review with experienced practitioners.

## v0.11.7 additions

Where next follows the player; search, destination family, paging and evidence-frequency sorting are available. Evidence counts are not probabilities. Autopilot walks registered playable edges only, at most 32 per draft. Academy provides notation and visual pose quizzes with eight choices. Neither represents physical validation. Test save/recall on the target browser.

## Academy — study references

- [Ivo: Group Theory in Acro](https://doi.org/10.5281/zenodo.23809925) — original notation and symmetry research.
- [AcrobatIvo machines](https://acrobativo.com/acrobativo-machines/) — original machine and video references.
- [THAG pose alphabet](https://theacroguru.com/poses/) and [AcroBible](https://theacroguru.com/bible/) — study vocabulary and methodology.
- [THAG machines](https://theacroguru.com/machines/) — study machine references.

Links require network access; the existing quizzes remain local. Guru Shorts and AYI comparisons remain planned pending verified references. No third-party documents are redistributed.
