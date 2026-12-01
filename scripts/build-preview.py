"""Build a single-file preview of the site with every image embedded.

Usage:  python3 scripts/build-preview.py            -> writes dist/preview.html

The hosted site (index.html + img/) needs no build step. This preview copy is
only for places that cannot serve a separate image folder, such as a Claude
artifact preview or sharing one file by email/WhatsApp.
"""
import base64
import io
import pathlib
import re

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "index.html"
OUT = ROOT / "dist" / "preview.html"
LARGE = {"hero.jpg", "plane.jpg"}  # full-width photos keep more pixels

cache = {}


def encode(name: str) -> str:
    if name in cache:
        return cache[name]
    im = Image.open(ROOT / "img" / name)
    buf = io.BytesIO()
    if name.endswith(".png"):
        im.save(buf, "PNG", optimize=True)
        mime = "image/png"
    else:
        im = im.convert("RGB")
        limit = 1600 if name in LARGE else 900
        im.thumbnail((limit, limit), Image.LANCZOS)
        im.save(buf, "JPEG", quality=72, optimize=True, progressive=True)
        mime = "image/jpeg"
    cache[name] = f"data:{mime};base64," + base64.b64encode(buf.getvalue()).decode()
    return cache[name]


html = SRC.read_text(encoding="utf-8")
out = re.sub(
    r"([\"'(])img/([\w.-]+\.(?:jpg|png))",
    lambda m: m.group(1) + encode(m.group(2)),
    html,
)
OUT.parent.mkdir(exist_ok=True)
OUT.write_text(out, encoding="utf-8")
print(f"{len(cache)} images embedded -> {OUT.relative_to(ROOT)} ({len(out) // 1024} KB)")
