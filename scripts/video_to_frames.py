#!/usr/bin/env python3
"""Convert a short MP4/MOV video into a lightweight WebP frame sequence + manifest.json
for 60fps scroll-scrubbed <canvas> storytelling (Tier 1).

Usage:
  python3 scripts/video_to_frames.py input.mp4 --out assets/story-frames --fps 12 --width 1280 --quality 78

Requirements:
  ffmpeg installed on PATH (e.g. `brew install ffmpeg` or `sudo apt install ffmpeg`)
"""
import argparse
import json
import pathlib
import shutil
import subprocess
import sys


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Extract WebP frame sequence and manifest.json from a video.")
    parser.add_argument("video", help="Input video file (.mp4, .mov, .webm)")
    parser.add_argument("--out", default="assets/story-frames", help="Output directory for WebP frames")
    parser.add_argument("--fps", type=int, default=12, help="Frames per second to extract (default: 12; ~72 frames for 6s)")
    parser.add_argument("--width", type=int, default=1280, help="Target frame width in px, height auto-scaled (default: 1280)")
    parser.add_argument("--quality", type=int, default=78, help="WebP quality 1-100 (default: 78)")
    args = parser.parse_args(argv)

    if not shutil.which("ffmpeg"):
        print("ffmpeg not found on PATH. Install it first (e.g. `brew install ffmpeg` or `sudo apt install ffmpeg`).", file=sys.stderr)
        return 2

    src = pathlib.Path(args.video)
    if not src.exists():
        print(f"Input video not found: {src}", file=sys.stderr)
        return 1

    out_dir = pathlib.Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    pattern = str(out_dir / "frame_%03d.webp")
    cmd = [
        "ffmpeg", "-y", "-i", str(src),
        "-vf", f"fps={args.fps},scale={args.width}:-2:flags=lanczos",
        "-c:v", "libwebp", "-quality", str(args.quality),
        pattern,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print(res.stderr, file=sys.stderr)
        return res.returncode

    frames = sorted(p.name for p in out_dir.glob("frame_*.webp"))
    manifest = {
        "source": src.name,
        "fps": args.fps,
        "width": args.width,
        "frameCount": len(frames),
        "frames": frames,
    }
    manifest_path = out_dir / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    total_kb = sum((out_dir / f).stat().st_size for f in frames) // 1024
    print(f"Extracted {len(frames)} WebP frames ({total_kb} KB total) -> {out_dir.resolve()}")
    print(f"Manifest saved to: {manifest_path.resolve()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
