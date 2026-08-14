#!/usr/bin/env python3
"""
extract_chapters.py
-------------------
Extracts per-chapter text from an EPUB, preserving inline IMAGE_MARKER
positions (with alt text and captions) so you know exactly where each image appears.
"""

import argparse
import json
import os
import re
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET


def find_opf_base(epub_path: Path):
    """Return (opf_base_dir, zipfile_or_None, epub_dir_or_None)."""
    if epub_path.is_dir():
        container_path = epub_path / "META-INF" / "container.xml"
        tree = ET.parse(container_path)
        root = tree.getroot()
        ns = {"c": "urn:oasis:names:tc:opendocument:xmlns:container"}
        rootfile = root.find(".//c:rootfile", ns)
        opf_rel = rootfile.attrib["full-path"]
        opf_base = str((epub_path / opf_rel).parent)
        return opf_base, None, epub_path
    else:
        zf = zipfile.ZipFile(epub_path, "r")
        container_xml = zf.read("META-INF/container.xml").decode("utf-8")
        root = ET.fromstring(container_xml)
        ns = {"c": "urn:oasis:names:tc:opendocument:xmlns:container"}
        rootfile = root.find(".//c:rootfile", ns)
        opf_rel = rootfile.attrib["full-path"]
        opf_base = str(Path(opf_rel).parent)
        return opf_base, zf, None


def html_to_text_with_markers(html: str) -> str:
    """Convert HTML to plain text, inserting rich IMAGE_MARKER lines for <img> tags."""
    # Handle figure tags with figcaptions first
    def fig_replace(m):
        fig_html = m.group(0)
        img_match = re.search(r'<img[^>]+src=["\']([^"\']+)["\']', fig_html, re.IGNORECASE)
        alt_match = re.search(r'alt=["\']([^"\']*)["\']', fig_html, re.IGNORECASE)
        cap_match = re.search(r'<figcaption[^>]*>(.*?)</figcaption>', fig_html, re.IGNORECASE | re.DOTALL)
        
        if img_match:
            fname = Path(img_match.group(1)).name
            alt = alt_match.group(1).strip() if alt_match else ""
            caption = re.sub(r'<[^>]+>', '', cap_match.group(1)).strip() if cap_match else ""
            
            meta_parts = []
            if alt:
                meta_parts.append(f"Alt: {alt}")
            if caption:
                meta_parts.append(f"Caption: {caption}")
            
            meta_str = (" | " + " | ".join(meta_parts)) if meta_parts else ""
            return f"\n\n[IMAGE_MARKER: {fname}{meta_str}]\n\n"
        return fig_html

    html = re.sub(r'<figure[^>]*>.*?</figure>', fig_replace, html, flags=re.IGNORECASE | re.DOTALL)

    def img_replace(m):
        img_tag = m.group(0)
        src_match = re.search(r'src=["\']([^"\']+)["\']', img_tag, re.IGNORECASE)
        alt_match = re.search(r'alt=["\']([^"\']*)["\']', img_tag, re.IGNORECASE)
        title_match = re.search(r'title=["\']([^"\']*)["\']', img_tag, re.IGNORECASE)
        
        if src_match:
            fname = Path(src_match.group(1)).name
            alt = alt_match.group(1).strip() if alt_match else ""
            title = title_match.group(1).strip() if title_match else ""
            
            meta_parts = []
            if alt:
                meta_parts.append(f"Alt: {alt}")
            if title:
                meta_parts.append(f"Title: {title}")
            
            meta_str = (" | " + " | ".join(meta_parts)) if meta_parts else ""
            return f"\n\n[IMAGE_MARKER: {fname}{meta_str}]\n\n"
        return ""

    text = re.sub(r'<img[^>]+>', img_replace, html, flags=re.IGNORECASE)

    # Replace block elements with newlines
    text = re.sub(r'<(p|div|h[1-6]|li|br|tr)[^>]*>', '\n', text, flags=re.IGNORECASE)
    text = re.sub(r'</(p|div|h[1-6]|li|tr)>', '\n', text, flags=re.IGNORECASE)

    # Strip remaining HTML tags
    text = re.sub(r'<[^>]+>', '', text)

    # Decode common HTML entities
    text = text.replace('&nbsp;', ' ').replace('&amp;', '&')
    text = text.replace('&lt;', '<').replace('&gt;', '>').replace('&quot;', '"')
    text = re.sub(r'&#\d+;', '', text)
    text = re.sub(r'&[a-zA-Z]+;', '', text)

    # Collapse excessive blank lines
    text = re.sub(r'\n{3,}', '\n\n', text)

    return text.strip()


def read_html(epub_path, opf_base, zf, href):
    """Read HTML content from epub directory or zip."""
    if epub_path and epub_path.is_dir():
        candidates = [
            Path(opf_base) / href,
            epub_path / href,
            epub_path / opf_base / href,
        ]
        for path in candidates:
            if path.exists():
                return path.read_text(encoding="utf-8", errors="replace")
        raise FileNotFoundError(f"Could not find {href} in {epub_path}")
    else:
        zip_candidates = [
            f"{opf_base}/{href}" if opf_base else href,
            href,
        ]
        for zpath in zip_candidates:
            try:
                return zf.read(zpath).decode("utf-8", errors="replace")
            except KeyError:
                continue
        raise KeyError(f"Could not find {href} in zip")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("epub_path", help="Path to EPUB file or directory")
    parser.add_argument("--spine", required=True, help="Path to chapter_image_map.json")
    parser.add_argument("--output", default="analysis/chapters/", help="Output directory")
    args = parser.parse_args()

    epub_path = Path(args.epub_path)
    if not epub_path.exists():
        print(f"ERROR: EPUB not found: {epub_path}", file=sys.stderr)
        sys.exit(1)

    spine_path = Path(args.spine)
    if not spine_path.exists():
        print(f"ERROR: Spine map not found: {spine_path}", file=sys.stderr)
        sys.exit(1)

    with open(spine_path, encoding="utf-8") as f:
        spine = json.load(f)

    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)

    opf_base, zf, epub_dir = find_opf_base(epub_path)

    errors = []
    for chapter_id, chapter_info in spine.items():
        href = chapter_info["html_file"]
        title = chapter_info["title"]

        try:
            html = read_html(epub_dir, opf_base, zf, href)
            text = html_to_text_with_markers(html)

            out_file = output_dir / f"{chapter_id}-raw.txt"
            with open(out_file, "w", encoding="utf-8") as f:
                f.write(f"=== {chapter_id.upper()}: {title} ===\n\n")
                f.write(text)
            print(f"  {chapter_id}: Wrote {len(text)} chars to {out_file.name}")

        except Exception as e:
            msg = f"  ERROR extracting {chapter_id} ({href}): {e}"
            print(msg, file=sys.stderr)
            errors.append(msg)

    if zf:
        zf.close()

    print(f"\nDone. All chapters extracted to {output_dir}")


if __name__ == "__main__":
    main()
