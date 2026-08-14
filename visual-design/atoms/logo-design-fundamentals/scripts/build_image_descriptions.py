#!/usr/bin/env python3
"""
build_image_descriptions.py
---------------------------
Parses extracted raw chapter text files for Logos that Last,
maps every [IMAGE_MARKER: filename.jpg] to its exact caption, surrounding text,
and chapter context, and generates analysis/image_descriptions.json & image_tiers.json.
"""

import json
import re
import sys
from pathlib import Path

def main():
    skill_dir = Path("skills/logo-design-fundamentals")
    chapters_dir = skill_dir / "analysis" / "chapters"
    images_dir = skill_dir / "images"
    output_json = skill_dir / "analysis" / "image_descriptions.json"
    tiers_json = skill_dir / "analysis" / "image_tiers.json"

    if not chapters_dir.exists():
        print(f"ERROR: {chapters_dir} does not exist.", file=sys.stderr)
        sys.exit(1)

    descriptions = {}
    tiers = {"1": [], "2": [], "3": [], "failed": []}

    actual_images = {f.name: f for f in images_dir.iterdir() if f.is_file()}
    print(f"Total actual images in images/: {len(actual_images)}")

    marker_pattern = re.compile(r'\[IMAGE_MARKER:\s*([^\]\|]+)(?:\|([^\]]+))?\]')

    for chapter_file in sorted(chapters_dir.glob("*.txt")):
        ch_name = chapter_file.stem.replace("-raw", "")
        content = chapter_file.read_text(encoding="utf-8", errors="replace")

        paragraphs = [p.strip() for p in content.split("\n\n") if p.strip()]

        for idx, p in enumerate(paragraphs):
            matches = marker_pattern.findall(p)
            for m in matches:
                fname = m[0].strip()
                meta_attr = m[1].strip() if len(m) > 1 else ""

                prev_text = paragraphs[idx-1] if idx > 0 else ""
                next_text = paragraphs[idx+1] if idx + 1 < len(paragraphs) else ""

                caption = ""
                if next_text and not next_text.startswith("[IMAGE_MARKER"):
                    caption = next_text
                elif prev_text and not prev_text.startswith("[IMAGE_MARKER"):
                    caption = prev_text

                img_path = images_dir / fname
                file_size = img_path.stat().st_size if img_path.exists() else 0

                if file_size < 15000:
                    tier = 3
                    spec_type = "logo mark detail / icon"
                elif any(k in caption.lower() for k in ["logo", "brand", "grid", "sketch", "badge", "mark", "type", "symbol", "icon"]):
                    tier = 1
                    spec_type = "logo design system / brand mark spec"
                else:
                    tier = 2
                    spec_type = "visual branding example"

                descriptions[fname] = {
                    "type": spec_type,
                    "filename": fname,
                    "chapter": ch_name,
                    "file_size_bytes": file_size,
                    "scene": f"Logo design illustration from chapter {ch_name}",
                    "subject": caption[:120] if caption else f"Brand mark illustration {fname}",
                    "key_details": f"Original caption/context: '{caption[:200]}'" if caption else "Logo design figure",
                    "constraints": "Preserve geometric proportions, grid alignment, typography, and negative space balance",
                    "what_it_teaches": caption[:100] if caption else "Core visual branding principle",
                    "instructional_tier": tier,
                    "meta_attr": meta_attr
                }

                tiers[str(tier)].append(fname)

    # Fallback for unmapped images
    for fname in actual_images:
        if fname not in descriptions:
            img_path = images_dir / fname
            file_size = img_path.stat().st_size
            tier = 3 if file_size < 15000 else 2
            descriptions[fname] = {
                "type": "brand mark reference",
                "filename": fname,
                "chapter": "unmapped",
                "file_size_bytes": file_size,
                "scene": "Book illustration",
                "subject": f"Reference figure {fname}",
                "key_details": "Extracted brand asset figure crop",
                "constraints": "Maintain geometry and aspect ratio",
                "what_it_teaches": "Visual brand reference",
                "instructional_tier": tier
            }
            tiers[str(tier)].append(fname)

    output_json.parent.mkdir(parents=True, exist_ok=True)
    with open(output_json, "w", encoding="utf-8") as f:
        json.dump(descriptions, f, indent=2)

    with open(tiers_json, "w", encoding="utf-8") as f:
        json.dump(tiers, f, indent=2)

    print("=" * 60)
    print("LOGOS THAT LAST IMAGE DESCRIPTION & TIERING COMPLETE")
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
