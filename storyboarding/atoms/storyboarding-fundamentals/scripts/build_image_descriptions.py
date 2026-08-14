#!/usr/bin/env python3
"""
build_image_descriptions.py
---------------------------
Parses all extracted chapter raw text files (ch01-raw.txt through ch38-raw.txt),
maps every [IMAGE_MARKER: filename.jpg] to its exact caption, surrounding paragraph,
and chapter context, and generates a ground-truth analysis/image_descriptions.json.
"""

import json
import re
import sys
from pathlib import Path

def main():
    chapters_dir = Path("skills/storyboarding-fundamentals/analysis/chapters")
    images_dir = Path("skills/storyboarding-fundamentals/images")
    output_json = Path("skills/storyboarding-fundamentals/analysis/image_descriptions.json")
    tiers_json = Path("skills/storyboarding-fundamentals/analysis/image_tiers.json")

    if not chapters_dir.exists():
        print(f"ERROR: {chapters_dir} does not exist. Run extract_chapters.py first.", file=sys.stderr)
        sys.exit(1)

    descriptions = {}
    tiers = {"1": [], "2": [], "3": [], "failed": []}

    # Find all actual images
    actual_images = {f.name: f for f in images_dir.iterdir() if f.is_file()}
    print(f"Total actual images in images/ : {len(actual_images)}")

    # Marker regex pattern
    marker_pattern = re.compile(r'\[IMAGE_MARKER:\s*([^\]\|]+)(?:\|([^\]]+))?\]')

    # Read each chapter file
    for chapter_file in sorted(chapters_dir.glob("*.txt")):
        ch_name = chapter_file.stem.replace("-raw", "")
        content = chapter_file.read_text(encoding="utf-8", errors="replace")

        # Split content by paragraphs
        paragraphs = [p.strip() for p in content.split("\n\n") if p.strip()]

        for idx, p in enumerate(paragraphs):
            matches = marker_pattern.findall(p)
            for m in matches:
                fname = m[0].strip()
                meta_attr = m[1].strip() if len(m) > 1 else ""

                # Look for immediately preceding or following caption text
                prev_text = paragraphs[idx-1] if idx > 0 else ""
                next_text = paragraphs[idx+1] if idx + 1 < len(paragraphs) else ""

                # Determine caption if present in next paragraph
                caption = ""
                if next_text and not next_text.startswith("[IMAGE_MARKER"):
                    caption = next_text
                elif prev_text and not prev_text.startswith("[IMAGE_MARKER"):
                    caption = prev_text

                # Check file metadata
                img_path = images_dir / fname
                file_size = img_path.stat().st_size if img_path.exists() else 0

                # Determine Tier based on file size and caption presence
                # Under 15KB or logo/decorative -> Tier 3
                if file_size < 15000 or fname.startswith(("Rous_9780385345590_epub_L", "Rous_9780385345590_epub_cv")):
                    tier = 3
                    spec_type = "decorative / icon"
                elif "diagram" in caption.lower() or "180" in caption.lower() or "axis" in caption.lower() or "shot" in caption.lower() or "panel" in caption.lower() or len(caption) > 30:
                    tier = 1
                    spec_type = "storyboard panel / technical diagram"
                else:
                    tier = 2
                    spec_type = "illustrative example"

                descriptions[fname] = {
                    "type": spec_type,
                    "filename": fname,
                    "chapter": ch_name,
                    "file_size_bytes": file_size,
                    "scene": f"Storyboarding illustration from chapter {ch_name}",
                    "subject": caption if caption else f"Illustration {fname}",
                    "key_details": f"Original caption from book: '{caption}'" if caption else "Instructional figure panel",
                    "constraints": "Preserve screen direction, framing height, and camera movement vectors",
                    "what_it_teaches": caption if caption else "Visual storyboarding principle",
                    "instructional_tier": tier,
                    "meta_attr": meta_attr
                }

                tiers[str(tier)].append(fname)

    # Make sure all actual images have at least a fallback entry
    for fname in actual_images:
        if fname not in descriptions:
            img_path = images_dir / fname
            file_size = img_path.stat().st_size
            tier = 3 if file_size < 15000 else 2
            descriptions[fname] = {
                "type": "figure / reference",
                "filename": fname,
                "chapter": "unmapped",
                "file_size_bytes": file_size,
                "scene": "Book illustration",
                "subject": f"Reference figure {fname}",
                "key_details": "Extracted figure crop",
                "constraints": "Maintain visual aspect ratio",
                "what_it_teaches": "Visual reference",
                "instructional_tier": tier
            }
            tiers[str(tier)].append(fname)

    output_json.parent.mkdir(parents=True, exist_ok=True)
    with open(output_json, "w", encoding="utf-8") as f:
        json.dump(descriptions, f, indent=2)

    with open(tiers_json, "w", encoding="utf-8") as f:
        json.dump(tiers, f, indent=2)

    print("=" * 60)
    print("GROUND-TRUTH IMAGE DESCRIPTION & TIERING COMPLETE")
    print("=" * 60)
    print(f"Total Images Processed : {len(descriptions)}")
    print(f"  Tier 1 (Full Spec)   : {len(tiers['1'])}")
    print(f"  Tier 2 (Brief Spec)  : {len(tiers['2'])}")
    print(f"  Tier 3 (Decorative)  : {len(tiers['3'])}")
    print(f"Saved descriptions to: {output_json}")
    print(f"Saved tiers to       : {tiers_json}")
    print("=" * 60)

if __name__ == "__main__":
    main()
