# AcroGraph v0.11.6 — Free Flight candidate

Experimental overlay for v0.11.5. Does not replace the database, CSVs,
license, contribution terms, collaborative UX checklist or existing roadmap.

## Flyer Studio

- Compact player with visible sequential and derived compound comparison.
- A route without an existing compound candidate keeps the compound button disabled.
- Timeline and elapsed/total preview time follow the existing animation clock and speed.
  The time is a model preview, not measured physical movement duration.
- Seek, previous, next, play/stop, loop and Advanced.
- Autoplay when opened by the workbench, or a new machine is selected; native
  Stop restarts from the first edge, while the research player supports pause.
- Advanced opens the existing research inspector.

## Free Flight

- Render-first workspace with five primary actions: Undo, Reset, Replay,
  Save, Advanced.
- Destination family filter and selectable outgoing transitions from the
  existing graph engine; orientation hypotheses are labeled as candidates.
- Click a flight path token to replace its T with a known alternative with
  the same directed endpoints, or truncate from that step. This intentionally
  does not silently reconnect incompatible nodes.
- Exact machine route and cyclic match recognition, including a completed
  route at the end of a longer flight. Segment matches are separately labeled.
- Save and recall a local draft; closed pose routes can be labeled machine
  candidates. Copy notation and export a draft JSON, including source edges.
  Candidate saves do not insert records into the shared machine database.
- Start selection, graph query, saved paths and academic controls remain
  accessible in secondary panels.

## Remaining roadmap

- Arbitrary path insertion and replacement with explicit reconnection /
  revalidation, automatic machine/sequence library promotion.
- Pose-to-motion inference for pose-only drafts and unknown [?], exact graph
  reuse first, then orientation hypotheses with provenance and review notes.
- Persistent per-occurrence articulation editing; reviewed pose references,
  source imagery and reference links.
- Composite canvas MediaRecorder, GIF and MP4, THAG renders and shared media.
- Full mobile, keyboard, accessibility and Firefox regression checks.

## Validation

Node syntax checks on both HTML files; Chromium DOM smoke tests with the
standalone Studio HTML injected directly: player playback and timing,
Ballerina compound/sequential switch, seek, Free Fly start/destination,
path editing UI, Undo, save/recall, replay and Advanced. No page errors
observed in those smoke tests. File navigation is blocked in the test
environment, so actual HTTP deployment, complete host integration, suffix
recognition edge cases and every machine were not tested. Source database
and CSV files are untouched by this overlay. Physical feasibility remains
unverified.
