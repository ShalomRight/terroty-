#!/usr/bin/env python3
"""
build_animated_storytelling_descriptions.py
--------------------------------------------
Maps all 80 extracted PDF images from Animated Storytelling by Liz Blazer
to their exact book pages, chapters, and surrounding text context.
Generates analysis/image_descriptions.json and analysis/image_tiers.json.
"""

import json
import os
import re
import sys
from pathlib import Path

def main():
    skill_dir = Path("skills/animated-storytelling")
    analysis_dir = skill_dir / "analysis"
    images_dir = skill_dir / "images"

    with open(analysis_dir / "page_image_map.json", encoding="utf-8") as f:
        pmap = json.load(f)

    # Chapter page boundaries
    chapter_starts = [
        (1, 9, "ch00", "Front Matter & Table of Contents"),
        (10, 20, "ch01", "Pre-Production"),
        (21, 36, "ch02", "Storytelling"),
        (37, 50, "ch03", "Storyboarding"),
        (51, 62, "ch04", "Color Sense"),
        (63, 76, "ch05", "Weird Science"),
        (77, 87, "ch06", "Sound Ideas"),
        (88, 97, "ch07", "Design Wonderland"),
        (98, 109, "ch08", "Technique"),
        (110, 118, "ch09", "Animate!"),
        (119, 139, "ch10", "Show and Tell")
    ]

    def get_chapter(page_num):
        for start, end, ch_id, ch_name in chapter_starts:
            if start <= page_num <= end:
                return ch_id, ch_name
        return "ch10", "Show and Tell"

    descriptions = {}
    tiers = {"1": [], "2": [], "3": [], "failed": []}

    actual_images = sorted([f.name for f in images_dir.iterdir() if f.is_file()])
    print(f"Total actual extracted PDF images: {len(actual_images)}")

    for fname in actual_images:
        # Parse page number from page_NNN_img_MM.jpg
        m = re.match(r'page_(\d+)_img_(\d+)', fname)
        if not m:
            continue

        page_num = int(m.group(1))
        ch_id, ch_name = get_chapter(page_num)

        # Read page text from chapters/page_NNN.txt
        page_file = analysis_dir / "chapters" / f"page_{page_num:03d}.txt"
        page_text = ""
        if page_file.exists():
            page_text = page_file.read_text(encoding="utf-8", errors="replace")
            # Strip marker line
            page_text = re.sub(r'=== PAGE \d+ ===', '', page_text)
            page_text = re.sub(r'\[IMAGE_MARKER: [^\]]+\]', '', page_text).strip()

        img_path = images_dir / fname
        file_size = img_path.stat().st_size

        # Determine Tier
        if file_size < 15000:
            tier = 3
            spec_type = "icon / decorative graphic"
        elif any(k in page_text.lower() for k in ["figure", "example", "storyboard", "palette", "beat", "color", "design", "layout", "timing"]):
            tier = 1
            spec_type = "animated storytelling illustration / design pattern"
        else:
            tier = 2
            spec_type = "illustrative example"

        first_line = page_text.split('\n')[0] if page_text else f"Page {page_num} illustration"

        descriptions[fname] = {
            "type": spec_type,
            "filename": fname,
            "page": page_num,
            "chapter": ch_id,
            "chapter_name": ch_name,
            "file_size_bytes": file_size,
            "scene": f"Animated Storytelling chapter '{ch_name}' (Page {page_num})",
            "subject": first_line[:120] if first_line else f"Page {page_num} figure",
            "key_details": f"Page context: {page_text[:200]}...",
            "constraints": "Maintain animation design principles and visual hierarchy",
            "what_it_teaches": f"Teaches key concept from Chapter '{ch_name}': {first_line[:100]}",
            "instructional_tier": tier
        }

        tiers[str(tier)].append(fname)

    with open(analysis_dir / "image_descriptions.json", "w", encoding="utf-8") as f:
        json.dump(descriptions, f, indent=2)

    with open(analysis_dir / "image_tiers.json", "w", encoding="utf-8") as f:
        json.dump(tiers, f, indent=2)

    print("=" * 60)
    print("ANIMATED STORYTELLING IMAGE DESCRIPTIONS & TIERS COMPLETE")
    print("=" * 60)
    print(f"Total Images Processed : {len(descriptions)}")
    print(f"  Tier 1 (Full Spec)   : {len(tiers['1'])}")
    print(f"  Tier 2 (Brief Spec)  : {len(tiers['2'])}")
    print(f"  Tier 3 (Decorative)  : {len(tiers['3'])}")
    print(f"Saved descriptions to: {analysis_dir / 'image_descriptions.json'}")
    print(f"Saved tiers to       : {analysis_dir / 'image_tiers.json'}")
    print("=" * 60)

if __name__ == "__main__":
    main()
