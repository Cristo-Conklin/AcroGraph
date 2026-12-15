# AcroGraph Contributor Studio — Quick start

Experimental beta v0.2 · No Git installation, login or coding required.

[Open Contributor Studio](https://cristo-conklin.github.io/AcroGraph/AcroGraph_Contributor_Studio_v0.2.html), or find it under Data & Export / Resources in AcroGraph.

## Send one machine

1. Check that the published database is loaded. If needed, click **Load published database.json**.
2. Enter your name or alias. **Remember locally** is optional. Tick **I am the notator for new entries** only if applicable.
3. Choose an operation: new machine, notation/execution variant, notation correction, or additional reference. Search for the existing machine by name or ID, or enter a new name.
4. Paste your original notation, keeping case, signs and order. The interpretation (same path, different execution, or not yet established) can remain unresolved.
5. Optionally add source/video URLs (one per line), notes and new credits. Existing attribution is retained; there is no need to re-enter it. A creator, notator, performer and media author need not be the same person. For credits specific to a video or other reference, identify the URL and role in Notes.
6. Click **Add / update entry in batch**, then **Prepare batch export**.

## Send several machines together

Add entries one at a time, or expand **Bulk paste (tab-separated)**. Each row is an existing machine name/ID, a TAB, original notation, and optionally a TAB plus one reference URL. Prefix a new machine name with `NEW:`. Use the same contributor profile throughout a batch; review individual entries and add any extra URLs or credit exceptions. You can export up to 200 proposals in one batch.

## Choose how to send

- **Download batch JSON**: attach the file to an email or send it as a document via WhatsApp. This is easiest for large batches.
- **Copy Issue / email text**: paste the complete generated text into email or the [GitHub batch form](https://github.com/Cristo-Conklin/AcroGraph/issues/new?template=batch.yml). Issues are public; use private email or messaging for unpublished material.
- **Email contact** opens the existing AcroGraph contact section. Check To and CC before sending; it does not send automatically or attach the JSON for you.

A pull request is not required for contributions. GitHub Issues need a GitHub account, but exporting and emailing do not. Export before closing the page; the queue is in memory, and private browsing may discard the local profile. Restore an exported batch using its original database version.

## Maintainer quick start

No Git permissions or installation are needed for a first review:

1. Open Contributor Studio and load the current published database.
2. Select **Review proposal**. Import a batch JSON or paste the complete structured Issue/email text. You can try this with your own export.
3. Click **Review against loaded baseline**. Inspect the entries, possible duplicates and conflicts; use **Copy review** to share the result.
4. Check original notation, pose mapping, execution versus notation variants, credits and permissions. Ask the contributor about unresolved details. If the original database has changed, obtain that exact baseline before final intake.

### Maintainer CLI (optional)

From a current AcroGraph checkout, save the received JSON or complete structured Issue/email body to a file and run:

```bash
python3 ops/contribution_merge.py \
  --current database.json \
  --proposal /path/to/received-batch.json
```

This produces a deterministic review report. If the original baseline differs from the current database, supply `--baseline /path/to/original/database.json` as well. Reviewable does not mean geometrically verified or licensed.

To accept selected entries **for semantic review only**, use the report's exact entry IDs and `review_sha256`:

```bash
python3 ops/contribution_merge.py \
  --current database.json \
  --proposal /path/to/received-batch.json \
  --accept ENTRY_ID \
  --review-sha REVIEW_SHA256 \
  --reviewer "Your name" \
  --out-dir /path/outside/repo/new-staging-folder
```

Include the same `--baseline` option if used during review. Replace the placeholders; the output directory must not already exist. The tool writes `staging_database.json`, `review.json` and `receipt.json`. It does not overwrite the current database.

### Existing machine reported as new

If intake reports `Existing machine name/alias; use existing target`, the name is already in the database. Do not create a duplicate or change the submitted JSON silently. Keep the original export. Ask the contributor to confirm the existing machine and whether the proposal is an alternative notation, a different execution or unresolved. In Contributor Studio, create a new entry using **Add notation / execution variant**, the existing machine ID, and the unchanged original notation. Preserve all references, notes and credits. Only add the notator role if confirmed. Export and review the corrected proposal again. A maintainer may prepare the corrected proposal for the contributor to confirm.

### Prepare a pull request (evidence only)

Once an entry is reviewed, the contributor has confirmed any maintainer edits, and public sharing/attribution/license terms are agreed, a maintainer with Git access can prepare a small PR. The proposal and review report are evidence; they do not activate any graph routes. Keep private submissions and staging databases outside the public repository.

From a clean checkout of `main`:

```bash
git pull --ff-only origin main
git switch -c dev/contribution-example
mkdir -p contributions/example
# Replace these paths with your reviewed, publishable files.
cp /path/to/confirmed-proposal.json contributions/example/proposal.json
cp /path/to/review.json contributions/example/review.json
# Add a README with author/credit, source, permission terms,
# original submission reference (or hash), and unresolved questions.
# Update SHA256SUMS.txt using the actual new/changed files.
sha256sum contributions/example/proposal.json \
  contributions/example/review.json \
  contributions/example/README.md >> SHA256SUMS.txt
sha256sum -c SHA256SUMS.txt
python3 ops/sync_studio.py --check
python3 -m unittest discover -s ops -p 'test_contribution_merge.py' -v
git diff --check
git add contributions/example SHA256SUMS.txt
git commit -m "Record reviewed contribution evidence"
git push -u origin dev/contribution-example
```

This example assumes all three files are new and the README has been created. Use a unique branch/directory, do not append duplicate manifest entries, and stop if a check fails. Open a PR into `main` with the original submission ID, the review digest, attribution and unresolved questions. The contributor or a maintainer can prepare a PR; merging needs repository permission and review. For a first pilot it is also fine to keep the evidence private until semantic review is complete.

### From review to publication

Staging stores contributions as evidence, not active machines or graph routes. Do not copy the staging file over `database.json`. Semantic integration, pose and frame mapping, derived CSV/embedded data regeneration, tests and a reviewed PR remain separate steps. These are not automated by v0.2. Repository write and merge permissions are separate from a local contributor profile.

Please report anything confusing, unnecessary fields, missing controls, or a simpler workflow you would prefer, both for contributing and maintaining. Test the email contact route by checking To/CC before sending; if the default recipient is yourself, adjust it or use another submission channel. For the Attitude pilot, keep `RIBB L (Z)` unchanged until we agree on the pose mapping. If you have evidence of different execution paths, include it as a separate proposal rather than replacing the original.

[Full workflow](CONTRIBUTION_BATCH_WORKFLOW.md)
