"""One-off import: build data/products.json from the old project pages plus
30 Products 30 Days launches. Kept for reference; data/products.json is now
the source of truth and is edited directly."""
import html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def clean(s):
    return html.unescape(re.sub(r'<[^>]+>', '', s)).strip()


def parse_page(slug):
    p = os.path.join(ROOT, 'projects', f'{slug}.html')
    h = open(p, encoding='utf-8').read()
    g = lambda pat: (re.search(pat, h, re.S) or [None, ''])[1]
    return {
        'status': clean(g(r'<span class="status[^"]*">(.*?)</span>')).replace('●', '').replace('◐', '').strip(),
        'title': clean(g(r'<h1>(.*?)</h1>')),
        'meta': clean(g(r'<p class="meta">(.*?)</p>')),
        'lede': clean(g(r'<p class="lede">(.*?)</p>')),
        'url': g(r'<a class="site-link" href="([^"]+)"'),
        'image': g(r'<img class="featured-image" src="\.\./([^"]+)"'),
        'outcomes': [clean(x) for x in re.findall(r'<li>(.*?)</li>', g(r'<ul class="outcomes">(.*?)</ul>'), re.S)],
        'skills': [clean(x) for x in re.findall(r'<span class="tag skill">(.*?)</span>', h)],
    }


# slug, old page, date, categories (30 Products 30 Days set)
SITE = [
    ('wouldpieteat', 'wouldpieteat', '2026-07-08', ['AI', 'Health', 'Photos']),
    ('hornetbay', 'hornetbay', '2026-07-21', ['Games', 'Web']),
    ('propcheq', 'propcheq', '2026-08-05', ['Productivity', 'Photos']),
    ('malgordon', 'malgordon', '2026-08-05', ['Web']),
    ('offsetcheck', 'offsetcheck', '2026-08-21', ['Finance']),
    ('outbackrun', 'outbackrun', '2026-08-28', ['Games']),
    ('tinselpatrol', 'tinselpatrol', '2026-09-26', ['Games', 'Christmas']),
    ('brickifymyhome', 'brickifymyhome', '2026-09-28', ['Physical', 'Creative tools', 'Photos']),
    ('flykaitak', 'flykaitak', '2026-10-02', ['Games', 'Web']),
    ('stuckinline', 'stuckinline', '2026-10-06', ['Games', 'Social']),
    ('setsoflove', 'setsoflove', '2026-10-07', ['Social', 'Health']),
    ('readmyspread', 'readmyspread', '2026-10-08', ['AI', 'Photos', 'Creative tools']),
    ('tarotgoth', 'tarotgoth', '2026-10-08', ['AI', 'Photos']),
    ('lanparty1998', 'lanparty1998', '2026-10-10', ['Games', 'Social']),
    ('crossfaderhero', 'crossfaderhero', '2026-10-12', ['Games', 'Music']),
    ('powerpoint2vid', 'powerpoint2vid', '2026-10-21', ['Video', 'Productivity', 'AI']),
    ('tareeq', 'tareeq', '2026-10-22', ['Education', 'Mobile first']),
    ('malspace', 'malspace', '2026-10-24', ['Web', 'Social']),
    ('projectx15', 'projectx15', '2026-10-27', ['Games', 'Web']),
    ('pumpkinsmash', 'pumpkinsmash', '2026-10-28', ['Games', 'Mobile first']),
    ('ismercuryretro', 'ismercuryretro', '2026-10-29', ['Web']),
    ('breakdancehero', 'breakdancehero', '2026-10-31', ['Games', 'Music', 'Mobile first']),
    ('striketris', 'striketris', '2026-11-05', ['Games', 'Web']),
    ('ranairwing', 'ranairwing', '2026-11-11', ['Games', 'Web']),
    ('30products30days', '30products30days', '2026-11-14', ['Community', 'Web']),
    ('baublesmash', 'baublesmash', '2026-11-24', ['Games', 'Christmas', 'Mobile first']),
    ('adventcalendarcreator', 'adventcalendarcreator', '2026-11-27', ['Photos', 'Christmas', 'Creative tools']),
    ('mybirthdayvideo', 'mybirthdayvideo', '2026-11-29', ['Video', 'Photos', 'Creative tools']),
]

# 30 Products 30 Days day numbers for products that are also on the challenge
P30_DAY = {'adventcalendarcreator': 1, 'baublesmash': 2, 'mybirthdayvideo': 3, '30products30days': 7,
           'readmyspread': 9, 'breakdancehero': 12, 'ranairwing': 22, 'tinselpatrol': 28}

HOME = open(os.path.join(ROOT, 'scripts', 'old_home_cards.html'), encoding='utf-8').read()
CARD_PITCH = {re.search(r'projects/([^.]+)\.html', a).group(1): clean(re.search(r'<p>(.*?)</p>', a, re.S).group(1))
              for a in re.findall(r'<a class="card" href="projects/[^"]+".*?</a>', HOME, re.S)}

CHALLENGE = json.load(open(os.path.join(ROOT, 'scripts', 'p30_launches.json'), encoding='utf-8'))

products = []
for slug, page, date, cats in SITE:
    d = parse_page(page)
    products.append({
        'slug': slug, 'name': d['title'], 'date': date, 'url': d['url'], 'categories': cats,
        'pitch': CARD_PITCH.get(page) or d['lede'], 'description': d['lede'],
        'outcomes': d['outcomes'], 'skills': d['skills'], 'role': d['meta'],
        'screenshot': d['image'], 'p30_day': P30_DAY.get(slug), 'post': None,
    })
for c in CHALLENGE:
    products.append({
        'slug': c['slug'], 'name': c['name'], 'date': c['date'], 'url': c['url'], 'categories': c['categories'],
        'pitch': c['pitch'], 'description': c['pitch'], 'outcomes': [], 'skills': [], 'role': '2026 — Present · Founder',
        'screenshot': f"assets/projects/{c['slug']}.jpg", 'p30_day': c['day'], 'post': c['body'],
    })

products.sort(key=lambda p: (p['date'], 0))
# keep the established order for same-day launches
order_fix = {'propcheq': 0, 'malgordon': 1, 'readmyspread': 0, 'tarotgoth': 1}
products.sort(key=lambda p: (p['date'], order_fix.get(p['slug'], 0)))
for i, p in enumerate(products, 1):
    p['number'] = i

os.makedirs(os.path.join(ROOT, 'data'), exist_ok=True)
json.dump(products, open(os.path.join(ROOT, 'data', 'products.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(len(products), 'products')
