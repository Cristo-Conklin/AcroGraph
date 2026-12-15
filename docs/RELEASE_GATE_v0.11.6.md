# Release gate — 2026-12-15

Local review snapshot, not pushed. Base: supplied v0.11.5 UX candidate; v0.11.6 overlay matched both base hashes. The uploaded base does not contain a root LICENSE.md, although the maintainer reports one exists on the private GitHub repository. Do not overwrite or invent its text. On Katana, inspect the existing repository license and obtain the complete canonical LNCL v1.2 from https://github.com/OKCompressor/core/blob/main/docs/LICENSE.md if needed. Retain all applicable notices, add AcroGraph copyright holders and identify source-available mode. Verify the exact text/commit and review before public distribution. No general MIT grant or third-party relicensing inferred. Ivo explicitly permits LNCL on his machine set; original private correspondence not embedded.

Remaining rights gate: database.json includes a CC BY-NC-ND source-manuscript reference and research-derived metadata; there are embedded copies in index and Studio. Check each derived asset, public contact permission and private research references; excluding private folders alone is insufficient. Preserve notices. Do not assume source-manuscript rights follow Ivo's machine-set permission. Separate or redact only after review; no database edits in this candidate.

Git: compare this candidate with actual private main, do not overwrite newer commits. Create a review branch, copy reviewed changes, run checks, commit, PR into main; after approval and rights gate, make public/configure Pages, verify clean browser demo, link THAG and the published A-051 article. No article URL until publication. Keep private emails out of commits. Confirm actual main and branch state locally.

UX: 80% of available desktop Studio panel (not the whole host browser), bottom controls scroll, action HUD floats above bottom edge, mobile uses a tall stage. Advanced retains original controls. No simulation, notation, recognition or database changes. Check stage on Firefox, mobile, selection, editing, save/recall, advanced and return to machine.

## Actual validation in this review
- v0.11.5 manifest and overlay/base hashes pass; standalone/embedded Studio synchronization pass.
- Node syntax on inline JS pass (layout-only CSS change thereafter).
- Chromium standalone HTML injected into a page at 1366×650: stage/panel 77.3% including padding, 4 destination cards, Star → Bat, undo, Advanced toggle on/off, no JS page errors.
- HTTP navigation blocked by browser environment (ERR_BLOCKED_BY_ADMINISTRATOR). Full host integration, file:// navigation, Firefox, mobile, extended route editing/save/replay regressions remain to test on Katana.

## Superseding player review
The preceding HUD test is historical and does not validate this new layout. See PLAYER_RESTORE_v0.11.6.md. Publication gates unchanged.
