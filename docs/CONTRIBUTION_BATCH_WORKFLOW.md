# AcroGraph · Contributor Studio batch prototype v0.2

Status: experimental beta intended for public testing after maintainer review. Baseline tested: database.json from v0.11.7 mini sprint (61 machines, 132 poses), not latest checkout. No canonical writes.

## Contributor
1. Open Contributor Studio via localhost or HTTPS. Load the original database.json.
2. Enter a reusable local profile; explicitly opt into default Notator credit when applicable. Contributor is automatic, not authentication.
3. Add a machine, variant, notation correction or reference. Use the existing ID or exact name. Preserve the original notation. Do not assign unknown creators. Existing record metadata is not replaced.
4. Bulk paste TSV: `machine name or ID<TAB>notation<TAB>optional URL`. Use `NEW:Name` for new machines. Defaults apply to new entries; each entry can be edited independently, with extra credits, links and notes. Media-specific credits can be described in notes for now. Multiple URLs can be entered in individual editor.
5. Prepare batch export. Download JSON or copy the same structured block to email/Issue. Use file attachment for large batches. Export before closing (queue is in memory; profile optionally local storage). Restore the batch with its exact original database.

## Maintainer (Cristo or Ivo)
1. Load current database. Import JSON or paste the Issue/email block. No AI needed to parse supported structured proposals.
2. Read per-entry comparison. Target changes, duplicates, repeated targets and unknown target IDs require review; overlapping entries are not automatically applied. No claims of physical validity.
3. Preserve original sources and distinguish creators, notators, performers, contributors, media authors and reviewers. Resolve rights per resource, pose IDs, rotation frame, path vs notation vs graph representation. Keep the existing attribution intact.
4. Deterministic intake to a staging ledger is available via the CLI below. Semantic route integration, derived CSV and embedded data regeneration, parser/graph/orientation/Studio tests and a human-approved data PR remain future gates. Grant maintainer rights separately; local profiles are not authenticated accounts.
5. Publish only accepted revisions, notify contributor and retain receipts. Never silently replace the published DB with a submitted local copy.

## Known limits / next implementation
- v0.2 supports a batch of up to 200 proposals, not arbitrary full database snapshot diffs or automated canonical merge.
- Base snapshot currently covers notation/name/routes/alternatives, not every metadata field. Credit and URL additions are proposals, not normalized persisted records. Future full-record baseline checks and scoped attribution are necessary.
- Autocomplete is a limited name list, not a canonical identity directory. Queue must be exported for durability. No direct GitHub submission, mail delivery, PR creation, or group picker integration.
- Tests: Node syntax and core tests on actual Attitude baseline, round-trip, isolated metadata, changed target conflict, unrelated target unaffected, overlapping target detection, duplicate notation and rejected mixed contributor. Browser UI test blocked by administrator policy in current environment; UI not end-to-end verified.

## Public beta and deterministic intake (2026-12-15)

Open Contributor Studio from Data & export or Resources. On HTTP(S) it tries to load the published database next to it; alternatively load the original JSON manually. Download the batch or paste its generated text into the dedicated batch issue, or email the same content via the existing contact page. GitHub issues are public. Keep private contributions in email, not in an issue. The local profile is self-declared; no authentication or repo writes.

Maintainers: run `python3 ops/contribution_merge.py --current database.json --proposal /path/to/batch.json` for a deterministic review. Supply `--baseline /path/to/original/database.json` if the baseline changed. It verifies the original bytes and compares the entire touched machine record, not just projected notation fields. If the target changed, rebase or review manually. Exact previously accepted proposals are recognized by SHA-256. Multiple distinct entries for one target are retained as separate evidence, not sequential overwrites.

For explicit intake approval, add `--accept <entry-id> [<entry-id> ...] --review-sha <review_sha256> --reviewer "Name" --out-dir /path/outside/repo/new-staging-folder`. This writes a new staging database and review/receipt files; it never changes the input. All accepted entries go into the additive `contributionReviewV1` ledger, with exact notation, references and claimed credit roles preserved. No existing machine/pose/source fields change, and no new executable routes are created. This is acceptance for semantic review, **not** rights clearance, physical validation or publication. The staging DB is not a release artifact. Do not replace canonical database.json with it.

Next gate: design normalized identities, per-media attribution, machine family → execution path → notation relationships; resolve pose IDs and frames; select reviewed mappings; regenerate derived CSV, seed and graph; verify UI and parser; then human-approved PR. Full local database snapshot diff and actual graph merge are not implemented in this beta.
