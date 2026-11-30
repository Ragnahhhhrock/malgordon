import glob, re

SITE_URL = "https://malgordon.com"

KEYWORDS_HOME = ("Malcolm Gordon, startup mentor Perth, growth marketer, digital marketing "
                  "analyst, Startup Weekend Perth, Spacecubed, Plus Eight, ECU digital marketing, "
                  "startup community builder Western Australia")

PROJECT_KEYWORDS = {
    "wouldpieteat": "WouldPietEat, AI food judge, computer vision app, whole foods diet app",
    "hornetbay": "Hornet Bay, F/A-18 flight simulator, browser carrier ops game, dogfight game",
    "propcheq": "Propcheq, property inspection app, inspection report software, proptech Australia",
    "offsetcheck": "Offsetcheck, mortgage offset audit, bank interest checker, Australian homeowners",
    "outbackrun": "Outback Run, Nullarbor, arcade racing game, browser game, Out Run style",
    "brickifymyhome": "Brickify My Home, custom brick model, LEGO compatible, house model kit, 3D house preview",
    "tinselpatrol": "Tinsel Patrol, Christmas tree defence game, tower defence, browser game, cat game",
    "flykaitak": "Fly Kai Tak, Kai Tak Airport, Runway 13 IGS approach, Hong Kong flight simulator, browser flight sim",
    "stuckinline": "Stuck in Line, multiplayer queue game, game about waiting, browser game, global queue",
    "readmyspread": "Read My Spread, tarot reading app, tarot spread reader, photo tarot reading, AI tarot",
    "setsoflove": "SetsOfLove, gym dating site, dating for gym-goers, fitness singles, gym profiles",
    "lanparty1998": "LAN Party 98, LAN party simulator, browser DOOM deathmatch, 1998 LAN party, retro multiplayer, 3D browser game",
    "crossfaderhero": "Crossfader Hero, browser DJ game, DJ simulator, beatmatching practice, virtual DJ decks, 3D browser game",
    "powerpoint2vid": "PowerPoint2Vid, PowerPoint to video, pptx to video, Google Slides to video, AI explainer video, AI-directed video, narrated slide video, text-to-speech presentation",
    "tareeq": "Tareeq, learn Arabic, Arabic language app, Levantine Arabic, Palestinian Arabic, spaced repetition, commute learning, hands-free language learning",
    "projectx15": "Project X-15, X-15 rocket plane, X-15 flight simulator, browser flight sim, XLR99, Edwards AFB",
    "pumpkinsmash": "Pumpkin Smash, Halloween game, pumpkin smashing game, mobile tap game, free browser game, whack-a-mole style game",
    "ismercuryretro": "Is Mercury Retrograde, Mercury retrograde today, is Mercury in retrograde, Mercury retrograde dates, retrograde calendar, Mercury shadow period",
    "breakdancehero": "Breakdance Hero, breakdancing game, rhythm game, 80s electro game, b-boy game, free browser game, mobile rhythm game",
    "ranairwing": "Ran Air Wing, HMAS Melbourne, R21 aircraft carrier, A-4G Skyhawk, carrier flight simulator, Royal Australian Navy, browser flight sim",
    "striketris": "StrikeTris, Tetris meets Counter-Strike, arena shooter, browser shooter, falling blocks game, team shooter, free browser game",
    "30products30days": "30 Products in 30 Days, product challenge, ship a product a day, build in public, 30 day challenge",
    "adventcalendarcreator": "Advent Calendar Creator, digital advent calendar, photo advent calendar, Christmas countdown, free advent calendar maker, shareable advent calendar",
    "baublesmash": "Bauble Smash, Christmas game, bauble smashing game, Christmas tap game, mobile tap game, free browser game",
    "mybirthdayvideo": "My Birthday Video, birthday video maker, photo birthday video, free birthday video, browser video tool, photo slideshow",
    "malgordon": "malgordon.com, Malcolm Gordon portfolio, personal website, career ledger, static site, GitHub Pages",
    "charttv": "Charttv, technical analysis vlog, finance YouTube channel",
    "sleepcap": "Sleep-cap.com, Joomla e-commerce, early e-commerce build",
    "blingvaders": "Blingvaders, retro jewellery brand, viral product launch",
    "buildcloud": "Buildcloud, construction tech startup, Lean Canvas",
    "threadster": "Threadster, Startup Weekend Perth, indie designer platform",
    "adshirts": "AdShirts, wearable ad-tech, digital display t-shirts",
}

def build_head_extra(path, title, description, is_home):
    if is_home:
        url = SITE_URL + "/"
        img = SITE_URL + "/assets/social-share.png"
        fav_prefix = ""
        keywords = KEYWORDS_HOME
    else:
        slug = path.split("/")[-1].replace(".html", "")
        url = f"{SITE_URL}/projects/{slug}.html"
        img = SITE_URL + "/assets/social-share.png"
        fav_prefix = "../"
        keywords = PROJECT_KEYWORDS.get(slug, "Malcolm Gordon, Perth startup builder")

    return f'''<meta name="keywords" content="{keywords}">
<link rel="canonical" href="{url}">

<!-- Favicons -->
<link rel="icon" type="image/svg+xml" href="{fav_prefix}favicon.svg">
<link rel="icon" type="image/png" sizes="32x32" href="{fav_prefix}favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="{fav_prefix}favicon-16.png">
<link rel="apple-touch-icon" sizes="180x180" href="{fav_prefix}apple-touch-icon.png">
<link rel="icon" href="{fav_prefix}favicon.ico">

<!-- Open Graph -->
<meta property="og:type" content="{'website' if is_home else 'article'}">
<meta property="og:site_name" content="Malcolm Gordon">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">

<!-- Twitter Card -->
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@malgordon">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{description}">
<meta name="twitter:image" content="{img}">
'''

files = ["index.html"] + glob.glob("projects/*.html")

for path in files:
    with open(path) as f:
        c = f.read()

    title_m = re.search(r"<title>(.*?)</title>", c, re.S)
    desc_m = re.search(r'<meta name="description" content="(.*?)">', c, re.S)
    title = title_m.group(1).replace("&amp;", "&")
    description = desc_m.group(1).replace("&amp;", "&")

    is_home = path == "index.html"
    extra = build_head_extra(path, title, description, is_home)

    marker = desc_m.group(0)
    assert marker in c
    c = c.replace(marker, marker + "\n" + extra, 1)

    with open(path, "w") as f:
        f.write(c)
    print("updated", path)
