#!/usr/bin/env python3
"""
optimize_assets.py — Prepare client/generated photography for fast web delivery.

Features:
- Detects accidental double extensions (e.g. hero.webp.jpg, loop.mp4.mp4)
- Converts JPEG/PNG originals to WebP (resized cleanly without upscaling)
- Flags oversized files (> 450 KB) and reports exact dimensions for width/height attributes

Usage:
    python3 scripts/optimize_assets.py assets/photos --max-width 1920 --quality 82
"""
import argparse
import os
import re
import sys

DOUBLE_EXT_RE = re.compile(r"\.(webp|jpg|jpeg|png|mp4|webm)\.(webp|jpg|jpeg|png|mp4|webm)$", re.I)


def main():
    parser = argparse.ArgumentParser(description="Optimise images in a folder to WebP and audit filenames.")
    parser.add_argument("folder", help="Directory containing source images")
    parser.add_argument("--max-width", type=int, default=1920)
    parser.add_argument("--quality", type=int, default=82)
    parser.add_argument("--out-dir", default=None, help="Optional output folder (defaults to in-place .webp)")
    args = parser.parse_args()

    if not os.path.isdir(args.folder):
        print(f"Error: folder not found: {args.folder}")
        sys.exit(1)

    try:
        from PIL import Image  # type: ignore
    except ImportError:
        print("Error: Pillow is required. Install with: pip install pillow")
        sys.exit(1)

    out_dir = args.out_dir or args.folder
    os.makedirs(out_dir, exist_ok=True)

    count = 0
    for name in sorted(os.listdir(args.folder)):
        path = os.path.join(args.folder, name)
        if not os.path.isfile(path):
            continue
        if DOUBLE_EXT_RE.search(name):
            print(f"[WARN] Double extension detected: {name} — rename cleanly before deploy")

        ext = os.path.splitext(name)[1].lower()
        if ext not in {".jpg", ".jpeg", ".png"}:
            continue

        with Image.open(path) as im:
            im = im.convert("RGB") if im.mode in ("CMYK", "P") else im
            w, h = im.size
            if w > args.max_width:
                nh = int(round(h * (args.max_width / w)))
                im = im.resize((args.max_width, nh), Image.LANCZOS)
                w, h = im.size

            base = os.path.splitext(name)[0]
            out_path = os.path.join(out_dir, f"{base}.webp")
            im.save(out_path, "WEBP", quality=args.quality, method=6)
            kb = os.path.getsize(out_path) / 1024
            flag = " [LARGE]" if kb > 450 else ""
            print(f"[OK] {name} -> {base}.webp ({w}x{h}, {kb:.1f} KB){flag}")
            count += 1

    print(f"Done. Optimised {count} image(s).")


if __name__ == "__main__":
    main()
