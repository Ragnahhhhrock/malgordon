"""Build malgordon.com (Launch Pad) from data/products.json.

Usage: python3 scripts/build_site.py
Writes static pages into the repo root (GitHub Pages serves main as-is).
"""
import datetime as dt
import html
import json
import math
import os
import re
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://malgordon.com'
GA_ID = 'G-63TCCBKFQD'
PER_PAGE = 12  # home grid is 3 cards across, so keep this a multiple of 3
VERSION = dt.datetime.now().strftime('%Y%m%d%H%M')

products = json.load(open(os.path.join(ROOT, 'data', 'products.json'), encoding='utf-8'))
products.sort(key=lambda p: p['number'])
newest = list(reversed(products))
CLIPS = json.load(open(os.path.join(ROOT, 'data', 'launch-clips.json'), encoding='utf-8'))
posts = json.load(open(os.path.join(ROOT, 'data', 'posts.json'), encoding='utf-8'))  # standalone posts, not tied to one launch
ventures = json.load(open(os.path.join(ROOT, 'data', 'ventures.json'), encoding='utf-8'))
TOTAL = len(products)
# Everything on the blog, newest first; a standalone post leads the launches of its day
blog_items = sorted([dict(x, standalone=True) for x in posts] + newest,
                    key=lambda x: (x['date'], bool(x.get('standalone')), x.get('number', 0)), reverse=True)
TODAY = dt.date.today()

e = lambda s: html.escape(str(s), quote=True)


def d(iso):
    return dt.date.fromisoformat(iso)


def fmt_long(iso):
    x = d(iso)
    return f'{x.day} {x.strftime("%b %Y")}'


def fmt_day(iso):
    x = d(iso)
    return f'{x.strftime("%a").upper()} {x.day} {x.strftime("%b").upper()}'


def slugify_cat(c):
    return re.sub(r'[^a-z0-9]+', '-', c.lower()).strip('-')


def post_slug(p):
    return f'launching-{p["slug"]}'


def tags_html(cats):
    return '<div class="tags">' + ''.join(f'<span class="tag tag--{slugify_cat(c)}">{e(c)}</span>' for c in cats) + '</div>'


# ---------- minimal markdown ----------

def inline_md(s):
    s = e(s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+|/[^)\s]*)\)', lambda m: f'<a href="{m.group(2)}"' + ('' if m.group(2).startswith('/') else ' rel="noopener"') + f'>{m.group(1)}</a>', s)
    s = re.sub(r'(?<!["=>])(https?://[^\s<)]+[^\s<).,])', lambda m: f'<a href="{m.group(1)}" rel="noopener">{m.group(1).split("://", 1)[1].rstrip("/")}</a>', s)
    return s


def md(text):
    out, para, lst = [], [], []

    def flush():
        if para:
            out.append('<p>' + inline_md(' '.join(para)) + '</p>')
            para.clear()
        if lst:
            out.append('<ul>' + ''.join(f'<li>{inline_md(x)}</li>' for x in lst) + '</ul>')
            lst.clear()

    for line in text.split('\n'):
        t = line.strip()
        if not t:
            flush()
        elif t.startswith('## '):
            flush(); out.append(f'<h2>{inline_md(t[3:])}</h2>')
        elif t.startswith('- '):
            if para:
                out.append('<p>' + inline_md(' '.join(para)) + '</p>'); para.clear()
            lst.append(t[2:])
        else:
            if lst:
                flush()
            para.append(t)
    flush()
    return '\n'.join(out)


# ---------- layout ----------

NAV = [('/', 'Home'), ('/products/', 'Products'), ('/games/', 'Games'), ('/christmas/', 'Christmas'), ('/blog/', 'Blog'), ('/about/', 'About'), ('/work-with-me/', 'Work with me'), ('/contact/', 'Contact')]
SOCIALS = [('https://x.com/malgordon/', 'X'), ('https://www.linkedin.com/in/malcolmgordon/', 'LinkedIn'), ('https://www.facebook.com/malcolm.gordon', 'Facebook'),
           ('https://www.instagram.com/malgordon/', 'Instagram'), ('https://www.tiktok.com/@mal_gordon', 'TikTok'), ('https://www.youtube.com/@MalcolmGordonliveshere', 'YouTube')]


def head(title, desc, path, og='/assets/og/home.png', jsonld=None, extra='', noindex=False):
    url = SITE + path
    ld = ''
    for block in (jsonld or []):
        ld += f'<script type="application/ld+json">{json.dumps(block, ensure_ascii=False)}</script>\n'
    return f'''<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
{'<meta name="robots" content="noindex">' if noindex else ''}
<meta name="theme-color" content="#FF5B2E">
<meta name="author" content="Malcolm Gordon">
<meta property="og:type" content="{'article' if path.startswith('/blog/') and path != '/blog/' else 'website'}">
<meta property="og:site_name" content="Mal Gordon">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@malgordon">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{SITE}{og}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="alternate" type="application/rss+xml" title="Mal Gordon — launches and posts" href="/feed.xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;family=Space+Grotesk:wght@500;700&amp;display=swap">
<link rel="stylesheet" href="/assets/css/site.css?v={VERSION}">
<script>document.documentElement.classList.add('js')</script>
<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{GA_ID}');</script>
{ld}{extra}<script defer src="https://sea.marcusholmes.me/s.js" data-t="3x9ug3q5"></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''


# Christmas season (visitor's local date, both ends inclusive, YYYYMMDD).
# Preview outside these dates by adding ?xmas=preview to any URL.
XMAS_SNOW = (20261223, 20261231)
XMAS_BANNER = (20261225, 20261231)


def xmas_block():
    n = sum('Christmas' in p['categories'] for p in newest)
    return f'''<script>(function(){{var d=new Date(),n=d.getFullYear()*10000+(d.getMonth()+1)*100+d.getDate(),p=/[?&]xmas=preview\\b/.test(location.search);
if(p||(n>={XMAS_BANNER[0]}&&n<={XMAS_BANNER[1]}))document.documentElement.classList.add('xmas-banner-on');
if(p||(n>={XMAS_SNOW[0]}&&n<={XMAS_SNOW[1]})){{var s=document.createElement('script');s.src='/assets/js/snow.js?v={VERSION}';document.head.appendChild(s);}}}})();</script>
<a class="xmas-banner" href="/christmas/"><span class="wrap xmas-banner__in"><b>Merry Christmas from Mal Gordon</b><span>{n} festive products to unwrap</span><span class="xmas-banner__cta">Open the Christmas page →</span></span></a>
'''


def header(active):
    links = ''.join(
        f'<a class="pill" href="{href}"{" aria-current=\"page\"" if href == active else ""}>{label}</a>' for href, label in NAV)
    return xmas_block() + f'''<header class="site-head">
  <div class="wrap">
    <a class="brand" href="/"><img src="/assets/malcolm-gordon-160.jpg" alt="" width="38" height="38">Mal Gordon</a>
    <nav class="site-nav" aria-label="Main">
      {links}
      <a class="pill pill--malspace" href="/malspace/" title="MalSpace"{' aria-current="page"' if active == '/malspace/' else ''}>MalSpace</a>
    </nav>
  </div>
</header>
'''


def footer(scripts=''):
    socials = ''.join(f'<a href="{u}" rel="noopener">{n}</a>' for u, n in SOCIALS)
    return f'''<footer class="site-foot">
  <div class="wrap">
    <div>
      <div>© {TODAY.year} Malcolm Gordon · Perth, Western Australia</div>
      <nav class="foot-links" aria-label="Footer">
        <a href="/products/">Products</a><a href="/games/">Games</a><a href="/christmas/">Christmas</a><a href="/blog/">Blog</a><a href="/feed.xml">RSS</a><a href="/privacy/">Privacy</a><a href="/malspace/">MalSpace</a>
      </nav>
    </div>
    <a class="p30-badge" href="https://30products30days.com/?ref=badge" rel="noopener"><img src="/assets/logos/30p30d-launch-badge.svg" alt="" width="30" height="30">Part of 30 Products 30 Days</a>
    <nav class="social-row" aria-label="Social">{socials}</nav>
  </div>
</footer>
<script src="/assets/js/site.js?v={VERSION}" defer></script>
{scripts}</body>
</html>
'''


def page(path, title, desc, body, active=None, og='/assets/og/home.png', jsonld=None, scripts='', extra_head='', noindex=False):
    doc = head(title, desc, path, og, jsonld, extra_head, noindex) + header(active) + f'<main id="main">\n<div class="wrap">\n{body}\n</div>\n</main>\n' + footer(scripts)
    out = os.path.join(ROOT, path.lstrip('/'))
    if path.endswith('/'):
        out = os.path.join(out, 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w', encoding='utf-8') as f:
        f.write(re.sub(r'\n{3,}', '\n\n', doc))
    SITEMAP.append(path)


SITEMAP = []


def icon(p, size=96, cls='launch__icon'):
    return f'<img class="{cls}" src="/assets/icons/{p["slug"]}.png" alt="" width="{size}" height="{size}" loading="lazy">'


def launch_row(p):
    cats = ' '.join(slugify_cat(c) for c in p['categories'])
    return f'''<a class="launch" href="/products/{p["slug"]}/" data-cats="{cats}">
  {icon(p)}
  <div class="launch__body">
    <div class="launch__title">{e(p["name"])}</div>
    <div class="launch__pitch">{e(p["pitch"])}</div>
    {tags_html(p["categories"])}
  </div>
  <div class="launch__no"><b>#{p["number"]}</b><span>PRODUCT</span></div>
</a>'''


def launch_card(p, i=0, hidden=False):
    """Home page card (30 Products 30 Days layout): autoplaying launch clip (or screenshot) on top,
    icon badge + title, pitch, category tags and launch date underneath."""
    href = f'/blog/{post_slug(p)}/'
    c = CLIPS.get(p['slug'])
    if c:
        media = (f'<video class="lcard__video" muted loop playsinline preload="none" width="960" height="540" '
                 f'poster="{c["wide_poster"]}" data-wide="{c["wide"]}" data-wide-poster="{c["wide_poster"]}" '
                 f'data-tall="{c["tall"]}" data-tall-poster="{c["tall_poster"]}" aria-label="{e(c["alt"])}"></video>')
        cls = ' lcard__media--clip'
    else:
        media = f'<img class="lcard__shot" src="/{p["screenshot"]}" alt="" width="1200" height="630" loading="lazy">'
        cls = ''
    cats = ' '.join(slugify_cat(c) for c in p['categories'])
    hid = ' hidden' if hidden else ''
    return f'''<li data-cats="{cats}"{hid}><article class="lcard" style="--n:{i % 3}">
  <div class="lcard__mediawrap">
    <a class="lcard__media{cls}" href="{e(p["url"])}" data-outbound="{e(p["name"])}" rel="noopener" tabindex="-1" aria-hidden="true">{media}</a>
  </div>
  <div class="lcard__body">
    <div class="lcard__head">
      <a class="lcard__badge-link" href="{href}" tabindex="-1" aria-hidden="true">{icon(p, 52, "lcard__badge")}</a>
      <h3 class="lcard__title"><a href="{href}">{e(p["name"])}</a></h3>
    </div>
    <p class="lcard__pitch">{e(p["pitch"])}</p>
    <div class="lcard__foot">{tags_html(p["categories"])}<time class="lcard__date" datetime="{p["date"]}">Launched {fmt_long(p["date"])}</time></div>
  </div>
</article></li>'''


def card_grid(items):
    return '<ul class="lgrid">' + '\n'.join(launch_card(p, i) for i, p in enumerate(items)) + '</ul>'


def feed(items):
    out, last = [], None
    for p in items:
        if p['date'] != last:
            if last is not None:
                out.append('</div>')
            out.append(f'<div class="eyebrow">{fmt_day(p["date"])}</div>\n<div class="feed">')
            last = p['date']
        out.append(launch_row(p))
    out.append('</div>')
    return '\n'.join(out)


def pager(n, pages):
    def href(i):
        return '/' if i == 1 else f'/page/{i}/'
    first = (n - 1) * PER_PAGE
    hi = newest[first]['number']
    lo = newest[min(first + PER_PAGE, TOTAL) - 1]['number']
    links = []
    if n > 1:
        links.append(f'<a href="{href(n - 1)}" rel="prev">← Newer</a>')
    for i in range(1, pages + 1):
        links.append(f'<a href="{href(i)}"{" aria-current=\"page\"" if i == n else ""}>{i}</a>')
    if n < pages:
        links.append(f'<a class="pager__next" href="{href(n + 1)}" rel="next">Older →</a>')
    return f'''<nav class="pager" aria-label="Product pages">
  <span class="pager__info">Showing #{hi}–#{lo} of {TOTAL} products</span>
  <div class="pager__links">{''.join(links)}</div>
</nav>'''


def post_card(p):
    if p.get('standalone'):
        return f'''<a class="card post-card" href="/blog/{p["slug"]}/">
  <div class="post-card__meta"><span class="kicker">{e(p["kicker"])}</span><span>{fmt_long(p["date"])}</span></div>
  <h3>{e(p["title"])}</h3>
  <p>{e(p["summary"])}</p>
</a>'''
    return f'''<a class="card post-card" href="/blog/{post_slug(p)}/">
  <div class="post-card__meta"><span class="kicker">LAUNCH</span><span>{fmt_long(p["date"])}</span></div>
  <h3>Launching {e(p["name"])}</h3>
  <p>{e(p["pitch"])}</p>
</a>'''


# ---------- home + pagination ----------

ICONS = {
    'spend': '<path d="M12 3v18M16.5 7.5c0-1.7-2-3-4.5-3s-4.5 1.3-4.5 3 1.6 2.6 4.5 3.2 4.5 1.6 4.5 3.3-2 3-4.5 3-4.5-1.3-4.5-3"/>',
    'revenue': '<path d="M3 17l6-6 4 4 8-9"/><path d="M15 6h6v6"/>',
    'leads': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5" fill="currentColor"/>',
    'countries': '<circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18"/>',
    'campaigns': '<path d="M3 10v4h4l7 5V5L7 10H3z"/><path d="M18 8.5a5 5 0 0 1 0 7"/>',
    'founders': '<circle cx="9" cy="8" r="3.2"/><path d="M3.5 20c0-3.6 2.5-6 5.5-6s5.5 2.4 5.5 6"/><circle cx="17" cy="8.5" r="2.4"/><path d="M15.5 14.2c2.4.3 4.5 2.4 4.5 5.8"/>',
    'meetups': '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/><path d="M8 15h2M14 15h2"/>',
}
STATS = [('100,000+', 'Leads generated', 'leads', 'sky'), ('150', 'Countries with sales generated', 'countries', 'mint'),
         ('1,000+', 'Campaigns launched', 'campaigns', 'yellow'), ('1,000+', 'Founders mentored', 'founders', 'lilac'),
         ('1,000+', 'Meetup attendees', 'meetups', 'pink')]
STATS_MONEY = [('$10M+', 'Media spend managed', 'spend', 'peach'), ('$100M+', 'Revenue generated', 'revenue', 'green')]


def counter(v):
    m = re.match(r'^(\D*)([\d,]+)(.*)$', v)
    pre, num, suf = m.groups()
    return f'<span data-count="{num.replace(",", "")}" data-prefix="{e(pre)}" data-suffix="{e(suf)}">{e(v)}</span>'


def stat_html(v, l, ic, col, i=0):
    svg = f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[ic]}</svg>'
    return f'<div class="stat stat--{col}" style="--t:{i}"><span class="stat__icon">{svg}</span><b>{counter(v)}</b><span class="stat__label">{l}</span></div>'


# Words cycled in the tagline after "I build, launch and sell ..." (first word is the static one)
ROTATING_WORDS = ['products', 'games', 'puzzles', 'productivity apps', 'creative tools', 'health apps',
                  'finance apps', 'music apps', 'social apps', 'simulators', 'AI tools', 'browser toys']


def video_html(v):
    return (f'<div class="yir-player"><video class="yir-video" src="{v["src"]}" poster="{v["poster"]}" width="{v["width"]}" height="{v["height"]}" '
            f'controls playsinline preload="none" aria-label="{e(v["label"])}"></video>'
            f'<button class="yir-play" type="button" hidden aria-label="Play the video"><svg viewBox="0 0 24 24" width="34" height="34" fill="currentColor" aria-hidden="true"><path d="M7 4.5v15l12.5-7.5z"/></svg></button></div>')


def feature_block():
    """Home page block for the newest standalone post that has a "home" entry."""
    p = next((x for x in blog_items if x.get('standalone') and x.get('home')), None)
    if not p:
        return ''
    h = p['home']
    stats = ''.join(f'<li><b>{e(n)}</b> {e(l)}</li>' for n, l in h['stats'])
    return f'''<section class="feature" aria-labelledby="feature-title">
  <div class="feature__media">{video_html(p["video"])}</div>
  <div class="feature__copy">
    <span class="feature__label">{e(h["label"])}</span>
    <h2 id="feature-title">{e(h["title"])}</h2>
    <p>{e(h["text"])}</p>
    <ul class="feature__stats">{stats}</ul>
    <a class="btn btn--orange" href="/blog/{p["slug"]}/">Read the year in review →</a>
    <p class="feature__note">{e(p["video"]["note"])}</p>
  </div>
</section>
'''


def build_home():
    pages = math.ceil(TOTAL / PER_PAGE)
    first_month = d(products[0]['date']).strftime('%B %Y')
    # Tagline: the three verbs get animated highlight chips, "products." gets a drawn underline
    hl = [('I', ''), ('build', 'lime,0'), ('launch', 'blue,1'), ('and', ''), ('sell', 'pink,2'), ('products', 'end')]
    parts = []
    for i, (w, kind) in enumerate(hl):
        if kind == 'end':
            words = '|'.join(ROTATING_WORDS)
            inner = f'<span class="hu"><span class="hrot" data-words="{e(words)}"><span class="hrot__w">{e(w)}</span></span></span>.'
        elif kind:
            col, v = kind.split(',')
            inner = f'<span class="hv hv--{col}" style="--v:{v}">{e(w)}</span>' + (',' if w == 'build' else '')
        else:
            inner = e(w)
        parts.append(f'<span class="hw" style="--i:{i}">{inner}</span>')
    headline = parts[0] + ' ' + parts[1] + ' ' + parts[2] + '<br>' + ' '.join(parts[3:])
    for n in range(1, pages + 1):
        items = newest[(n - 1) * PER_PAGE: n * PER_PAGE]
        if n == 1:
            top = f'''<section class="hero">
  <div class="hero__copy">
    <img class="hero__photo" src="/assets/malcolm-gordon-320.jpg" alt="Mal Gordon" width="112" height="112">
    <h1 class="tagline">{headline}</h1>
    <p class="hero__lead fade-in">Every product I've launched, newest first, each with a launch post. Games, tools and simulators from Perth, Western Australia.</p>
    <button class="hero__toggle fade-in" type="button" aria-expanded="false" aria-controls="hero-tiles">Show the numbers</button>
  </div>
  <div class="hero__tiles" id="hero-tiles" hidden>
    <div class="tile tile--lime" style="--t:0"><span class="tile__num" data-count="{TOTAL}">{TOTAL}</span><span class="tile__label">Products launched<br>since {first_month}</span></div>
    <div class="tile" style="--t:1"><span class="tile__num">{counter('$10M+')}</span><span class="tile__label">Media spend managed</span></div>
    <div class="tile" style="--t:2"><span class="tile__num">{counter('$100M+')}</span><span class="tile__label">Revenue generated</span></div>
  </div>
  <figure class="reel">
    <video class="reel__video" src="/assets/showreel.mp4" poster="/assets/showreel-poster.jpg" width="1280" height="720" muted loop playsinline preload="metadata" aria-label="Promo: Mal Gordon, growth marketer and product builder, with the numbers and footage of his launches"></video>
    <button class="reel__sound" type="button" aria-pressed="false">Sound on</button>
  </figure>
</section>
{feature_block()}<section class="banner" aria-label="Announcement">
  <div style="display:flex;flex-wrap:wrap;gap:14px;align-items:center">
    <span class="banner__label">THAT'S A WRAP</span>
    <span class="banner__title">30 Products 30 Days</span>
    <span class="banner__text">The stats, the highs and lows, and every product.</span>
  </div>
  <a href="https://30products30days.com/wrap-up/" data-outbound="30 Products 30 Days wrap-up" rel="noopener">Read the wrap-up →</a>
</section>
<h2 class="sr-only">Latest launches</h2>'''
            tail = f'''
<section class="section">
  <div class="section-head"><h2>Latest on the blog</h2><a class="pill" href="/blog/">All posts →</a></div>
  <div class="grid">{''.join(post_card(p) for p in blog_items[:3])}</div>
</section>
<section class="cta">
  <div class="cta__copy"><h2>Want one of these for your business?</h2><p>Tools, dashboards and microsites, built fast.</p></div>
  <a class="btn btn--white" href="/work-with-me/">Brief me →</a>
</section>'''
            path, title = '/', 'Mal Gordon — every product I\'ve launched'
            desc = f'Mal Gordon is a Perth growth marketer and builder. {TOTAL} products launched since {first_month}, newest first, each with a launch post.'
            ld = [{'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'Mal Gordon', 'url': SITE + '/'},
                  {'@context': 'https://schema.org', '@type': 'Person', 'name': 'Malcolm Gordon', 'alternateName': 'Mal Gordon', 'url': SITE + '/',
                   'image': SITE + '/assets/malcolm-gordon-320.jpg', 'jobTitle': 'Growth marketer and product builder', 'address': {'@type': 'PostalAddress', 'addressLocality': 'Perth', 'addressRegion': 'WA', 'addressCountry': 'AU'},
                   'sameAs': [u for u, _ in SOCIALS]}]
        else:
            top = f'''<section class="page-hero page-hero--orange">
  <h1>Launches, page {n}</h1>
  <p>Products #{items[0]["number"]} to #{items[-1]["number"]}, newest first.</p>
</section>'''
            tail = ''
            path, title = f'/page/{n}/', f'Launches, page {n} — Mal Gordon'
            desc = f'Products #{items[0]["number"]} to #{items[-1]["number"]} by Mal Gordon, newest first.'
            ld = None
        body = top + '\n' + card_grid(items) + '\n' + pager(n, pages) + tail
        page(path, title, desc, body, active='/' if n == 1 else None, jsonld=ld)


# ---------- products ----------

ALL_CATS = ['Games', 'Puzzles', 'Christmas', 'Video', 'Photos', 'Creative tools', 'Productivity', 'Education', 'Health', 'Finance',
            'Writing', 'Music', 'Social', 'Community', 'AI', 'Web', 'Physical', 'Service', 'Mobile first']


def build_products_index():
    used = [c for c in ALL_CATS if any(c in p['categories'] for p in products)]
    views = [(None, None)] + [(c, slugify_cat(c)) for c in used]
    for cat, slug in views:
        def pill(label, s, href, n):
            cur = ' aria-current="page"' if s == (slug or 'all') else ''
            return f'<a class="pill" href="{href}" data-filter="{s}" data-label="{e(label)}"{cur}>{e(label)} <span class="pill__count">{n}</span></a>'
        btns = pill('All', 'all', '/products/', TOTAL) + ''.join(pill(c, slugify_cat(c), f'/products/{slugify_cat(c)}/',
                                                                              sum(c in p['categories'] for p in products)) for c in used)
        cards = []
        shown = 0
        for p in newest:
            hide = bool(cat and cat not in p['categories'])
            if not hide:
                shown += 1
            cards.append(launch_card(p, shown - 1 if not hide else 0, hidden=hide))
        grid = '<ul class="lgrid lgrid--products">' + '\n'.join(cards) + '</ul>'
        if cat:
            path, title = f'/products/{slug}/', f'{cat} products — Mal Gordon'
            h1 = f'{e(cat)} products'
            desc = f'{shown} {cat.lower()} products launched by Mal Gordon, newest first.'
        else:
            path, title = '/products/', 'Products — Mal Gordon'
            h1 = 'Products'
            desc = f'All {TOTAL} products launched by Mal Gordon, newest first, filterable by category.'
        body = f'''<section class="page-hero page-hero--lime">
  <h1 data-filter-title>{h1}</h1>
  <p><span data-filter-count>{shown}</span> products, newest first. Filter by category using the same categories as 30 Products 30 Days.</p>
</section>
<div class="section">
  <nav class="filters" data-filters aria-label="Filter by category">{btns}</nav>
  {grid}
</div>'''
        page(path, title, desc, body, active='/products/')


GAME_CATS = ('Games', 'Puzzles')


def build_games():
    items = [p for p in newest if any(c in p['categories'] for c in GAME_CATS)]
    desc = f'{len(items)} browser games and puzzles launched by Mal Gordon, newest first.'
    body = f'''<section class="page-hero page-hero--orange">
  <h1>Games and puzzles</h1>
  <p>{len(items)} browser games and puzzles, newest first. Most run on a phone with no install.</p>
</section>
<section class="banner" aria-label="Announcement">
  <span class="banner__title">Play these in an arcade</span>
  <a href="https://malcade.malgordon.com/" data-outbound="Malcade" rel="noopener">Enter Malcade →</a>
</section>
<div class="section">
  {card_grid(items)}
</div>'''
    jsonld = [{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Games and puzzles — Mal Gordon', 'url': SITE + '/games/',
               'description': desc, 'mainEntity': {'@type': 'ItemList', 'numberOfItems': len(items), 'itemListElement': [
                   {'@type': 'ListItem', 'position': i + 1, 'url': f'{SITE}/products/{p["slug"]}/', 'name': p['name']} for i, p in enumerate(items)]}}]
    page('/games/', 'Games and puzzles — Mal Gordon', desc, body, active='/games/', jsonld=jsonld)


def build_christmas():
    items = [p for p in newest if 'Christmas' in p['categories']]
    desc = f'{len(items)} Christmas products launched by Mal Gordon, newest first: festive browser games and an advent calendar maker.'
    body = f'''<section class="page-hero page-hero--orange">
  <h1>Christmas</h1>
  <p>{len(items)} Christmas products, newest first. Festive browser games and an advent calendar maker.</p>
</section>
<div class="section">
  {card_grid(items)}
</div>'''
    jsonld = [{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Christmas products — Mal Gordon', 'url': SITE + '/christmas/',
               'description': desc, 'mainEntity': {'@type': 'ItemList', 'numberOfItems': len(items), 'itemListElement': [
                   {'@type': 'ListItem', 'position': i + 1, 'url': f'{SITE}/products/{p["slug"]}/', 'name': p['name']} for i, p in enumerate(items)]}}]
    page('/christmas/', 'Christmas — Mal Gordon', desc, body, active='/christmas/', jsonld=jsonld)


def app_category(p):
    if 'Games' in p['categories']:
        return 'GameApplication'
    if 'Education' in p['categories']:
        return 'EducationalApplication'
    if 'Finance' in p['categories']:
        return 'FinanceApplication'
    return 'WebApplication'


def build_product_pages():
    for i, p in enumerate(products):
        prev_p = products[i - 1] if i > 0 else None
        next_p = products[i + 1] if i + 1 < len(products) else None
        url = p['url']
        visit_label = url.replace('https://', '').replace('http://', '').rstrip('/') if url.startswith('http') else 'malgordon.com' + url
        p30 = ''
        if p.get('p30_day'):
            p30 = f'<dt>Challenge</dt><dd><a href="https://30products30days.com/u/malgordon/day-{p["p30_day"]:02d}/" rel="noopener">30P30D day {p["p30_day"]}</a></dd>'
        skills = ''
        if p['skills']:
            skills = f'<dt>Built with</dt><dd>{e(", ".join(p["skills"]))}</dd>'
        what = ''
        if p['outcomes']:
            what = '<h2>What it does</h2><ul class="ticks">' + ''.join(f'<li>{e(o)}</li>' for o in p['outcomes']) + '</ul>'
        desc_html = f'<p>{e(p["description"])}</p>' if p['description'] != p['pitch'] else ''
        if not p['outcomes'] and p.get('post'):
            desc_html = md(p['post'])
        pn = ''
        if prev_p or next_p:
            pn = '<nav class="prevnext" aria-label="More products">'
            if prev_p:
                pn += f'<a class="card" href="/products/{prev_p["slug"]}/">{icon(prev_p, 56, "")}<span><small>← #{prev_p["number"]}</small><strong>{e(prev_p["name"])}</strong></span></a>'
            if next_p:
                pn += f'<a class="card prevnext__next" href="/products/{next_p["slug"]}/"><span><small>#{next_p["number"]} →</small><strong>{e(next_p["name"])}</strong></span>{icon(next_p, 56, "")}</a>'
            pn += '</nav>'
        body = f'''<section class="page-hero">
  <div class="product-hero">
    {icon(p, 140, "product-hero__icon")}
    <div class="product-hero__copy">
      <div class="product-hero__meta"><span>#{p["number"]}</span><span>Launched {fmt_long(p["date"])}</span>{f'<span>30P30D day {p["p30_day"]}</span>' if p.get('p30_day') else ''}</div>
      <h1>{e(p["name"])}</h1>
      <p>{e(p["pitch"])}</p>
      <div style="margin-top:14px">{tags_html(p["categories"])}</div>
      <div class="product-hero__actions">
        <a class="btn btn--orange" href="{e(url)}" data-outbound="{e(p["name"])}" rel="noopener">Visit {e(visit_label)} →</a>
        <a class="btn btn--white" href="/blog/{post_slug(p)}/">Read the launch post</a>
      </div>
    </div>
  </div>
</section>
<figure class="card shot"><img src="/{p["screenshot"]}" alt="{e(p["name"])} screenshot" width="1200" height="630"></figure>
<div class="two-col">
  <div class="card panel prose">
    <h2>About {e(p["name"])}</h2>
    {desc_html}
    {what}
  </div>
  <aside class="card panel">
    <h2>Details</h2>
    <dl>
      <dt>Product</dt><dd>#{p["number"]} of {TOTAL}</dd>
      <dt>Launched</dt><dd>{fmt_long(p["date"])}</dd>
      <dt>Link</dt><dd><a href="{e(url)}" data-outbound="{e(p["name"])}" rel="noopener">{e(visit_label)}</a></dd>
      {p30}
      {skills}
    </dl>
  </aside>
</div>
{pn}'''
        abs_url = url if url.startswith('http') else SITE + url
        ld = [{'@context': 'https://schema.org', '@type': 'SoftwareApplication', 'name': p['name'], 'url': abs_url,
               'applicationCategory': app_category(p), 'operatingSystem': 'Web browser', 'description': p['pitch'],
               'datePublished': p['date'], 'image': f'{SITE}/assets/og/products/{p["slug"]}.png',
               'author': {'@type': 'Person', 'name': 'Malcolm Gordon', 'url': SITE + '/'}}]
        page(f'/products/{p["slug"]}/', f'{p["name"]} — #{p["number"]} by Mal Gordon', p['pitch'], body, active='/products/',
             og=f'/assets/og/products/{p["slug"]}.png', jsonld=ld)


# ---------- blog ----------

def post_body(p):
    if p.get('post'):
        return md(p['post'])
    parts = [f'<p>{e(p["description"])}</p>']
    if p['outcomes']:
        parts.append('<h2>What it does</h2><ul>' + ''.join(f'<li>{e(o)}</li>' for o in p['outcomes']) + '</ul>')
    if p['skills']:
        parts.append(f'<h2>Built with</h2><p>{e(", ".join(p["skills"]))}.</p>')
    url = p['url'] if p['url'].startswith('http') else SITE + p['url']
    parts.append(f'<p>Try it at <a href="{e(url)}" rel="noopener">{e(url.split("://", 1)[1].rstrip("/"))}</a>.</p>')
    return '\n'.join(parts)


def typed(text, start=150, step=33):
    out, k = [], 0
    for w_i, word in enumerate(text.split(' ')):
        chars = ''
        for ch in word:
            chars += f'<span class="ch" style="transition-delay:{start + k * step}ms">{e(ch)}</span>'
            k += 1
        k += 1
        out.append(f'<span class="w">{chars}</span>')
    return f'<span class="sr-only">{e(text)}</span><span aria-hidden="true">' + ' '.join(out) + '</span>'


def excerpt(p):
    src = p.get('post') or p['description']
    first = next((ln.strip() for ln in src.split('\n') if ln.strip() and not ln.strip().startswith(('#', '-'))), p['pitch'])
    first = re.sub(r'\*\*(.+?)\*\*', r'\1', first)
    first = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', first)
    return first if len(first) <= 260 else first[:257].rsplit(' ', 1)[0] + '…'


def launch_img(p):
    """The product's own og:image if fetched (scripts/fetch_launch_og.py), else the generated card."""
    if os.path.exists(os.path.join(ROOT, 'assets', 'og', 'launch', f'{p["slug"]}.webp')):
        return f'/assets/og/launch/{p["slug"]}.webp'
    return f'/assets/og/products/{p["slug"]}.png'


def standalone_entry(p):
    url = f'/blog/{p["slug"]}/'
    return f'''<article class="card entry reveal typed">
  <div class="entry__head">
    <div class="entry__meta">
      <div class="tags"><span class="tag tag--plain">{e(p["kicker"].capitalize())}</span></div>
      <time class="entry__date" datetime="{p["date"]}">{fmt_long(p["date"]).upper()}</time>
      <h2 class="entry__title"><a href="{url}">{typed(p["title"])}</a></h2>
    </div>
  </div>
  <a class="shot" href="{url}" tabindex="-1" aria-hidden="true"><span class="og-frame"><img class="og-img" src="{p["image"]}" alt="" width="1200" height="630" loading="lazy" decoding="async"></span></a>
  <p class="entry__text">{e(p["summary"])}</p>
  <a class="btn btn--orange" href="{url}">Read the post →</a>
</article>'''


def products_by_month(year):
    out = []
    for m in sorted({p['date'][:7] for p in products if p['date'].startswith(str(year))}):
        ps = sorted((p for p in products if p['date'].startswith(m)), key=lambda p: (p['date'], p['number']))
        out.append(f'<h3>{d(m + "-01").strftime("%B")} <span class="month-count">{len(ps)}</span></h3><ul class="month-list">'
                   + ''.join(f'<li><a href="/products/{p["slug"]}/"><img src="/assets/icons/{p["slug"]}.png" alt="" width="32" height="32" loading="lazy">{e(p["name"])}</a></li>' for p in ps) + '</ul>')
    return ''.join(out)


def build_standalone_post(p):
    path = f'/blog/{p["slug"]}/'
    text = md(p['body'])
    if p.get('photos'):
        text = text.replace('<p>{{photos}}</p>', '<div class="post-photos">' + ''.join(
            f'<figure><img src="{src}" alt="{e(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async"><figcaption>{e(cap)}</figcaption></figure>'
            for src, w, h, alt, cap in p['photos']) + '</div>')
    if p.get('products_year'):
        text = text.replace('<p>{{products}}</p>', products_by_month(p['products_year']))
    v = p.get('video')
    vid = f'<figure class="yir-figure">{video_html(v)}<figcaption>{e(v["note"])}</figcaption></figure>' if v else ''
    body = f'''<article class="card article">
  <div class="article__meta"><span class="kicker">{e(p["kicker"])}</span><time datetime="{p["date"]}">{fmt_long(p["date"])}</time></div>
  <h1 style="font-size:clamp(32px,5vw,46px);margin-bottom:10px">{e(p["title"])}</h1>
  <p style="font-size:18px;margin:0 0 24px">{e(p["summary"])}</p>
  {vid}
  <div class="prose post">{text}</div>
  <div class="product-hero__actions">
    <a class="btn btn--orange" href="/products/">See every product →</a>
    <a class="btn btn--white" href="/blog/">More posts</a>
  </div>
  <div class="byline"><img src="/assets/malcolm-gordon-160.jpg" alt="" width="52" height="52"><div><strong>Mal Gordon</strong><br><span style="font-size:14px">Growth marketer and builder, Perth WA</span></div></div>
</article>'''
    ld = [{'@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': p['title'], 'datePublished': p['date'], 'description': p['summary'],
           'image': SITE + p['image'], 'url': SITE + path, 'author': {'@type': 'Person', 'name': 'Malcolm Gordon', 'url': SITE + '/'}}]
    if v:
        ld.append({'@context': 'https://schema.org', '@type': 'VideoObject', 'name': p['title'], 'description': p['summary'], 'thumbnailUrl': SITE + v['poster'],
                   'uploadDate': p['date'] + 'T12:00:00+08:00', 'duration': v['duration'], 'contentUrl': SITE + v['src']})
    page(path, f'{p["title"]} — Mal Gordon', p['summary'], body, active='/blog/', og=p['image'], jsonld=ld)


def blog_entry(p):
    if p.get('standalone'):
        return standalone_entry(p)
    url = f'/blog/{post_slug(p)}/'
    meta = ''.join(f'<span class="tag tag--{slugify_cat(c)}">{e(c)}</span>' for c in p['categories'])
    return f'''<article class="card entry reveal typed">
  <div class="entry__head">
    <a class="entry__badge-link" href="{url}" tabindex="-1" aria-hidden="true"><img class="entry__badge" src="/assets/icons/{p["slug"]}.png" alt="" width="64" height="64" loading="lazy"></a>
    <div class="entry__meta">
      <div class="tags"><span class="tag tag--plain">Launch</span><span class="tag tag--plain">Product #{p["number"]}</span>{meta}</div>
      <time class="entry__date" datetime="{p["date"]}">{fmt_long(p["date"]).upper()}</time>
      <h2 class="entry__title"><a href="{url}">{typed("Launching " + p["name"])}</a></h2>
    </div>
  </div>
  <a class="shot" href="{e(p["url"])}" data-outbound="{e(p["name"])}" rel="noopener" tabindex="-1" aria-hidden="true"><span class="og-frame"><img class="og-img" src="{launch_img(p)}" alt="" width="1200" height="630" loading="lazy" decoding="async"></span></a>
  <p class="entry__text">{e(excerpt(p))}</p>
  <a class="btn btn--orange" href="{url}">Read the launch post →</a>
</article>'''


def build_blog():
    pages = math.ceil(len(blog_items) / PER_PAGE)

    def href(i):
        return '/blog/' if i == 1 else f'/blog/page/{i}/'
    for n in range(1, pages + 1):
        items = blog_items[(n - 1) * PER_PAGE: n * PER_PAGE]
        links = []
        if n > 1:
            links.append(f'<a href="{href(n - 1)}" rel="prev">← Newer</a>')
        for k in range(1, pages + 1):
            links.append(f'<a href="{href(k)}"{" aria-current=\"page\"" if k == n else ""}>{k}</a>')
        if n < pages:
            links.append(f'<a class="pager__next" href="{href(n + 1)}" rel="next">Older →</a>')
        pg = f'<nav class="pager" aria-label="Blog pages"><span class="pager__info">Page {n} of {pages}</span><div class="pager__links">{"".join(links)}</div></nav>'
        hero = f'''<section class="page-hero page-hero--orange">
  <h1>{"Blog" if n == 1 else f"Blog, page {n}"}</h1>
  <p>A launch post for every product, plus notes on building and marketing. Subscribe with <a href="/feed.xml">RSS</a>.</p>
</section>'''
        body = f'''{hero}
<p class="list-info">Showing {len(items)} of {len(blog_items)} posts, newest first. Page {n} of {pages}.</p>
<div class="entries">{"".join(blog_entry(p) for p in items)}</div>
{pg}'''
        page(href(n), 'Blog — Mal Gordon' if n == 1 else f'Blog, page {n} — Mal Gordon',
             'Launch posts for every product Mal Gordon has shipped, plus notes on building and marketing.' if n == 1 else f'Blog posts by Mal Gordon, page {n} of {pages}.',
             body, active='/blog/')
    for p in blog_items:
        if p.get('standalone'):
            build_standalone_post(p)
            continue
        title = f'Launching {p["name"]}'
        body = f'''<article class="card article" data-launch-icon="/assets/icons/{p["slug"]}.png">
  <div class="article__meta"><span class="kicker">LAUNCH</span><time datetime="{p["date"]}">{fmt_long(p["date"])}</time><span>· Product #{p["number"]}</span></div>
  <div class="product-hero" style="margin-bottom:24px">
    {icon(p, 96, "product-hero__icon")}
    <div class="product-hero__copy"><h1 style="font-size:clamp(32px,5vw,46px)">{e(title)}</h1><p style="font-size:18px;margin:8px 0 0">{e(p["pitch"])}</p></div>
  </div>
  <figure class="shot"><span class="og-frame"><img class="og-img" src="{launch_img(p)}" alt="{e(p["name"])}" width="1200" height="630" decoding="async"></span></figure>
  <div class="prose post">{post_body(p)}</div>
  <div class="product-hero__actions">
    <a class="btn btn--orange" href="{e(p["url"])}" data-outbound="{e(p["name"])}" rel="noopener">Try {e(p["name"])} →</a>
    <a class="btn btn--white" href="/products/{p["slug"]}/">Product page</a>
  </div>
  <div class="byline"><img src="/assets/malcolm-gordon-160.jpg" alt="" width="52" height="52"><div><strong>Mal Gordon</strong><br><span style="font-size:14px">Growth marketer and builder, Perth WA</span></div></div>
</article>'''
        ld = [{'@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': title, 'datePublished': p['date'],
               'description': p['pitch'], 'image': f'{SITE}/assets/og/products/{p["slug"]}.png', 'url': f'{SITE}/blog/{post_slug(p)}/',
               'author': {'@type': 'Person', 'name': 'Malcolm Gordon', 'url': SITE + '/'}}]
        page(f'/blog/{post_slug(p)}/', f'{title} — Mal Gordon', p['pitch'], body, active='/blog/', og=f'/assets/og/products/{p["slug"]}.png', jsonld=ld)


# ---------- about, ventures ----------

def build_about():
    ledger = open(os.path.join(ROOT, 'data', 'career-ledger.html'), encoding='utf-8').read()
    venture_slugs = {v['slug'] for v in ventures}

    def relink(m):
        slug = m.group(1)
        if slug in venture_slugs:
            return f'href="/ventures/{slug}/"'
        return f'href="/products/{slug}/"'
    ledger = re.sub(r'href="projects/([a-z0-9]+)\.html"', relink, ledger)
    ledger = re.sub(r'<h3>(<a href="/products/[^<]+</a>(?: · )?)+</h3>\s*<p class="role-name">Founder</p>\s*<p class="desc">[^<]*</p>',
                    f'<h3><a href="/products/">{TOTAL} products and counting</a></h3>\n        <p class="role-name">Founder</p>\n        <p class="desc">Every product I\'ve launched since {d(products[0]["date"]).strftime("%B %Y")} is on the <a href="/products/">products page</a>, with a launch post for each on the <a href="/blog/">blog</a>.</p>', ledger, count=1)
    socials = ''.join(f'<a class="pill" href="{u}" rel="noopener">{n}</a>' for u, n in SOCIALS)
    body = f'''<section class="hero">
  <div class="hero__copy">
    <img class="hero__photo" src="/assets/malcolm-gordon-320.jpg" alt="Mal Gordon" width="112" height="112">
    <h1>About Mal</h1>
    <p class="hero__lead">I'm a decade-plus growth marketer and startup community builder in Perth, Western Australia. I mentor founders through Startup Weekend and Plus Eight, run digital marketing for Edith Cowan University, and have shipped ventures on the side since 2005.</p>
    <div class="site-nav" style="margin-top:20px">{socials}</div>
  </div>
  <div class="hero__tiles">
    <div class="tile tile--lime" style="--t:0"><span class="tile__num tile__num--sm">{counter('15+ yrs')}</span><span class="tile__label">Digital marketing</span></div>
    <div class="tile" style="--t:1"><span class="tile__num tile__num--sm">{counter('12+ yrs')}</span><span class="tile__label">Startup Weekend mentor</span></div>
    <div class="tile" style="--t:2"><span class="tile__num tile__num--sm" data-count="{TOTAL}">{TOTAL}</span><span class="tile__label">Products launched</span></div>
  </div>
</section>
<section class="stats" aria-label="Career numbers">
  {''.join(stat_html(*x, i=i + 3) for i, x in enumerate(STATS_MONEY + STATS))}
</section>
{ledger}'''
    scripts = f'<script src="/assets/js/tabs.js?v={VERSION}"></script>\n<script src="/assets/js/ledger-filter.js?v={VERSION}"></script>\n<script src="/assets/js/skills-chart.js?v={VERSION}"></script>\n'
    ld = [{'@context': 'https://schema.org', '@type': 'ProfilePage', 'mainEntity': {'@type': 'Person', 'name': 'Malcolm Gordon', 'url': SITE + '/', 'sameAs': [u for u, _ in SOCIALS]}}]
    page('/about/', 'About Mal Gordon — growth marketer and builder', 'Career ledger, skills, recommendations and qualifications for Malcolm Gordon, growth marketer and startup community builder in Perth.',
         body, active='/about/', scripts=scripts, jsonld=ld)


def build_ventures():
    for v in ventures:
        outcomes = ''.join(f'<li>{e(o)}</li>' for o in v['outcomes'])
        link = f'<div class="product-hero__actions"><a class="btn btn--white" href="{e(v["url"])}" rel="noopener">{e(v["link_label"])}</a></div>' if v.get('url') else ''
        body = f'''<section class="page-hero">
  <div class="product-hero__meta"><span>Past venture</span><span>{e(v["meta"])}</span></div>
  <h1>{e(v["name"])}</h1>
  <p>{e(v["description"])}</p>
  {link}
</section>
<div class="two-col">
  <div class="card panel prose"><h2>Outcomes</h2><ul class="ticks">{outcomes}</ul></div>
  <aside class="card panel"><h2>Skills</h2>{'<div class="tags">' + ''.join(f'<span class="tag tag--plain">{e(s)}</span>' for s in v["skills"]) + '</div>'}
  <p style="margin:18px 0 0"><a href="/about/">← Back to the career ledger</a></p></aside>
</div>'''
        page(f'/ventures/{v["slug"]}/', f'{v["name"]} — past venture of Mal Gordon', v['description'][:155], body, active='/about/')


# ---------- forms ----------

def build_forms():
    forms = open(os.path.join(ROOT, 'data', 'forms.html'), encoding='utf-8').read()
    contact = re.search(r'<!-- CONTACT -->(.*?)<!-- /CONTACT -->', forms, re.S).group(1)
    brief = re.search(r'<!-- BRIEF -->(.*?)<!-- /BRIEF -->', forms, re.S).group(1)
    contact_js = re.search(r'<!-- CONTACT_JS -->(.*?)<!-- /CONTACT_JS -->', forms, re.S).group(1)
    brief_js = re.search(r'<!-- BRIEF_JS -->(.*?)<!-- /BRIEF_JS -->', forms, re.S).group(1)
    ts = '<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>\n'
    body = f'''<section class="page-hero page-hero--lime">
  <h1>Contact</h1>
  <p>Got a project, or just want to talk shop? Drop a note below and it goes straight to my inbox. Looking to hire me? Use the <a href="/work-with-me/">project briefing form</a>.</p>
</section>
<div class="section" style="max-width:640px">
  <div class="card panel">{contact}</div>
</div>'''
    page('/contact/', 'Contact Mal Gordon', 'Send Mal Gordon a message. For paid marketing, analytics or build work, use the project briefing form.', body, active='/contact/', scripts=contact_js + ts)
    body = f'''<section class="page-hero page-hero--blue">
  <h1>Work with me</h1>
  <p>Paid search, analytics and tracking, marketing automation, growth strategy and fast builds: tools, dashboards and microsites like the {TOTAL} products on this site.</p>
</section>
<div class="two-col">
  <div class="card panel">
    <h2>Project briefing</h2>
    <span class="min-note">Minimum engagement: $2,000 AUD / month</span>
    <p>Complete this form so I can assess fit and respond with availability and rates. Budgets are per month, in AUD.</p>
    {brief}
  </div>
  <aside class="card panel">
    <h2>What I do</h2>
    <ul class="ticks">
      <li>Paid search (Google Ads), with $10M+ in media spend managed</li>
      <li>Analytics and tracking</li>
      <li>Marketing automation</li>
      <li>Growth strategy</li>
      <li>Website and product builds</li>
      <li>Startup mentoring</li>
    </ul>
    <p style="margin:18px 0 0">Just want to say hello? <a href="/contact/">Send a message</a>.</p>
  </aside>
</div>'''
    page('/work-with-me/', 'Work with Mal Gordon — marketing, growth and builds', 'Hire Mal Gordon for paid search, analytics, marketing automation, growth strategy and fast product builds. Minimum engagement $2,000 AUD per month.',
         body, active='/work-with-me/', scripts=brief_js + ts)


def build_misc():
    page('/privacy/', 'Privacy — Mal Gordon', 'How malgordon.com handles analytics and the information you send through its forms.', '''<section class="page-hero"><h1>Privacy</h1><p>Short version: I count visits, and I read what you send me.</p></section>
<div class="section card panel prose" style="max-width:760px">
  <h2>Analytics</h2>
  <p>This site uses Google Analytics 4 to count page views and clicks, such as which products people open. It sets cookies in your browser for that purpose. I don't use it to identify you.</p>
  <h2>Forms</h2>
  <p>The contact and project briefing forms send what you enter to my email inbox, through a small Cloudflare Worker. Cloudflare Turnstile checks that a person, not a bot, sent the form. I use the details only to reply to you.</p>
  <h2>Product sites</h2>
  <p>Each product links to its own site, which has its own privacy terms.</p>
  <h2>Questions</h2>
  <p>Ask me anything about this through the <a href="/contact/">contact page</a>.</p>
</div>''')
    # 404 (GitHub Pages serves /404.html)
    doc = head('Page not found — Mal Gordon', 'This page has moved or never existed.', '/404.html', noindex=True) + header(None) + f'''<main id="main"><div class="wrap">
<section class="page-hero page-hero--orange notfound"><h1>404</h1><p style="margin:12px auto 0">That page didn't launch. Try the latest products instead.</p>
<div class="product-hero__actions" style="justify-content:center"><a class="btn btn--white" href="/">Home</a><a class="btn btn--lime" href="/products/">All products</a></div></section>
</div></main>
''' + footer()
    open(os.path.join(ROOT, '404.html'), 'w', encoding='utf-8').write(doc)
    # MalSpace is hand-built; refresh the shared header between its markers
    ms = os.path.join(ROOT, 'malspace', 'index.html')
    src = open(ms, encoding='utf-8').read()
    block = '<!-- site-header -->\n' + header('/malspace/') + '<!-- /site-header -->'
    src = re.sub(r'<!-- site-header -->.*?<!-- /site-header -->', lambda m: block, src, flags=re.S)
    src = re.sub(r'/assets/css/site\.css\?v=\d+', f'/assets/css/site.css?v={VERSION}', src)
    open(ms, 'w', encoding='utf-8').write(src)


# ---------- redirects, feeds ----------

def redirect(old_path, new_path, hash_map=None):
    js = ''
    if hash_map:
        js = '<script>var m=' + json.dumps(hash_map) + ';if(m[location.hash])location.replace(m[location.hash]);else location.replace("' + new_path + '");</script>'
    else:
        js = f'<script>location.replace("{new_path}"+location.hash)</script>'
    doc = f'''<!DOCTYPE html>
<html lang="en-AU"><head><meta charset="utf-8"><title>Moved</title>
<link rel="canonical" href="{SITE}{new_path}"><meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={new_path}">{js}</head>
<body><p>This page has moved to <a href="{new_path}">{SITE}{new_path}</a>.</p></body></html>
'''
    out = os.path.join(ROOT, old_path.lstrip('/'))
    if old_path.endswith('/'):
        out = os.path.join(out, 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(doc)


def build_redirects():
    for p in products:
        redirect(f'/projects/{p["slug"]}.html', f'/products/{p["slug"]}/')
    for v in ventures:
        redirect(f'/projects/{v["slug"]}.html', f'/ventures/{v["slug"]}/')
    redirect('/current-projects/', '/products/')
    redirect('/contact.html', '/contact/', {'#briefing': '/work-with-me/'})


def build_feeds():
    urls = ''.join(f'  <url><loc>{SITE}{p}</loc></url>\n' for p in SITEMAP + ['/malspace/'])
    open(os.path.join(ROOT, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    open(os.path.join(ROOT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
    items = ''
    for p in blog_items:
        own = p.get('standalone')
        pub = dt.datetime.combine(d(p['date']), dt.time(18, 0), tzinfo=dt.timezone(dt.timedelta(hours=8))).strftime('%a, %d %b %Y %H:%M:%S %z')
        link = f'{SITE}/blog/{p["slug"] if own else post_slug(p)}/'
        items += f'''  <item>
    <title>{e(p["title"] if own else "Launching " + p["name"])}</title>
    <link>{link}</link>
    <guid>{link}</guid>
    <pubDate>{pub}</pubDate>
    <description>{e(p["summary"] if own else p["pitch"])}</description>
  </item>
'''
    open(os.path.join(ROOT, 'feed.xml'), 'w', encoding='utf-8').write(f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>Mal Gordon — launches and posts</title>
  <link>{SITE}/</link>
  <atom:link href="{SITE}/feed.xml" rel="self" type="application/rss+xml"/>
  <description>Every product Mal Gordon launches, with a launch post for each.</description>
  <language>en-au</language>
{items}</channel>
</rss>
''')
    json.dump({'name': 'Mal Gordon', 'short_name': 'Mal Gordon', 'start_url': '/', 'display': 'browser', 'background_color': '#F4F1EA', 'theme_color': '#FF5B2E',
               'icons': [{'src': '/assets/brand/icon-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': '/assets/brand/icon-512.png', 'sizes': '512x512', 'type': 'image/png'}]},
              open(os.path.join(ROOT, 'site.webmanifest'), 'w'), indent=1)


def clean_generated():
    for d_ in ['page', 'products', 'games', 'christmas', 'blog', 'ventures', 'about', 'contact', 'work-with-me', 'privacy']:
        shutil.rmtree(os.path.join(ROOT, d_), ignore_errors=True)


if __name__ == '__main__':
    clean_generated()
    build_home()
    build_products_index()
    build_games()
    build_christmas()
    build_product_pages()
    build_blog()
    build_about()
    build_ventures()
    build_forms()
    build_misc()
    build_redirects()
    build_feeds()
    print(f'Built {len(SITEMAP)} pages for {TOTAL} products')
