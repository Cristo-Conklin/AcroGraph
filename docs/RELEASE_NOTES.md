## Free Fly cockpit — public v0.11.7 UX follow-up (2026-12-15)

- Desktop: shared player and timeline at left; Where next, Autopilot, search, ranked destinations and pagination at right. Mobile uses a vertical layout.
- Path & details jumps to the route, formula, match, saved paths/export and discovery controls. Where next returns to the destination controls.
- Studio retains its own heading outside Free Fly. No changes to pose or machine data, rotation calculations, path selection or Autopilot policy.
- Public demo: https://cristo-conklin.github.io/AcroGraph/ . Articulation and physical feasibility remain unvalidated research directions.

# AcroGraph v0.11.6 — Free Flight release review

- Verified v0.11.6 overlay against v0.11.5 base hashes.
- Game-style viewport/HUD candidate, with 80% available panel height on desktop and a scrollable control deck.
- Ivo’s LNCL scope consent recorded; full license and remaining rights review still pending.
- Database/CSV files unchanged; see [Free Flight notes](FREE_FLIGHT_v0.11.6.md) and [release gate](RELEASE_GATE_v0.11.6.md).

# AcroGraph — v0.11.5 UX candidate

Local evaluation snapshot; not yet cleared for public distribution.

- Reorganized Explore / Flyer Studio / Free Fly / Library / Resources.
- Direct Transitions index: full ordered operators, components, directed pairs,
  exact pair + T and missing/unresolved T, with author/frame filtering.
- Local route builder with editable pose and T chips, undo and raw notation.
- Compact five-control Studio transport; advanced controls remain available.
- Free Fly destination-family filter, route copying and saved-draft deletion.
- Clear Machine list and Details active states.
- Orb share links for unchanged public routes, preserving execution selection.
- SVG favicon, copyable joint contact, updated public user and contribution guides.
- Explicit roadmap for pose-to-motion suggestions, game mode, articulation,
  media export, UX and THAG integration.
- Licensing proposal for review; no third-party relicensing has been performed.

The standalone `database.json` and CSV files have been kept byte-identical to
v0.11.4. No automatic T inference for arbitrary unknown operators was added.
Research references remain in embedded data and need a rights/privacy review.
See [VALIDATION.md](VALIDATION.md) for the actual test scope.

## Previous notes

# v0.11.4 — Public candidate (not a published release)

Based on v0.11.3 Orb Atlas / Studio v0.16.3.

- Public Resources panel replaces links to the private research directory.
- Directed machine-route graph curves bow outward; reciprocal routes keep
  separated directions. No change to graph topology, formulas or coordinates.
- Public user guide, roadmap, Issue and PR templates, contribution email composer.
- Private research, internal test artifacts and historical development dumps are
  not included. The original source archive is untouched.
- Database, CSVs, and standalone Studio are unchanged.

Important: the database and embedded app still include research-derived
metadata and source references. Excluding the directory is not a complete
privacy or rights audit. Inspect those records before publishing.

The MediaRecorder, pose-to-motion, pose reference UI and broader UX changes
are roadmap items; they are not implemented by this candidate.
