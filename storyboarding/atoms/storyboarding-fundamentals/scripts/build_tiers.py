#!/usr/bin/env python3
"""
build_tiers.py
--------------
Classifies extracted image descriptions from analysis/image_descriptions.json
into Tier 1 (full spec), Tier 2 (brief spec), Tier 3 (skip), and Failed.
"""

import argparse
import json
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="Classify images into Tier 1, 2, 3 based on vision descriptions.")
    parser.add_argument("--input", default="skills/storyboarding-fundamentals/analysis/image_descriptions.json",
                        help="Path to image_descriptions.json")
    parser.add_argument("--output", default="skills/storyboarding-fundamentals/analysis/image_tiers.json",
                        help="Path to save image_tiers.json")
    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        print(f"ERROR: Input file not found: {input_path}", file=sys.stderr)
        sys.exit(1)

    with open(input_path, encoding="utf-8") as f:
        descriptions = json.load(f)

    tiers = {"1": [], "2": [], "3": [], "failed": []}

    for fname, data in descriptions.items():
        if not isinstance(data, dict):
            tiers["3"].append(fname)
            continue

        if data.get("status") == "vision_failed":
            tiers["failed"].append(fname)
            continue

        tier = str(data.get("instructional_tier", 3))
        if tier not in ("1", "2", "3"):
            tier = "3"
        tiers[tier].append(fname)

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(tiers, f, indent=2)

    total = len(descriptions)
    print("=" * 50)
    print("IMAGE TIER CLASSIFICATION SUMMARY")
    print("=" * 50)
    print(f"Total Images Evaluated : {total}")
    print(f"  Tier 1 (Full Spec)   : {len(tiers['1'])}")
    print(f"  Tier 2 (Brief Spec)  : {len(tiers['2'])}")
    print(f"  Tier 3 (Decorative)  : {len(tiers['3'])}")
    print(f"  Failed Vision Pass   : {len(tiers['failed'])}")
    print("=" * 50)
    print(f"Saved to: {output_path}")


if __name__ == "__main__":
    main()
