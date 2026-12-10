# AcroGraph — Quick user guide

This guide covers the existing v0.11.3 Orb Atlas / Studio workflow; it does not
describe future features as implemented.

## Poses

Browse the pose registry and inspect the source names, IDs, variants and
references. Do not equate similarly named poses across notation dialects
without checking their definitions. The bundle does not include pose images.
Local image linking is documented in `ops/README.md`; only distribute images
with permission and attribution.

## Machines and transition player

Choose a machine, inspect the native authored formula, and step through its
directed route. The route graph depicts ordered occurrences and explicit
closure. Enable transition notation and metadata for additional context.
The outward curve change in this candidate is purely visual.

Open Flyer Studio to inspect the movement. Watch / Shell / Split offer
different views; Skeleton, Volumetric SVG, Rigid 3D and Continuous mesh are
rendering modes. Compare authored ordered and derived compound execution when
available. An orientation preview is not a verified contact or load trajectory.

## Sequences and search

Use the Sequences workspace for independent routes and Search for sequence
matching. Query Lab retains exact registered-edge search. Preserve the source
dialect and frame when interpreting a formula.

## Explore → Graph atlas

Choose Orbs (periodic table) or Relationship graph; both use the same search,
group, origin and variant filters. Select an available machine tile to inspect
the machine or open Studio. Orb execution switches between authored and derived
representations. Export SVG or JSON for available routes. These are geometry
snapshots, not videos or proof of physical movement.

## Free Fly

Select a root/family or exact start pose with explicit dialect and frame.
Modes: Exact registered; Roots + inherited variants; All orientation targets.
Use keys 1–4, paging, undo, save/recall and JSON export as available. Amber
diamonds/dashed lines denote hypotheses. A generated orientation target may
lack a physically feasible support transfer. Unresolved anchors are not invented.

## Database updates

Review edits in the app; use its JSON import/export mechanism to exchange
database snapshots. External CSV changes are not automatically watched.
Keep authored, corrected and inferred data distinguishable. Use the contribution
templates for submissions rather than requiring users to understand every
rotation operator.

## Limits

No physical-safety certification, automatic contact/translation planner or
complete mobile/browser regression. Do not execute a movement based solely on
an interpolated render. Review with experienced practitioners.
