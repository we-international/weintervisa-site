"""Make light WebP copies of the site's JPG/PNG images and record every image's size.

Run locally (needs Pillow) after new images land in assets/img/:
    python3 tools/optimize_images.py

- For each assets/img/<name>.jpg|.jpeg|.png it writes assets/img/<name>.webp (max 1200 px wide,
  quality 78) unless a .webp with that name already exists. The original stays: link previews
  (og:image) keep using the JPG because some chat apps do not read WebP.
- It writes assets/img/sizes.json = {"<file name>": [width, height]} for every image, so build.py
  can add width/height to <img> tags (no layout jump) without needing Pillow in CI.
"""
import json
from pathlib import Path

from PIL import Image

IMG = Path(__file__).resolve().parent.parent / "assets" / "img"
MAX_W = 1200
QUALITY = 78


def main():
    made = 0
    saved = 0
    for src in sorted(IMG.iterdir()):
        if src.suffix.lower() not in (".jpg", ".jpeg", ".png"):
            continue
        dst = src.with_suffix(".webp")
        if dst.exists():
            continue
        with Image.open(src) as im:
            im = im.convert("RGBA" if im.mode in ("RGBA", "LA", "P") else "RGB")
            if im.width > MAX_W:
                im = im.resize((MAX_W, round(im.height * MAX_W / im.width)), Image.LANCZOS)
            im.save(dst, "WEBP", quality=QUALITY, method=6)
        made += 1
        saved += src.stat().st_size - dst.stat().st_size
    sizes = {}
    for f in sorted(IMG.iterdir()):
        if f.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp"):
            with Image.open(f) as im:
                sizes[f.name] = [im.width, im.height]
    (IMG / "sizes.json").write_text(json.dumps(sizes, indent=0, sort_keys=True) + "\n")
    print(f"{made} WebP copies made, {saved // 1024} KB lighter; sizes.json has {len(sizes)} images")


if __name__ == "__main__":
    main()
