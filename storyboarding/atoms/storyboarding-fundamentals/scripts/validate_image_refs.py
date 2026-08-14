#!/usr/bin/env python3
"""
validate_image_refs.py
----------------------
Checks every "Reference image: images/X.jpg" line in all .md files under
a skill directory against the actual files present in the images/ folder.

Usage:
    python3 scripts/validate_image_refs.py \
        skills/storyboarding-fundamentals/ \
        --output skills/storyboarding-fundamentals/analysis/validation_report.txt

Exit code: 0 if all references valid, 1 if any broken references found.
"""

import argparse
import os
import re
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("skill_dir", help="Root of the skill directory to validate")
    parser.add_argument("--output", default=None, help="Optional output file for report")
    args = parser.parse_args()

    skill_dir = Path(args.skill_dir)
    if not skill_dir.exists():
        print(f"ERROR: Skill directory not found: {skill_dir}", file=sys.stderr)
        sys.exit(1)

    images_dir = skill_dir / "images"
    if not images_dir.exists():
        print(f"ERROR: No images/ directory found in {skill_dir}", file=sys.stderr)
        sys.exit(1)

    # Build set of actual image filenames
    actual_images = {f.name for f in images_dir.iterdir() if f.is_file()}
    print(f"Found {len(actual_images)} actual images in {images_dir}")

    # Find all .md files
    md_files = list(skill_dir.rglob("*.md"))
    print(f"Scanning {len(md_files)} markdown files...\n")

    results = []
    broken_count = 0
    ok_count = 0

    for md_file in sorted(md_files):
        content = md_file.read_text(encoding="utf-8", errors="replace")
        # Match "Reference image: images/FILENAME" or "**Reference image**: images/FILENAME" pattern
        refs = re.findall(r'(?:\*\*)?Reference image(?:\*\*)?:\s*images/([^\s\n]+)', content)

        for ref in refs:
            ref_clean = ref.strip().rstrip('`').rstrip('"').rstrip("'")
            if ref_clean in actual_images:
                status = "PASS"
                ok_count += 1
            else:
                status = "FAIL"
                broken_count += 1

            rel_path = md_file.relative_to(skill_dir)
            results.append(f"[{status}] {rel_path}: images/{ref_clean}")

    # Print report
    report_lines = [
        "=" * 60,
        "IMAGE REFERENCE VALIDATION REPORT",
        "=" * 60,
        f"Total references found: {ok_count + broken_count}",
        f"  PASS: {ok_count}",
        f"  FAIL: {broken_count}",
        "",
    ]
    report_lines += results
    report_lines += ["", "=" * 60]
    if broken_count == 0:
        report_lines.append("ALL REFERENCES VALID ✓")
    else:
        report_lines.append(f"ACTION REQUIRED: {broken_count} broken reference(s) above need fixing.")
    report_lines.append("=" * 60)

    report = "\n".join(report_lines)
    print(report)

    if args.output:
        out = Path(args.output)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(report, encoding="utf-8")
        print(f"\nReport saved to {args.output}")

    sys.exit(0 if broken_count == 0 else 1)


if __name__ == "__main__":
    main()
