# Contributing to AcroGraph

**Start here:** [Contributor & Maintainer Quickstart](docs/CONTRIBUTOR_QUICKSTART_v0.2.md)

Two channels: GitHub Issues / pull requests, or the email composer in the
application's public Resources panel (Ivo for notation, with THAG in CC, `[AcroGraph]` subject).
No requirement to use GitHub or learn full transition notation.

## Machine / sequence submission
- Machine name and source/dialect (if known).
- Ordered pose names, including a closing pose if it is a cycle.
- Optional T/rotation notation, frame, side, contact changes.
- Reference URL or attachment you have permission to share.
- Your name or requested attribution; flag uncertain details.

Example (pose names only, submission format rather than a validated machine):
`Pose A → Pose B → Pose C → Pose A`

## Corrections
Provide the machine/pose ID or name, current value, proposed correction,
reason and reference. Do not overwrite another author's original formula
silently; preserve original and corrected versions with provenance.

## Review workflow
Ivo has agreed to help voluntarily with machine sequence/database corrections
when he can. Either maintainer may handle a submission. Use an issue comment
to indicate who is working on it; close the issue after a correction is
reviewed and merged, or explain why it remains unresolved. There is no
response-time commitment. Maintainers should Watch the repository for Issues.

Email addresses are assembled in browser JS to discourage trivial scraping;
they are still public and can be recovered. Avoid publishing private messages,
personal data or unauthorized media. Licensing/attribution for submitted
content must be clear before incorporation.

## Submitting local edits or an exported JSON

1. Export a backup from Explore → Data & export before editing.
2. Edit a local draft and export the updated JSON. Identify changed record IDs,
   original formula, proposed formula, attribution and verification status.
3. Attach a reviewed JSON file or a minimal excerpt to an issue or email;
   include the `[AcroGraph]` subject. Do not send private research or unrelated
   data. Include a short explanation of how to reproduce the change.
4. For a pull request, work on a separate branch (or a fork when available).
   Keep changes focused, preserve original assertions, and describe which
   records changed. Do not replace the complete public database with an
   unreviewed browser export. Maintainers reconcile the standalone database,
   embedded application data and Studio representations before merging.
5. For imports, back up your local work first. Merge retains conflicting local
   edits by default; only enable override or Replace when intentionally
   replacing them. Neither operation automatically changes GitHub.

See the [user guide](docs/USER_GUIDE.md) and
[proposed contribution and licensing terms](docs/LICENSING.md).
The incoming contribution agreement is a separate proposal, not an automatic grant or assignment. Ivo’s consent to LNCL for his submitted machine set does not automatically cover future contributions.

## Contact and first update workflow

Send new machine transcriptions to Ivo, with THAG in CC via the [contact page](https://cristo-conklin.github.io/AcroGraph/?view=contact#acrograph-contact). The two new transcriptions are a proposed first end-to-end test: original notation, attribution, source, review, JSON/CSV/embedded representation reconciliation, PR and release. No commitment or grant is inferred for future submissions.

## Contributor Studio beta

[Open Contributor Studio](https://cristo-conklin.github.io/AcroGraph/AcroGraph_Contributor_Studio_v0.2.html) · [Batch workflow](docs/CONTRIBUTION_BATCH_WORKFLOW.md). Prepare a local batch, export JSON or paste the generated text into the dedicated GitHub batch issue or email. No account is needed for local edits; GitHub Issues are public. Maintainer intake produces a staging ledger only, not active routes.
