#!/usr/bin/env python3
"""Create safe, non-destructive local AcroGraph image links from an explicit pose manifest."""
from __future__ import annotations
import argparse
import csv
import json
import os
from pathlib import Path
import shutil
import sys

OPS = Path(__file__).resolve().parent
PROJECT = OPS.parent
DEFAULT_PARENT = PROJECT.parent / "poses_lulu"

def load_rows(manifest: Path):
    with manifest.open(encoding="utf-8-sig", newline="") as fp:
        return list(csv.DictReader(fp, delimiter="\t"))

def main():
    parser = argparse.ArgumentParser(
        description="Link/copy locally-owned pose images to AcroGraph poses/ (anime first, finals fallback)."
    )
    parser.add_argument("--anime", type=Path, default=DEFAULT_PARENT / "finals_anime",
                        help="preferred source directory")
    parser.add_argument("--finals", type=Path, default=DEFAULT_PARENT / "finals",
                        help="fallback source directory")
    parser.add_argument("--dest", type=Path, default=PROJECT / "poses",
                        help="target poses/ folder adjacent to index.html")
    parser.add_argument("--database", type=Path, default=PROJECT / "database.json")
    parser.add_argument("--manifest", type=Path, default=OPS / "pose_sources.tsv")
    parser.add_argument("--dry-run", action="store_true", help="show plan, no disk changes")
    parser.add_argument("--copy", action="store_true", help="copy rather than symlink")
    parser.add_argument("--force", action="store_true",
                        help="replace differing existing links/files at named destinations")
    args = parser.parse_args()
    if not args.manifest.is_file():
        parser.error(f"Manifest not found: {args.manifest}")
    if not args.database.is_file():
        parser.error(f"Database not found: {args.database}")
    db = json.loads(args.database.read_text(encoding="utf-8"))
    poses = {p.get("id"): p for p in db.get("poses", []) if p.get("id")}
    rows = load_rows(args.manifest)
    dest = args.dest.expanduser().resolve()
    if not args.dry_run:
        dest.mkdir(parents=True, exist_ok=True)
    report = []
    mapped_ids = set()
    summary = {"linked": 0, "copied": 0, "already_ok": 0, "missing": 0, "skipped": 0, "planned": 0}

    def make_target(source: Path, target_name: str, pose_id: str, selected_from: str):
        # Only basename aliases. Never allow a source manifest to inject paths into output.
        if (not target_name or Path(target_name).name != target_name or
                target_name in (".", "..") or "/" in target_name or "\\" in target_name):
            raise ValueError(f"unsafe target name {target_name!r}")
        output = dest / target_name
        action = None
        if output.is_symlink() and output.resolve() == source.resolve() and not args.copy:
            action = "already_ok"
        elif output.exists() or output.is_symlink():
            if not args.force:
                action = "skipped"
            else:
                action = "copied" if args.copy else "linked"
                if not args.dry_run:
                    output.unlink()
        else:
            action = "copied" if args.copy else "linked"
        if args.dry_run and action in ("linked", "copied"):
            action = "planned"
        if action in ("linked", "copied"):
            if args.copy:
                shutil.copy2(source, output)
            else:
                output.symlink_to(os.path.relpath(source, output.parent))
        summary[action] += 1
        report.append({"pose_id": pose_id, "output": str(output), "source": str(source),
                       "priority": selected_from, "action": action})
        return action

    for row in rows:
        pose_id = row.get("pose_id", "").strip()
        if not pose_id:
            continue
        if pose_id in mapped_ids:
            raise ValueError(f"duplicate pose ID in manifest: {pose_id}")
        mapped_ids.add(pose_id)
        pose = poses.get(pose_id)
        if not pose:
            raise ValueError(f"Unknown pose ID {pose_id} — update mapping, never guess")
        candidates = [
            ("finals_anime", args.anime.expanduser(), row.get("preferred_anime_filename", "").strip()),
            ("finals", args.finals.expanduser(), row.get("fallback_finals_filename", "").strip()),
        ]
        found = None
        for group, folder, name in candidates:
            if not name: continue
            if Path(name).name != name or ".." in name or "/" in name or "\\" in name:
                raise ValueError(f"unsafe source filename for {pose_id}: {name!r}")
            candidate = folder / name
            # Only explicitly mapped .png files, no directory crawling or fuzzy matches.
            if candidate.is_file() and candidate.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp", ".avif"):
                found = (group, candidate)
                break
        if not found:
            summary["missing"] += 1
            report.append({"pose_id": pose_id, "output": "", "source": "", "priority": "",
                           "action": "missing"})
            print(f"MISSING {pose_id} (no listed source file)")
            continue
        group, source = found
        # Stable-ID image alias is the authoritative match, even when source text contains
        # descriptive or generic words. All candidates in manifest are human-authored.
        targets = [pose_id + source.suffix.lower()]
        # Existing eight mapped filenames continue to load without rewriting database.
        explicit_filename = str(pose.get("imageFilename") or "").strip()
        if explicit_filename and Path(explicit_filename).name == explicit_filename:
            targets.append(explicit_filename)
        for target in dict.fromkeys(targets):
            result = make_target(source, target, pose_id, group)
            print(f"{result.upper():10} {pose_id}: {target} <- {group}/{source.name}")

    print("\nSummary:", ", ".join(f"{k}={v}" for k,v in summary.items()))
    if not args.dry_run:
        report_path = dest / "image_link_report.csv"
        with report_path.open("w", encoding="utf-8", newline="") as fp:
            writer = csv.DictWriter(fp, fieldnames=("pose_id", "output", "source", "priority", "action"))
            writer.writeheader()
            writer.writerows(report)
        print("Report:", report_path)
        # Only actual local files are advertised; no speculative browser requests.
        available = sorted(p.name for p in dest.iterdir() if p.is_file()
                           and p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp", ".gif", ".avif"))
        (dest / "available_images.js").write_text(
            "window.ACROGRAPH_AVAILABLE_IMAGES = " + json.dumps(available, ensure_ascii=True) + ";\\n",
            encoding="utf-8")
    return 0 if summary["linked"] + summary["copied"] + summary["already_ok"] + summary["planned"] else 1

if __name__ == "__main__":
    sys.exit(main())
