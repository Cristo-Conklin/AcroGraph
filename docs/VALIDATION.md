# Candidate validation — 2026-12-10

Checks performed for this package:
- Source ZIP integrity passed.
- Original database, CSV files, notation modules and Studio HTML retained byte-for-byte.
- Executable inline JavaScript syntax checked with Node.
- `ops/sync_studio.py --check` confirms the embedded Studio fallback matches standalone.
- Chromium injected HTML at 1280 × 800: initial directed graph rendered 4 edges;
  all 4 quadratic curves bowed outward (positive radial dot product).
- Resources navigation and search tested (5 resources, roadmap filter returns 1).
- No page errors in those tested flows.

Limitations:
- Local HTTP navigation was blocked by the test environment.
- No full regression, Firefox/mobile test, live email or GitHub Pages test.
- No physical movement validation.
- Public data provenance / contributor rights / licensing review remains required.
- The private research directory was excluded, but its source labels and
  derived metadata may remain inside the database and embedded scripts.


## v0.11.5 candidate smoke checks

- JavaScript syntax checked with Node for both application and Studio scripts.
- Embedded Studio fallback matches standalone Studio (`ops/sync_studio.py --check`).
- Chromium in-memory HTML smoke test: initial page loads without JS page errors.
- Transitions: 43 T groups across 40 machine records; unknown-T view: 4 groups
  across 9 records. Ivo filter: 32 T groups across 25 machine records.
- Related movements returns to pose grouping; machine route builder visible
  with nine chips for the initial route.
- Studio transport loaded and autoplay started in the embedded player.
  Free Fly toggle hidden in normal player; separate Free Fly navigation
  loaded the panel and ten destination selector entries.
- Tested the initial local seed only, with no imported user edits.
- The environment blocks direct `file://` navigation and local HTTP testing.
  GitHub Pages, actual email/clipboard behavior, all import conflicts,
  complete route editing, share URLs, mobile and browser compatibility
  remain to be tested locally.
- Data integrity is distinct from privacy/licensing clearance. Private
  research-derived metadata remains in the JSON/HTML and CSV provenance.
  No public push, contributor license grant or physical validation performed.

## Final packaging pass

- README and app header now identify v0.11.5; Resources links the licensing draft.
- Contribution guide includes local JSON export/import and focused PR workflow.
- Standalone database and all CSV files compared byte-for-byte to v0.11.4.
- Packaging does not represent a new full browser regression.
