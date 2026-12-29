"""Generate the "Mal Gordon Made" pill badge placed in the home page footer of every launch.

Writes assets/logos/mal-gordon-badge.svg (text converted to outlines, so no font is
needed) and assets/logos/mal-gordon-badge.html (the snippet to paste into a product).
"""
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

ROOT = Path(__file__).resolve().parent.parent
FONT = next(p for p in sorted((ROOT / "scripts/fonts").iterdir())
            if "grotesk" in p.name.lower() and p.suffix in {".ttf", ".otf", ".woff2"})
TEXT, SIZE, H, PAD, SHADOW, STROKE = "Mal Gordon Made", 17, 40, 20, 3, 2

font = TTFont(FONT)
if "fvar" in font:
    font = instantiateVariableFont(font, {"wght": 700})
glyphs, cmap = font.getGlyphSet(), font.getBestCmap()
k = SIZE / font["head"].unitsPerEm
cap = font["OS/2"].sCapHeight * k
pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
x, base = float(PAD), H / 2 + cap / 2
for ch in TEXT:
    g = glyphs[cmap[ord(ch)]]
    g.draw(TransformPen(pen, (k, 0, 0, -k, x, base)))
    x += g.width * k - 0.02 * SIZE
w = round(x + 0.02 * SIZE + PAD)
W, HT, r, i = w + SHADOW, H + SHADOW, H / 2, STROKE / 2


def svg(attrs):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{HT}" viewBox="0 0 {W} {HT}" {attrs}>'
            f'<rect x="{SHADOW}" y="{SHADOW}" width="{w}" height="{H}" rx="{r:g}" fill="#111"/>'
            f'<rect x="{i:g}" y="{i:g}" width="{w - STROKE}" height="{H - STROKE}" rx="{r - i:g}" '
            f'fill="#FF5B2E" stroke="#111" stroke-width="{STROKE}"/>'
            f'<path fill="#111" d="{pen.getCommands()}"/></svg>')


out = ROOT / "assets/logos"
(out / "mal-gordon-badge.svg").write_text(svg('role="img" aria-label="Mal Gordon Made"') + "\n")
(out / "mal-gordon-badge.html").write_text(
    '<a href="https://malgordon.com" aria-label="Mal Gordon Made" '
    'style="display:inline-block;line-height:0;text-decoration:none">'
    + svg('aria-hidden="true" focusable="false" style="display:block"') + "</a>\n")
