# Local image linking (no image binaries bundled)

- `pose_sources.tsv`: editable tab-separated exact pose ID → preferred anime PNG / fallback finals PNG mapping.
- `link_poses.sh`: executable Fedora/Linux entry point; uses `python3` stdlib helper.
- `link_poses.py`: robust link/copy implementation, non-destructive by default.

Run `bash ops/link_poses.sh --help` for options.

Default inputs are the two user-owned folders:
`../poses_lulu/finals_anime`
and `../poses_lulu/finals`.
No fuzzy filename matching; unknown registry IDs are errors, and absent files
are reported as missing rather than filled from a similar pose.

The output folder `poses/` sits next to `index.html`. Links use relative
symlink targets, usually pointing outside the project. To make a movable copy,
use `--copy` (the delivered ZIP itself never contains photographs or PNGs).
`--force` is the only way to replace an existing differing output. Existing
regular user files are otherwise preserved.

Generated files in `poses/` are pose-ID aliases (`site_pose_bird.png`) plus any
explicit author-supplied `imageFilename` alias already in `database.json`.

Important: image selection does not validate physical transitions, body
positions, pose variants or provenance. Inspect each illustration independently.

The script also writes `poses/available_images.js` listing existing image files. Reload Workbench after running it. Override source folders with `--anime` and `--finals`. Alternatively choose an image folder in the UI. No photos are included in the ZIP.
