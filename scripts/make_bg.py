"""Turn the three cover-art images (portrait, square, landscape) into heavily blurred, colour-only backgrounds.
Usage (from the repo root): python3 scripts/make_bg.py portrait.jpg square.jpg landscape.jpg
Writes assets/bg-portrait.webp, assets/bg-square.webp, assets/bg-landscape.webp.
Shrink to 160px, blur three times, add 20% saturation, upscale to 720px and blur once more,
so nothing of the artwork stays recognisable, only its colours. Keep the original covers out of the repo."""
import sys
from pathlib import Path
from PIL import Image, ImageFilter, ImageEnhance

out = Path(__file__).resolve().parent.parent / "assets"
for name, path in zip(("portrait", "square", "landscape"), sys.argv[1:4]):
    im = Image.open(path).convert("RGB"); w, h = im.size
    s = 160 / max(w, h); small = im.resize((max(1, round(w * s)), max(1, round(h * s))), Image.LANCZOS)
    for _ in range(3): small = small.filter(ImageFilter.GaussianBlur(7))
    small = ImageEnhance.Color(small).enhance(1.2)
    s2 = 720 / max(w, h); big = small.resize((round(w * s2), round(h * s2)), Image.BICUBIC).filter(ImageFilter.GaussianBlur(10))
    big.save(out / f"bg-{name}.webp", "WEBP", quality=82, method=6)
    print("wrote", out / f"bg-{name}.webp")
