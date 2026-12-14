"""Download each product's own og:image for its launch post.

Saves assets/og/launch/<slug>.webp (1200px wide). Skips products that already
have one unless --force is given. Products without an og:image fall back to the
generated card in assets/og/products/ at build time.

Usage: python3 scripts/fetch_launch_og.py [--force] [slug ...]
"""
import io, json, os, re, subprocess, sys
from urllib.parse import urljoin
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'assets', 'og', 'launch')
SKIP = {'malgordon'}  # this site; its og:image is the generated home card


def curl(url, binary=False):
    r = subprocess.run(['curl', '-sL', '-m', '20', '-A', 'Mozilla/5.0', url], capture_output=True)
    return r.stdout if binary else r.stdout.decode('utf-8', 'ignore')


def og_url(page_url):
    html = curl(page_url)
    for tag in re.findall(r'<meta[^>]+>', html, re.I):
        if re.search(r'(property|name)=["\']og:image["\']', tag, re.I):
            m = re.search(r'content=["\']([^"\']+)', tag, re.I)
            if m:
                return urljoin(page_url, m.group(1))
    return None


def main():
    args = sys.argv[1:]
    force = '--force' in args
    only = {a for a in args if not a.startswith('--')}
    os.makedirs(OUT, exist_ok=True)
    for p in json.load(open(os.path.join(ROOT, 'data', 'products.json'), encoding='utf-8')):
        slug = p['slug']
        dest = os.path.join(OUT, f'{slug}.webp')
        if slug in SKIP or (only and slug not in only) or (os.path.exists(dest) and not force):
            continue
        url = urljoin('https://malgordon.com/', p['url'])
        img = og_url(url)
        if not img:
            print(f'{slug}: no og:image, using generated card'); continue
        try:
            im = Image.open(io.BytesIO(curl(img, binary=True))).convert('RGB')
        except Exception as ex:
            print(f'{slug}: could not read {img} ({ex})'); continue
        if im.width > 1200:
            im = im.resize((1200, round(im.height * 1200 / im.width)), Image.LANCZOS)
        im.save(dest, 'WEBP', quality=85)
        print(f'{slug}: {img} -> {im.width}x{im.height}')


if __name__ == '__main__':
    main()
