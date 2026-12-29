"""Generate the "Mal Gordon Made" photo pill badge placed in the home page footer of every launch.

Writes assets/logos/mal-gordon-badge.svg and assets/logos/mal-gordon-badge.html (the
snippet to paste into a product). Text is converted to outlines and the photo is
embedded, so neither file needs a font or an external request.
Requires: fonttools, Pillow.
"""
import base64
import io
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
TEXT, SIZE, H, SHADOW = "Mal Gordon Made", 17, 44, 3
INK, ORANGE = "#111", "#FF5B2E"
FACE = (365, 38, 915, 588)  # head crop in the 1254px profile photo

# Text outlines
font = instantiateVariableFont(TTFont(ROOT / "scripts/fonts/SpaceGrotesk-Variable.ttf"), {"wght": 700})
glyphs, cmap = font.getGlyphSet(), font.getBestCmap()
k = SIZE / font["head"].unitsPerEm
base = H / 2 + font["OS/2"].sCapHeight * k / 2
pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
x = float(H + 4)
for ch in TEXT:
    g = glyphs[cmap[ord(ch)]]
    g.draw(TransformPen(pen, (k, 0, 0, -k, x, base)))
    x += g.width * k - 0.02 * SIZE
w = round(x + 0.02 * SIZE + 18)

# Photo, stored at 3x display size
buf = io.BytesIO()
photo = Image.open(ROOT / "assets/malcolm-gordon.jpg").convert("RGB").crop(FACE)
photo.resize((108, 108), Image.LANCZOS).save(buf, "JPEG", quality=84, optimize=True)
uri = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()

W, HT, c, r = w + SHADOW, H + SHADOW, H // 2, H // 2 - 5


def svg(attrs):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{HT}" viewBox="0 0 {W} {HT}" {attrs}>'
            f'<rect x="{SHADOW}" y="{SHADOW}" width="{w}" height="{H}" rx="{c}" fill="{INK}"/>'
            f'<rect x="1" y="1" width="{w - 2}" height="{H - 2}" rx="{c - 1}" fill="{ORANGE}" stroke="{INK}" stroke-width="2"/>'
            f'<clipPath id="mal-badge-photo"><circle cx="{c}" cy="{c}" r="{r}"/></clipPath>'
            f'<image href="{uri}" x="{c - r}" y="{c - r}" width="{2 * r}" height="{2 * r}" clip-path="url(#mal-badge-photo)"/>'
            f'<circle cx="{c}" cy="{c}" r="{r}" fill="none" stroke="{INK}" stroke-width="2"/>'
            f'<path fill="{INK}" d="{pen.getCommands()}"/></svg>')


out = ROOT / "assets/logos"
(out / "mal-gordon-badge.svg").write_text(svg(f'role="img" aria-label="{TEXT}"') + "\n")
(out / "mal-gordon-badge.html").write_text(
    f'<a href="https://malgordon.com" aria-label="{TEXT}" '
    'style="display:inline-block;line-height:0;text-decoration:none">'
    + svg('aria-hidden="true" focusable="false" style="display:block"') + "</a>\n")
