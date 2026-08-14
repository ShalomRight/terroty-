#!/usr/bin/env python3
"""
map_epub_spine.py
-----------------
Parses an EPUB file (or unzipped EPUB directory) to extract the spine order
and build a chapter → image filename mapping.

Usage:
    python3 scripts/map_epub_spine.py \
        "books/Filmmaking e-Books/Storyboarding Essentials.epub" \
        --output analysis/chapter_image_map.json

Output: JSON file mapping chapter IDs to titles and image filenames.
"""

import argparse
import json
import os
import re
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET


def find_opf(epub_path: Path) -> tuple[ET.Element, str]:
    """Return (OPF root element, base_dir_within_epub)."""
    if epub_path.is_dir():
        container_path = epub_path / "META-INF" / "container.xml"
        if not container_path.exists():
            print(f"ERROR: No META-INF/container.xml found in {epub_path}", file=sys.stderr)
            sys.exit(1)
        tree = ET.parse(container_path)
        root = tree.getroot()
        ns = {"c": "urn:oasis:names:tc:opendocument:xmlns:container"}
        rootfile = root.find(".//c:rootfile", ns)
        opf_rel = rootfile.attrib["full-path"]
        opf_abs = epub_path / opf_rel
        opf_base = str(opf_abs.parent)
        tree2 = ET.parse(opf_abs)
        return tree2.getroot(), opf_base, None  # no ZipFile for dir-based
    else:
        zf = zipfile.ZipFile(epub_path, "r")
        container_xml = zf.read("META-INF/container.xml").decode("utf-8")
        root = ET.fromstring(container_xml)
        ns = {"c": "urn:oasis:names:tc:opendocument:xmlns:container"}
        rootfile = root.find(".//c:rootfile", ns)
        opf_rel = rootfile.attrib["full-path"]
        opf_base = str(Path(opf_rel).parent)
        opf_xml = zf.read(opf_rel).decode("utf-8")
        opf_root = ET.fromstring(opf_xml)
        return opf_root, opf_base, zf


def extract_images_from_html(html_content: str) -> list[str]:
    """Pull all src values from <img> tags in HTML content."""
    return re.findall(r'<img[^>]+src=["\']([^"\']+)["\']', html_content, re.IGNORECASE)


def main():
    parser = argparse.ArgumentParser(description="Map EPUB spine to chapter→image mapping")
    parser.add_argument("epub_path", help="Path to EPUB file or unzipped EPUB directory")
    parser.add_argument("--output", default="analysis/chapter_image_map.json",
                        help="Output JSON file path")
    args = parser.parse_args()

    epub_path = Path(args.epub_path)
    if not epub_path.exists():
        print(f"ERROR: EPUB path does not exist: {epub_path}", file=sys.stderr)
        sys.exit(1)

    print(f"Parsing EPUB: {epub_path}")
    opf_root, opf_base, zf = find_opf(epub_path)

    # Namespace handling
    ns_opf = {"opf": "http://www.idpf.org/2007/opf",
               "dc": "http://purl.org/dc/elements/1.1/"}

    # Build id→href manifest
    manifest = {}
    for item in opf_root.findall(".//opf:item", ns_opf):
        manifest[item.attrib["id"]] = {
            "href": item.attrib["href"],
            "media_type": item.attrib.get("media-type", "")
        }

    # Get spine order
    spine_items = opf_root.findall(".//opf:itemref", ns_opf)
    spine_ids = [item.attrib["idref"] for item in spine_items]

    chapter_map = {}
    for i, item_id in enumerate(spine_ids):
        if item_id not in manifest:
            print(f"  WARNING: spine item '{item_id}' not in manifest, skipping")
            continue

        href = manifest[item_id]["href"]
        media_type = manifest[item_id]["media_type"]

        # Only process HTML/XHTML content files
        if "html" not in media_type and not href.endswith((".html", ".xhtml", ".htm")):
            continue

        # Read HTML content
        try:
            if epub_path.is_dir():
                html_path = epub_path / opf_base / href
                if not html_path.exists():
                    html_path = epub_path / href
                html_content = html_path.read_text(encoding="utf-8", errors="replace")
            else:
                zip_path = f"{opf_base}/{href}" if opf_base else href
                try:
                    html_content = zf.read(zip_path).decode("utf-8", errors="replace")
                except KeyError:
                    html_content = zf.read(href).decode("utf-8", errors="replace")
        except Exception as e:
            print(f"  WARNING: Could not read {href}: {e}")
            continue

        # Extract title from <title> or first <h1>/<h2>
        title_match = re.search(r'<title[^>]*>([^<]+)</title>', html_content, re.IGNORECASE)
        h1_match = re.search(r'<h[12][^>]*>([^<]+)</h[12]>', html_content, re.IGNORECASE)
        title = ""
        if title_match:
            title = title_match.group(1).strip()
        elif h1_match:
            title = h1_match.group(1).strip()
        # Strip HTML tags from title
        title = re.sub(r'<[^>]+>', '', title).strip()

        # Extract image references
        img_srcs = extract_images_from_html(html_content)
        # Normalize paths — get just the filename
        img_filenames = []
        for src in img_srcs:
            fname = Path(src).name
            if fname:
                img_filenames.append(fname)

        chapter_id = f"ch{i+1:02d}"
        chapter_map[chapter_id] = {
            "title": title or f"Chapter {i+1}",
            "spine_index": i,
            "html_file": href,
            "item_id": item_id,
            "images": img_filenames
        }
        print(f"  {chapter_id}: '{title}' — {len(img_filenames)} images")

    if zf:
        zf.close()

    # Write output
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(chapter_map, f, indent=2, ensure_ascii=False)

    total_images = sum(len(v["images"]) for v in chapter_map.values())
    print(f"\nDone. {len(chapter_map)} chapters, {total_images} total image references.")
    print(f"Output: {output_path}")


if __name__ == "__main__":
    main()
