"""Generate the "Mal Gordon Made" photo pill badge placed in the home page footer of every launch.

Writes assets/logos/mal-gordon-badge.svg and assets/logos/mal-gordon-badge.html (the
default snippet). Text is converted to outlines and the photo is embedded, so neither
file needs a font or an external request.

Also writes assets/logos/mal-gordon-badge-themed.html: the same badge as live text, styled
by --mgm-* custom properties so that it can follow each product's own design system.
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

# Themed version: the defaults below reproduce the standard badge
(out / "mal-gordon-badge-themed.html").write_text(f"""<style>
.mal-badge{{--mgm-bg:#FF5B2E;--mgm-ink:#111;--mgm-accent:var(--mgm-ink);--mgm-border:2px solid #111;--mgm-radius:999px;--mgm-photo-radius:999px;--mgm-photo-border:2px solid #111;--mgm-shadow:3px 3px 0 #111;--mgm-height:44px;--mgm-gap:8px;--mgm-font:700 17px/1 'Space Grotesk',system-ui,sans-serif;--mgm-hover-bg:var(--mgm-bg);--mgm-hover-ink:var(--mgm-ink);--mgm-focus:#2B4CFF;
display:inline-flex;align-items:center;gap:var(--mgm-gap);box-sizing:border-box;height:var(--mgm-height);padding:3px 18px 3px 3px;background:var(--mgm-bg);color:var(--mgm-ink);border:var(--mgm-border);border-radius:var(--mgm-radius);box-shadow:var(--mgm-shadow);font:var(--mgm-font);text-decoration:none;white-space:nowrap}}
.mal-badge img{{display:block;box-sizing:border-box;height:100%;width:auto;aspect-ratio:1;object-fit:cover;border:var(--mgm-photo-border);border-radius:var(--mgm-photo-radius)}}
.mal-badge b{{font:inherit;color:var(--mgm-accent)}}
.mal-badge:hover{{background:var(--mgm-hover-bg);color:var(--mgm-hover-ink)}}
.mal-badge:focus-visible{{outline:2px solid var(--mgm-focus);outline-offset:2px}}
</style>
<a class="mal-badge" href="https://malgordon.com" aria-label="{TEXT}"><img src="{uri}" alt=""><span>Mal Gordon <b>Made</b></span></a>
""")
