#!/usr/bin/env python3
"""
extract_pdf_assets.py
---------------------
Extracts images and page-by-page text from 'Animated Storytelling - Liz Blazer.pdf'
using pdfminer.
"""

import json
import os
import sys
from pathlib import Path
from pdfminer.high_level import extract_pages
from pdfminer.layout import LTImage, LTContainer, LTChar, LTTextContainer

def save_image(lt_image, out_path):
    try:
        stream = lt_image.stream
        if not stream:
            return False
        data = stream.get_data()
        if not data or len(data) < 100:
            return False

        # Determine extension from stream filter / data signature
        ext = ".jpg"
        if data.startswith(b"\x89PNG"):
            ext = ".png"
        elif data.startswith(b"\xff\xd8"):
            ext = ".jpg"

        final_path = out_path.with_suffix(ext)
        final_path.write_bytes(data)
        return final_path.name
    except Exception as e:
        return False

def get_elements(container):
    images = []
    text_parts = []
    for elem in container:
        if isinstance(elem, LTImage):
            images.append(elem)
        elif isinstance(elem, LTTextContainer):
            text_parts.append(elem.get_text())
        elif isinstance(elem, LTContainer):
            sub_imgs, sub_txt = get_elements(elem)
            images.extend(sub_imgs)
            text_parts.extend(sub_txt)
    return images, text_parts

def main():
    pdf_path = Path("books/Filmmaking e-Books/Animated Storytelling - Liz Blazer.pdf")
    out_dir = Path("skills/animated-storytelling/images")
    analysis_dir = Path("skills/animated-storytelling/analysis")
    chapters_dir = analysis_dir / "chapters"

    out_dir.mkdir(parents=True, exist_ok=True)
    chapters_dir.mkdir(parents=True, exist_ok=True)

    print(f"Extracting pages & images from {pdf_path}...")

    page_map = {}
    saved_images = []

    for i, page_layout in enumerate(extract_pages(pdf_path)):
        page_num = i + 1
        images, text_parts = get_elements(page_layout)
        page_text = "\n".join(text_parts).strip()

        img_filenames = []
        for img_idx, lt_img in enumerate(images):
            raw_path = out_dir / f"page_{page_num:03d}_img_{img_idx+1:02d}"
            saved_fname = save_image(lt_img, raw_path)
            if saved_fname:
                img_filenames.append(saved_fname)
                saved_images.append(saved_fname)

        page_map[f"page_{page_num:03d}"] = {
            "page_num": page_num,
            "images": img_filenames,
            "text_length": len(page_text)
        }

        # Write page text with image markers
        page_file = chapters_dir / f"page_{page_num:03d}.txt"
        with open(page_file, "w", encoding="utf-8") as f:
            f.write(f"=== PAGE {page_num:03d} ===\n\n")
            for img_fname in img_filenames:
                f.write(f"[IMAGE_MARKER: {img_fname}]\n\n")
            f.write(page_text)

    # Save page map
    with open(analysis_dir / "page_image_map.json", "w", encoding="utf-8") as f:
        json.dump(page_map, f, indent=2)

    print("=" * 60)
    print("PDF ASSET EXTRACTION COMPLETE")
    print("=" * 60)
    print(f"Total Pages Processed : {len(page_map)}")
    print(f"Total Images Saved    : {len(saved_images)}")
    print(f"Saved images to       : {out_dir}")
    print(f"Saved page map to     : {analysis_dir / 'page_image_map.json'}")
    print("=" * 60)

if __name__ == "__main__":
    main()
