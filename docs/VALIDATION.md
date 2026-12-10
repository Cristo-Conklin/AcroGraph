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
