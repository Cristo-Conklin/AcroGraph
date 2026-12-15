# Maintainer example — Attitude, contribution 001

**TL;DR:** receive JSON → review → resolve target → evidence PR → semantic integration.

This is a reproducible example of the first real submission, not an instruction to overwrite the database. The submitted operation was `add_machine`; the existing name was detected and a maintainer prepared `add_variant` targeting `site_machine_attitude`. The formula and submitted contributor credits were preserved. `variant_type` remains `unresolved`.

## 1. Review the export

From an AcroGraph checkout, save the contributor's original file outside the public repo.

```bash
python3 ops/contribution_merge.py --current database.json --proposal /path/to/acrograph-batch-1.json
```

Expected: conflict on existing machine name. Keep the original unchanged. The corrected candidate is `contributions/001-attitude/proposal.json` once the evidence files are installed. Review it:

```bash
python3 ops/contribution_merge.py --current database.json --proposal contributions/001-attitude/proposal.json
```

Expected against baseline `e468045ad1ce0ade5754a32cc5993653f738972d59799d80ba25d22e82bbe710`: `REVIEWABLE`, no problems/warnings, review SHA `931f5cee2ae38e08f080cfaece2f08a52b140ddaa1b523674ecc649ed437659c`. Later baselines may require `--baseline` with the original database. Reviewable does not establish physical feasibility or equivalence.

## 2. Prepare an evidence PR

Use a new branch from main, or a fork if you have no repository write access. For this example the three evidence files are `proposal.json`, `review.json`, `README.md` in `contributions/001-attitude/`. The public sharing/attribution terms and any maintainer edits should be documented before publishing. The original submission is retained separately.

## 3. Refresh hashes and validate

After copying the evidence files and updating the guide, use the manifest helper. Only explicitly named files may change; all other existing hashes are checked. Do not copy the staging database over `database.json`.

```bash
python3 ops/update_manifest.py \
  ops/update_manifest.py docs/CONTRIBUTION_001_REPRO.md \
  docs/CONTRIBUTOR_QUICKSTART_v0.2.md \
  contributions/001-attitude/proposal.json \
  contributions/001-attitude/review.json \
  contributions/001-attitude/README.md &&
sha256sum -c SHA256SUMS.txt &&
python3 ops/sync_studio.py --check &&
python3 -m unittest discover -s ops -p 'test_contribution_merge.py' -v &&
git diff --check
```

The helper refreshes new or changed files without duplicate entries. This command assumes the files named above have already been installed.

## 4. Commit and open PR

```bash
git add contributions/001-attitude docs/CONTRIBUTION_001_REPRO.md \
  docs/CONTRIBUTOR_QUICKSTART_v0.2.md ops/update_manifest.py SHA256SUMS.txt &&
git commit -m "Record Attitude contribution and reproducible maintainer example" &&
git push -u origin dev/contribution-001-attitude
```

Open a PR to `main`. With a fork, push to your fork's remote and open a cross-repository PR instead. No permission is granted by a local profile. No active graph changes are made by this evidence PR. Later work: pose mapping, notation vs execution variants, regenerate derived data, test and review a separate integration PR.

## UX backlog

- Suggest existing machine / add variant when a name or alias matches; never silently retarget.
- Reviewer can resolve target, compare, and export a PR package with files, manifest update, tests and commit description.
- Keep original contributor submission and review receipt separate from active data.
