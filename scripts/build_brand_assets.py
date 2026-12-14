"""Launch Pad brand assets: favicons, app icons and Open Graph images.

Usage: python3 scripts/build_brand_assets.py
Needs Pillow and cairosvg. Fonts live in scripts/fonts/.
"""
import io
import json
import os
import textwrap

import cairosvg
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(ROOT, 'scripts', 'fonts')
INK, PAPER, WHITE = '#111111', '#F4F1EA', '#FFFFFF'
ORANGE, BLUE, LIME = '#FF5B2E', '#2B4CFF', '#C9F24A'
P30_YELLOW, P30_NAVY = '#FFD21F', '#0F1B3D'
TAG = {'Games': '#FFB8E0', 'Christmas': '#FFD2B8', 'Creative tools': LIME, 'Puzzles': '#BFD7FF', 'Productivity': '#BFD7FF', 'Web': '#EDE8DD',
       'Video': '#FFE27A', 'Photos': '#FFE27A', 'Writing': '#FFE27A', 'AI': '#D9C8FF', 'Education': '#D9C8FF', 'Health': '#BFF0D8',
       'Community': '#BFF0D8', 'Social': '#BFF0D8', 'Music': '#FFC7A8', 'Finance': '#C8F0E0'}


def grotesk(size):
    f = ImageFont.truetype(os.path.join(FONTS, 'SpaceGrotesk-Variable.ttf'), size)
    try:
        f.set_variation_by_name('Bold')
    except Exception:
        pass
    return f


def inter(size, weight='SemiBold'):
    return ImageFont.truetype(os.path.join(FONTS, f'Inter-{weight}.ttf'), size)


MONOGRAM = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
            '<circle cx="32" cy="32" r="29" fill="#FF5B2E" stroke="#111111" stroke-width="4"/>'
            '<text x="32" y="40.5" text-anchor="middle" font-family="Space Grotesk, sans-serif" font-weight="700" font-size="25" fill="#111111" letter-spacing="-1">mg</text></svg>')


def app_icon(size):
    """Square app icon: orange field, ink ring, mg monogram."""
    im = Image.new('RGB', (size, size), ORANGE)
    dr = ImageDraw.Draw(im)
    f = grotesk(int(size * 0.44))
    dr.text((size / 2, size / 2), 'mg', font=f, fill=INK, anchor='mm')
    return im


def rounded(dr, box, r, fill, outline=INK, width=4):
    dr.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def card(dr, box, r, fill, shadow=10, width=4):
    x0, y0, x1, y1 = box
    dr.rounded_rectangle((x0 + shadow, y0 + shadow, x1 + shadow, y1 + shadow), r, fill=INK)
    rounded(dr, box, r, fill, width=width)


def pill(dr, xy, text, font, fill, pad=(16, 8), outline=INK, width=3, color=INK):
    x, y = xy
    w = dr.textlength(text, font=font)
    h = font.size
    box = (x, y, x + w + pad[0] * 2, y + h + pad[1] * 2)
    dr.rounded_rectangle(box, (box[3] - box[1]) / 2, fill=fill, outline=outline, width=width)
    dr.text((x + pad[0], y + pad[1] + h * 0.42), text, font=font, fill=color, anchor='lm')
    return box[2]


def wrap(dr, text, font, max_w):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if dr.textlength(t, font=font) <= max_w:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def badge(im, dr, x, y):
    badge_svg = open(os.path.join(ROOT, 'assets', 'logos', '30p30d-launch-badge.svg')).read()
    b = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=badge_svg.encode(), output_width=40, output_height=40))).convert('RGBA')
    f = grotesk(20)
    text = 'Part of 30 Products 30 Days'
    w = dr.textlength(text, font=f) + 76
    dr.rounded_rectangle((x + 5, y + 5, x + w + 5, y + 58), 28, fill=P30_NAVY)
    dr.rounded_rectangle((x, y, x + w, y + 53), 27, fill=P30_YELLOW, outline=P30_NAVY, width=4)
    im.paste(b, (int(x + 10), int(y + 7)), b)
    dr.text((x + 58, y + 27), text, font=f, fill=P30_NAVY, anchor='lm')


def og_home(total, first_month):
    im = Image.new('RGB', (1200, 630), PAPER)
    dr = ImageDraw.Draw(im)
    card(dr, (48, 48, 1142, 572), 26, ORANGE, shadow=12)
    photo = Image.open(os.path.join(ROOT, 'assets', 'malcolm-gordon.jpg')).convert('RGB').resize((96, 96), Image.LANCZOS)
    mask = Image.new('L', (96, 96), 0); ImageDraw.Draw(mask).ellipse((0, 0, 95, 95), fill=255)
    dr.ellipse((92, 92, 196, 196), fill=WHITE, outline=INK, width=4)
    im.paste(photo, (96, 96), mask)
    dr.ellipse((92, 92, 196, 196), outline=INK, width=4)
    dr.text((216, 144), 'Mal Gordon', font=grotesk(36), fill=INK, anchor='lm')
    f = grotesk(68)
    dr.text((96, 236), 'I build things.', font=f, fill=INK)
    dr.text((96, 310), "Here's all of them.", font=f, fill=INK)
    dr.text((96, 420), 'malgordon.com', font=inter(26, 'Bold'), fill=INK)
    badge(im, dr, 96, 470)
    card(dr, (800, 150, 1080, 300), 18, LIME, shadow=6)
    dr.text((830, 168), str(total), font=grotesk(80), fill=INK)
    dr.text((830, 262), f'PRODUCTS SINCE {first_month.upper()}', font=inter(15, 'Bold'), fill=INK)
    card(dr, (800, 330, 1080, 460), 18, WHITE, shadow=6)
    dr.text((830, 352), 'Games, tools', font=grotesk(32), fill=INK)
    dr.text((830, 390), '& simulators', font=grotesk(32), fill=INK)
    dr.text((830, 432), 'PERTH, WA', font=inter(15, 'Bold'), fill=INK)
    return im


def og_product(p, total):
    im = Image.new('RGB', (1200, 630), BLUE)
    dr = ImageDraw.Draw(im)
    mono = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=MONOGRAM.encode(), output_width=48, output_height=48))).convert('RGBA')
    im.paste(mono, (48, 40), mono)
    dr.text((110, 64), 'Mal Gordon · Launch', font=grotesk(26), fill=WHITE, anchor='lm')
    from datetime import date
    dd = date.fromisoformat(p['date'])
    dr.text((1152, 64), f'{dd.day} {dd.strftime("%b %Y")}', font=inter(22), fill=WHITE, anchor='rm')
    card(dr, (48, 118, 1140, 570), 26, WHITE, shadow=12)
    ic = Image.open(os.path.join(ROOT, 'assets', 'icons', f'{p["slug"]}.png')).convert('RGBA').resize((300, 300), Image.LANCZOS)
    im.paste(ic, (84, 174), ic)
    x = 430
    dr.text((x, 160), f'#{p["number"]}', font=grotesk(64), fill=INK)
    size = 58
    f = grotesk(size)
    while dr.textlength(p['name'], font=f) > 670 and size > 36:
        size -= 2; f = grotesk(size)
    dr.text((x, 240), p['name'], font=f, fill=INK)
    fp = inter(23, 'Regular')
    lines = wrap(dr, p['pitch'], fp, 660)[:3]
    if len(wrap(dr, p['pitch'], fp, 660)) > 3:
        lines[-1] = lines[-1].rstrip('.,') + '…'
    y = 250 + size + 20
    for ln in lines:
        dr.text((x, y), ln, font=fp, fill='#3A3A3A'); y += 32
    tx, ty = x, max(y + 18, 440)
    ft = inter(18, 'SemiBold')
    for c in p['categories'][:4]:
        nx = pill(dr, (tx, ty), c, ft, TAG.get(c, WHITE), pad=(14, 7))
        tx = nx + 10
    return im


def main():
    products = json.load(open(os.path.join(ROOT, 'data', 'products.json'), encoding='utf-8'))
    products.sort(key=lambda p: p['number'])
    from datetime import date
    first_month = date.fromisoformat(products[0]['date']).strftime('%B %Y')
    brand = os.path.join(ROOT, 'assets', 'brand'); os.makedirs(brand, exist_ok=True)
    open(os.path.join(ROOT, 'favicon.svg'), 'w').write(MONOGRAM)
    fav = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=MONOGRAM.encode(), output_width=256, output_height=256))).convert('RGBA')
    fav.save(os.path.join(ROOT, 'favicon.ico'), sizes=[(16, 16), (32, 32), (48, 48)])
    for s in (16, 32):
        fav.resize((s, s), Image.LANCZOS).save(os.path.join(ROOT, f'favicon-{s}.png'))
    app_icon(180).save(os.path.join(ROOT, 'apple-touch-icon.png'))
    app_icon(192).save(os.path.join(brand, 'icon-192.png'))
    app_icon(512).save(os.path.join(brand, 'icon-512.png'))
    og = os.path.join(ROOT, 'assets', 'og'); os.makedirs(os.path.join(og, 'products'), exist_ok=True)
    og_home(len(products), first_month).save(os.path.join(og, 'home.png'), optimize=True)
    for p in products:
        og_product(p, len(products)).save(os.path.join(og, 'products', f'{p["slug"]}.png'), optimize=True)
    print('brand assets and', len(products) + 1, 'OG images written')


if __name__ == '__main__':
    main()
