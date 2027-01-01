"""Builds the CyberManiac info site (static HTML for GitHub Pages).

    python build.py            # before launch: "Coming soon to Google Play" button (tagged Play link)
    python build.py --live     # after the Play listing is public: official Google Play badge image

Edit the copy here, then rebuild. Output (index.html, privacy-policy.html, delete-data.html, 404.html,
sitemap.xml) is written next to this file. No dependencies beyond the standard library.
"""
import html
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LIVE = "--live" in sys.argv

SITE = "https://cybermaniac.kalmarium.com"
NAME = "CyberManiac"
SLUG = "cybermaniac"
PKG = "com.kalmarium.cybermaniac"
EMAIL = "kalmariumservices@gmail.com"
TODAY = "2026-12-05"
OG_IMAGE = SITE + "/assets/og.jpg"
APPSTORE = "https://apps.apple.com/app/id6846502480"
PLAY_BASE = "https://play.google.com/store/apps/details?id=" + PKG


def play(medium):
    return PLAY_BASE + "&referrer=utm_source%3Dwebsite%26utm_medium%3D" + medium


def esc(s):
    return html.escape(s, quote=True)


def hub(medium):
    return "https://apps.kalmarium.com/?utm_source=%s&amp;utm_medium=%s" % (SLUG, medium)


def sister(host):
    return "https://%s.kalmarium.com/?utm_source=%s&amp;utm_medium=footer&amp;utm_campaign=sister" % (host, SLUG)


def play_button(medium, lazy=False):
    link = esc(play(medium))
    if LIVE:
        return ('<a class="badge" href="%s" aria-label="Get it on Google Play: %s" rel="noopener">'
                '<img src="img/google-play-badge.png" alt="Get it on Google Play" width="646" height="250" '
                'style="width:200px;height:auto"%s></a>'
                '<a class="badge badge-apple" href="%s" aria-label="Download on the App Store: %s" rel="noopener">'
                '<img src="img/app-store-badge.svg" alt="Download on the App Store" width="120" height="40" '
                'style="width:auto;height:60px"%s></a>'
                % (link, NAME, ' loading="lazy"' if lazy else "", APPSTORE, NAME, ' loading="lazy"' if lazy else ""))
    return ('<a class="btn" href="%s" rel="noopener">Coming soon to Google Play</a>' % link)


TITLE = "CyberManiac - 3D Maze Chase Game for Android and iPhone"
DESC = ("Guide a chrome droid up a 99-floor sci-fi tower and outsmart security daemons. "
        "A 3D maze chase for Android and iPhone with Rule Chip upgrades. Free to play with ads.")
OG_ALT = "CyberManiac title on a dark teal background with a glowing cyan maze and a chrome droid"

FAQ = [
    ("Is CyberManiac free?",
     "Yes. It is free to play with ads: one banner at the bottom of the screen all the time, and an optional "
     "video ad after game over that you can choose to watch for 5 more lives. A one-time purchase, Remove ads, "
     "removes the ads. There is no subscription."),
    ("Do I need an account?",
     "No. There is no account or sign-up and we run no server for the game. Your progress and settings are "
     "stored on your own device."),
    ("What data does the game collect?",
     "We collect nothing ourselves and have no analytics of our own. Ads are served by Google AdMob, which "
     "processes data such as the advertising ID and approximate location when an ad is shown. In the EEA, the UK "
     "and Switzerland the app asks for your consent first, and you can change your choice under Privacy options "
     "in the app. Details are in the privacy policy."),
    ("How do the floors open?",
     "Collect every data bit on a floor to clear it, then find the lift. Floors open two ahead: clear floor 1 to "
     "open floor 3, clear floor 2 to open floor 4, and so on. Each floor is its own maze with its own enemies and "
     "theme, and the difficulty rises from easy to hard."),
    ("What happens when I run out of lives?",
     "You have 5 lives per game. After game over you can choose to watch a rewarded video ad to get 5 more lives. "
     "You never have to watch it."),
    ("Can I play with a gamepad or on a TV?",
     "Yes. CyberManiac supports wired and Bluetooth gamepads and a TV remote. On phones and tablets you can use "
     "swipes, an on-screen D-pad, split buttons or tilt."),
    ("Is it suitable for children?",
     "CyberManiac is meant for players aged 13 and over. It has mild cartoon sci-fi violence against robots, and "
     "the free version shows ads."),
    ("Is the art AI-generated?",
     "The key art and trailer images for CyberManiac are AI-generated, and we label them as such. Music and sound "
     "effects are by Juhani Junkala (CC0)."),
]

ORG = {
    "@type": "Organization",
    "@id": "https://apps.kalmarium.com/#org",
    "name": "Kalmarium Services",
    "legalName": "Kalmarium Services B.V.",
    "alternateName": ["Kalmarium", "Kalmarium Apps"],
    "url": "https://apps.kalmarium.com/",
    "logo": "https://apps.kalmarium.com/brand/dev-icon-512.png",
    "email": EMAIL,
    "sameAs": [
        "https://play.google.com/store/apps/developer?id=Kalmarium+Services",
        "https://www.youtube.com/@kalmariumservices",
        "https://kalmarium.com",
    ],
}


def jsonld():
    graph = [
        {
            "@type": ["VideoGame", "MobileApplication"],
            "@id": SITE + "/#app",
            "name": NAME,
            "description": ("CyberManiac is a 3D top-down maze chase for Android and iPhone set in a 99-floor dark sci-fi tower. "
                            "Guide a chrome droid, collect every data bit, avoid security daemons, use Rule Chip "
                            "upgrades and find the lift. Free to play with ads and one optional purchase to remove them."),
            "operatingSystem": "Android",
            "applicationCategory": "GameApplication",
            "gamePlatform": "Android",
            "genre": "Arcade",
            "playMode": "SinglePlayer",
            "inLanguage": "en",
            "contentRating": "13+",
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
            "installUrl": play("hero"),
            "url": SITE + "/",
            "image": OG_IMAGE,
            "screenshot": [SITE + "/img/" + f for f, _ in SHOTS],
            "video": {"@type": "VideoObject", "name": "CyberManiac trailer", "description": "Trailer for CyberManiac, a 3D maze chase for Android and iPhone.", "thumbnailUrl": SITE + "/img/trailer-poster.jpg", "contentUrl": SITE + "/trailer.mp4", "uploadDate": "2026-11-28", "duration": "PT28S"},
            "publisher": {"@id": ORG["@id"]},
        },
        {
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q,
                 "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ
            ],
        },
        ORG,
        {"@type": "WebSite", "@id": SITE + "/#website", "name": NAME, "url": SITE + "/",
         "publisher": {"@id": ORG["@id"]}},
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=1, ensure_ascii=False)


def head(title, desc, path, extra="", root_prefix="", with_og=True, noindex=False):
    canon = SITE + path
    h = ['<!doctype html>', '<html lang="en">', '<head>', '<meta charset="utf-8">',
         '<meta name="viewport" content="width=device-width, initial-scale=1">',
         '<title>%s</title>' % esc(title),
         '<meta name="description" content="%s">' % esc(desc)]
    if noindex:
        h.append('<meta name="robots" content="noindex">')
    h += ['<meta name="theme-color" content="#05090b">',
          '<link rel="canonical" href="%s">' % canon,
          '<link rel="icon" type="image/png" sizes="192x192" href="%sicon.png">' % root_prefix]
    if with_og:
        h += ['<meta property="og:type" content="website">',
              '<meta property="og:site_name" content="%s">' % NAME,
              '<meta property="og:title" content="%s">' % esc(title),
              '<meta property="og:description" content="%s">' % esc(desc),
              '<meta property="og:url" content="%s">' % canon,
              '<meta property="og:image" content="%s">' % OG_IMAGE,
              '<meta property="og:image:width" content="1200">',
              '<meta property="og:image:height" content="630">',
              '<meta property="og:image:alt" content="%s">' % esc(OG_ALT),
              '<meta name="twitter:card" content="summary_large_image">',
              '<meta name="twitter:title" content="%s">' % esc(title),
              '<meta name="twitter:description" content="%s">' % esc(desc),
              '<meta name="twitter:image" content="%s">' % OG_IMAGE]
    h.append('<link rel="stylesheet" href="%sassets/style.css">' % root_prefix)
    if extra:
        h.append(extra)
    h.append('<script defer src="https://overwatch.kalmarium.com/h.js" data-app="%s"></script>' % SLUG)
    h.append('</head>')
    return "\n".join(h)


LOGO = ('<svg width="34" height="34" viewBox="0 0 64 64" aria-hidden="true" focusable="false">'
        '<polygon points="32,4 56,18 56,46 32,60 8,46 8,18" fill="#091216" stroke="#22e3f0" stroke-width="4" stroke-linejoin="round"/>'
        '<rect x="18" y="26" width="28" height="10" rx="5" fill="#fbbf24"/></svg>')


def header(prefix=""):
    nav = ""
    if prefix == "":
        nav = ('<nav aria-label="Page sections"><ul>'
               '<li><a href="#trailer">Trailer</a></li><li><a href="#screens">Screenshots</a></li><li><a href="#features">Features</a></li><li><a href="#how">How it works</a></li>'
               '<li><a href="#chips">Rule Chips</a></li><li><a href="#controls">Controls</a></li>'
               '<li><a href="#price">Price and ads</a></li><li><a href="#faq">FAQ</a></li></ul></nav>')
    else:
        nav = ('<nav aria-label="Site"><ul><li><a href="%s">Home</a></li>'
               '<li><a href="%sprivacy-policy.html">Privacy policy</a></li>'
               '<li><a href="%sdelete-data.html">Delete your data</a></li></ul></nav>' % (prefix or "./", prefix, prefix))
    return ('<a class="skip" href="#main">Skip to content</a>\n<header class="top"><div class="wrap">'
            '<div class="brandwrap"><a class="brand" href="%s">%s<span>Cyber<b>Maniac</b></span></a>'
            '<a class="byline" href="%s">By Kalmarium Services</a></div>%s</div></header>'
            % (prefix or "./", LOGO, hub("byline"), nav))


def footer(prefix=""):
    return """<footer>
<div class="wrap">
<div class="two">
<div>
<h2>CyberManiac</h2>
<ul>
<li><a href="{p}privacy-policy.html">Privacy policy</a></li>
<li><a href="{p}delete-data.html">Delete your data</a></li>
<li><a href="{play}" rel="noopener">CyberManiac on Google Play</a></li>
<li>Contact: <a href="mailto:{mail}">{mail}</a></li>
</ul>
<p class="note">Key art and trailer images are AI-generated. Music and sound effects by Juhani Junkala (CC0).</p>
</div>
<div>
<h2>More apps by Kalmarium Services</h2>
<ul class="more">
<li><a href="{hub}">All Kalmarium apps</a></li>
<li><a href="{s_knowdrop}">Knowdrop: daily trivia quiz</a></li>
<li><a href="{s_tank}">Tankageddon: offline tank shooter</a></li>
<li><a href="{s_mahjong}">Mahjong365: mahjong solitaire with large tiles</a></li>
<li><a href="{s_lingua}">Lingua Pairs: word memory game for languages</a></li>
<li><a href="{s_bilingua}">Multilingual Reader: bilingual EPUB and PDF reader</a></li>
<li><a href="{s_prep}">Prep 4 Cert: Microsoft exam practice questions</a></li>
<li><a href="{s_net}">Ultimate Network Troubleshooter: WiFi analyzer and network tools</a></li>
<li><a href="{s_intercom}">Lazy Intercom: family intercom for Android</a></li>
<li><a href="{s_crack}">Crack A Fold: foldable phone prank</a></li>
</ul>
</div>
</div>
<div class="legal">
<p>&copy; 2026 Kalmarium Services B.V., the Netherlands.</p>
<p><a href="https://kalmarium.com">kalmarium.com</a></p>
{tm}
</div>
</div>
</footer>""".format(
        p=prefix, play=esc(play("footer")), mail=EMAIL, hub=hub("footer"),
        s_knowdrop=sister("knowdrop"), s_tank=sister("tankageddon"), s_mahjong=sister("mahjong365"),
        s_lingua=sister("lingua"), s_bilingua=sister("bilingua"), s_prep=sister("prep4cert"),
        s_net=sister("netcheck"), s_intercom=sister("intercom"), s_crack=sister("crackafold"),
        tm=("<p>Google Play and the Google Play logo are trademarks of Google LLC. Apple and the App Store are trademarks of Apple Inc.</p>" if LIVE else ""))


MAZE_SVG = """<svg viewBox="0 0 400 400" role="img" aria-label="Illustration: a glowing cyan maze with an amber droid, lime data bits and a coral daemon" xmlns="http://www.w3.org/2000/svg">
<rect width="400" height="400" style="fill:var(--card)"/>
<g fill="none" style="stroke:var(--cyan)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" opacity=".9">
<path d="M30 30H370V370H30Z"/>
<path d="M30 110H150M110 110V190M190 30V110M190 110H290M290 110V190M30 190H110M190 190H290M190 190V270M110 270H190M110 270V370M290 270H370M290 270V330M190 330H290"/>
</g>
<g style="fill:var(--lime)">
<rect x="57" y="67" width="7" height="7" rx="1.5"/><rect x="87" y="67" width="7" height="7" rx="1.5"/><rect x="117" y="67" width="7" height="7" rx="1.5"/><rect x="147" y="67" width="7" height="7" rx="1.5"/>
<rect x="217" y="67" width="7" height="7" rx="1.5"/><rect x="247" y="67" width="7" height="7" rx="1.5"/><rect x="277" y="67" width="7" height="7" rx="1.5"/><rect x="307" y="67" width="7" height="7" rx="1.5"/><rect x="337" y="67" width="7" height="7" rx="1.5"/>
<rect x="47" y="147" width="7" height="7" rx="1.5"/><rect x="77" y="147" width="7" height="7" rx="1.5"/><rect x="167" y="147" width="7" height="7" rx="1.5"/><rect x="197" y="147" width="7" height="7" rx="1.5"/><rect x="227" y="147" width="7" height="7" rx="1.5"/><rect x="257" y="147" width="7" height="7" rx="1.5"/><rect x="317" y="147" width="7" height="7" rx="1.5"/><rect x="347" y="147" width="7" height="7" rx="1.5"/>
<rect x="57" y="227" width="7" height="7" rx="1.5"/><rect x="87" y="227" width="7" height="7" rx="1.5"/><rect x="137" y="227" width="7" height="7" rx="1.5"/><rect x="217" y="227" width="7" height="7" rx="1.5"/><rect x="247" y="227" width="7" height="7" rx="1.5"/><rect x="347" y="227" width="7" height="7" rx="1.5"/>
<rect x="147" y="307" width="7" height="7" rx="1.5"/><rect x="237" y="297" width="7" height="7" rx="1.5"/><rect x="327" y="297" width="7" height="7" rx="1.5"/><rect x="67" y="327" width="7" height="7" rx="1.5"/>
</g>
<g>
<polygon points="140,133 155,141.5 155,158.5 140,167 125,158.5 125,141.5" fill="#cfdcde" stroke="#22e3f0" stroke-width="3" stroke-linejoin="round"/>
<rect x="129" y="146" width="22" height="8" rx="4" style="fill:var(--amber)"/>
<path d="M320 222L334 238L320 254L306 238Z" style="fill:var(--danger)"/>
<path d="M120 310L134 326L120 342L106 326Z" style="fill:var(--danger)" opacity=".8"/>
</g>
</svg>"""


SHOTS = [
    ("shot-01.webp", "Outrun the security daemons: a droid in a lit corridor of a dark tower floor"),
    ("shot-02.webp", "Magma Ball chip melting everything in its path"),
    ("shot-03.webp", "Roll Up chip: the droid curls into a wrecking ball"),
    ("shot-04.webp", "Black Hole chip swallowing daemons"),
    ("shot-05.webp", "Blades chip: spinning blades cut through enemies"),
    ("shot-06.webp", "Freeze chip freezing the whole floor"),
    ("shot-07.webp", "Fog of war hides what hunts you"),
    ("shot-08.webp", "Climb all 99 floors: an Extra Life pickup on the way to the lift"),
]


def shots_html():
    return "\n".join('<img src="img/%s" width="720" height="1280" loading="lazy" alt="%s">' % (f, esc(a)) for f, a in SHOTS)


def index_html():
    faq_html = "\n".join('<details><summary>%s</summary><p>%s</p></details>' % (esc(q), esc(a)) for q, a in FAQ)
    body = """<body>
{header}
<main id="main">
<section class="hero" aria-labelledby="top-h">
<div class="wrap">
<div>
<p class="eyebrow">Android and iPhone game</p>
<h1 id="top-h">CyberManiac: <em>3D maze chase</em> through a dark 99-floor tower</h1>
<p class="lead">Guide a chrome droid through a futuristic office tower. Collect every data bit on a floor to clear it, dodge the security daemons, then find the lift. Fog of war, breakable partitions and eight Rule Chip upgrades keep every floor tense.</p>
<div class="cta">
{btn}
<small>Free to play with ads. One optional purchase removes them.</small>
</div>
<ul class="chips" aria-label="At a glance">
<li>99 floors</li>
<li>No account</li>
<li>Gamepad and TV remote</li>
<li>Phones, tablets, foldables</li>
</ul>
</div>
<figure class="art">
<img src="img/feature.webp" width="1024" height="500" alt="{og_alt}">
</figure>
</div>
</section>

<section id="trailer" aria-labelledby="trailer-h">
<div class="wrap">
<h2 id="trailer-h">Watch the CyberManiac trailer</h2>
<div class="video">
<video controls preload="none" playsinline poster="img/trailer-poster.jpg" aria-label="CyberManiac trailer">
<source src="trailer.mp4" type="video/mp4">
</video>
</div>
<p class="related-app">Trailer images are AI-generated. The screenshots below are from the game.</p>
</div>
</section>

<section id="screens" class="band" aria-labelledby="screens-h">
<div class="wrap">
<h2 id="screens-h">CyberManiac screenshots</h2>
<div class="shots">
{shots}
</div>
</div>
</section>

<section id="features" aria-labelledby="features-h">
<div class="wrap">
<h2 id="features-h">A maze chase in a dark sci-fi tower</h2>
<p class="lead">These are the things the game actually does.</p>
<div class="grid">
<article class="card"><p class="num">01</p><h3>99 floors, each its own maze</h3><p>Every floor has its own maze, enemies and theme. Difficulty rises from easy to hard as you climb the tower.</p></article>
<article class="card"><p class="num">02</p><h3>Security daemons</h3><p>Hunter drones, hooded wraiths, split-masks and glitch swarms patrol the corridors. Learn how each one moves, then outsmart it.</p></article>
<article class="card"><p class="num">03</p><h3>Rule Chips</h3><p>Pick up upgrades that change what the droid can do: a wrecking ball, a glowing magma ball, spinning blades, a black hole and more.</p></article>
<article class="card"><p class="num">04</p><h3>Fog of war and breakable partitions</h3><p>Areas stay dark until you explore them, and some partitions can be smashed to open new routes.</p></article>
<article class="card"><p class="num">05</p><h3>Play it your way</h3><p>Swipe, on-screen D-pad, split buttons, tilt, wired and Bluetooth gamepads or a TV remote. It works on phones, tablets and folding phones.</p></article>
<article class="card"><p class="num">06</p><h3>Retro chiptune sound</h3><p>A chiptune soundtrack and 8-bit sound effects, with sound you can adjust in Settings.</p></article>
</div>
</div>
</section>

<section id="how" class="band" aria-labelledby="how-h">
<div class="wrap two">
<div>
<h2 id="how-h">How it works</h2>
<ol class="steps">
<li>Collect every data bit on the floor to clear it.</li>
<li>Avoid the security daemons. Use Rule Chips to turn the chase around.</li>
<li>Find the lift to move on. Floors open two ahead: clear floor 1 to open floor 3.</li>
<li>You get 5 lives per game. Reach as high as you can.</li>
</ol>
</div>
<div>
<h2>Made for quick runs</h2>
<p>Each floor is a compact maze, so a floor fits into a short break. Your progress is saved on your device, so you can pick up where you stopped.</p>
</div>
</div>
</section>

<section id="chips" aria-labelledby="chips-h">
<div class="wrap">
<h2 id="chips-h">Rule Chips: eight upgrades</h2>
<p class="lead">Chips rewrite what the droid can do for a while.</p>
<ul class="chiplist">
<li><strong>Roll Up</strong>: curl into a wrecking ball.</li>
<li><strong>Magma Ball</strong>: a glowing ball of heat.</li>
<li><strong>Blades</strong>: spinning blades around the droid.</li>
<li><strong>Black Hole</strong>: swallows enemies.</li>
<li><strong>Overclock</strong>: more speed.</li>
<li><strong>Phase</strong>: pass through walls.</li>
<li><strong>Freeze</strong>: freeze the daemons.</li>
<li><strong>EMP</strong>: an EMP burst against the daemons.</li>
</ul>
</div>
</section>

<section id="controls" class="band" aria-labelledby="controls-h">
<div class="wrap two">
<div>
<h2 id="controls-h">Controls</h2>
<ul class="small-list">
<li>Swipe anywhere on the screen.</li>
<li>On-screen D-pad or split buttons.</li>
<li>Tilt the device to steer, using its motion sensors.</li>
<li>Wired and Bluetooth gamepads.</li>
<li>TV remote.</li>
</ul>
</div>
<div>
<h2>Every screen size</h2>
<p>CyberManiac works on phones, tablets and folding phones. Sensor data for tilt is used on the device only and never leaves it.</p>
</div>
</div>
</section>

<section id="price" aria-labelledby="price-h">
<div class="wrap">
<h2 id="price-h">Price and ads, stated plainly</h2>
<div class="card price">
<p><strong>Free to play.</strong> The free version shows one banner ad at the bottom of the screen all the time. After game over you can choose to watch a rewarded video ad to get 5 more lives. A one-time purchase, Remove ads, removes the ads. The price is shown in Google Play in your own currency, and purchases are handled by Google Play. There is no subscription. Ads come from Google AdMob; in the EEA, the UK and Switzerland the app asks for your consent first and you can change it under Privacy options. See the <a href="privacy-policy.html">privacy policy</a>.</p>
</div>
<p class="related-app">Age: players aged 13 and over. Mild cartoon sci-fi violence against robots.</p>
</div>
</section>

<section id="faq" class="band" aria-labelledby="faq-h">
<div class="wrap">
<h2 id="faq-h">Questions and answers</h2>
{faq}
</div>
</section>

<section id="credits" aria-labelledby="credits-h">
<div class="wrap two">
<div>
<h2 id="credits-h">Credits</h2>
<ul class="small-list">
<li>Game by Kalmarium Services B.V., the Netherlands.</li>
<li>Music and sound effects by Juhani Junkala, released under CC0 on opengameart.org. No attribution is required, and we say thanks anyway.</li>
<li>Key art and trailer images are AI-generated and labelled as such.</li>
</ul>
</div>
<div>
<h2>Contact</h2>
<p>Questions, bug reports or feedback: <a href="mailto:{mail}">{mail}</a>.</p>
<p class="related-app">If you like CyberManiac, try <a href="https://tankageddon.kalmarium.com/?utm_source={slug}&amp;utm_medium=related">Tankageddon: offline tank shooter</a>.</p>
</div>
</div>
</section>

<section class="band" aria-labelledby="get-h">
<div class="wrap">
<h2 id="get-h">Climb the tower</h2>
<p class="lead">For Android phones, tablets and foldables.</p>
<div class="cta">
{btn2}
</div>
</div>
</section>
</main>
{footer}
</body>
</html>""".format(header=header(""), btn=play_button("hero"), btn2=play_button("bottom", lazy=True), og_alt=esc(OG_ALT), shots=shots_html(),
                   faq=faq_html, mail=EMAIL, slug=SLUG, footer=footer(""))
    ld = '<script type="application/ld+json">\n%s\n</script>' % jsonld()
    return head(TITLE, DESC, "/", extra=ld) + "\n" + body + "\n"


def doc_page(title, desc, path, h1, lead, inner):
    return (head(title, desc, path, with_og=True) + "\n<body>\n" + header("./") + "\n<main id=\"main\" class=\"doc\">\n<h1>"
            + h1 + "</h1>\n<p class=\"lead\">" + lead + "</p>\n" + inner + "\n</main>\n" + footer("") + "\n</body>\n</html>\n")


PRIVACY = """
<p><strong>Who we are.</strong> CyberManiac is published by Kalmarium Services B.V., the Netherlands ("we"), who are responsible for the data described here. Contact: <a href="mailto:{mail}">{mail}</a>.</p>

<h2>1. Summary</h2>
<p>CyberManiac has no account and no server of ours. Your game progress and settings stay on your device. The game is free with ads: a banner at the bottom of the screen and an optional video ad after game over. The ads are served by Google AdMob, which processes data such as your advertising ID, device information and approximate location when an ad is shown. We have no analytics of our own. In the European Economic Area (EEA), the UK and Switzerland the app asks for your consent before ads are requested, and you can change your choice at any time. A one-time purchase, Remove ads, removes the ads. The game is not meant for children under 13.</p>

<h2>2. Data that stays on your device</h2>
<p>Your game progress (for example which floors you have cleared) and your settings (controls, display and sound options) are stored in the app's local storage on your device. We never receive them. They are removed when you uninstall the app or clear its storage. If you have Android's own device backup switched on, your phone or Google account settings decide whether app data is included in that backup; we do not control or receive it.</p>
<p>The game files are bundled in the app. The app serves them to its own game view from a loopback address (127.0.0.1) inside your device. This traffic never leaves your device.</p>
<p>If you choose tilt controls, the app reads your device's motion sensors to steer the droid. This is processed on the device only and nothing is stored or sent. While you play, the app also keeps the screen from turning off.</p>

<h2>3. Data that leaves your device</h2>
<h3>Advertising (free version)</h3>
<p>The free version shows a banner ad at the bottom of the screen and, after game over, an optional rewarded video ad that gives 5 more lives. You choose whether to watch the video. Ads are served by Google AdMob. To show and measure ads and to prevent fraud, Google and its partners may collect and process:</p>
<ul>
<li>your advertising ID and other device identifiers;</li>
<li>your IP address, which gives an approximate location;</li>
<li>device and app information such as the device model, Android version and app version;</li>
<li>how you interact with ads (for example impressions, taps and video views);</li>
<li>diagnostic information about how the ad library performs.</li>
</ul>
<p>This data goes to Google and is only sent when ads are shown. We do not receive it ourselves; we see only summary reports in our AdMob account. How Google uses data: <a href="https://policies.google.com/technologies/partner-sites">policies.google.com/technologies/partner-sites</a> and <a href="https://policies.google.com/privacy">policies.google.com/privacy</a>.</p>

<h3>Your consent choice</h3>
<p>In the EEA, the UK and Switzerland, the app shows Google's consent form (the User Messaging Platform) and does not request ads until you have made your choice. You can change or withdraw your choice at any time in the app under Privacy options. You can also reset your advertising ID or turn off ad personalisation in your Android settings (Settings, Privacy, Ads; the exact path depends on your device).</p>

<h3>Purchases</h3>
<p>The Remove ads purchase is processed by Google Play. We never see your payment details. Google Play tells the app only whether your Google account owns the purchase, so the app can stop showing ads.</p>

<h2>4. AI transparency</h2>
<p>The app itself runs no AI and sends no data to any AI service. The key art and trailer images used on this website and in the store listing are AI-generated and are labelled as such.</p>

<h2>5. Permissions</h2>
<table class="perm">
<tr><th>Permission</th><th>What it is used for</th></tr>
<tr><td>INTERNET</td><td>Loading ads, handling purchases through Google Play, and the app's own internal game view (loopback address only).</td></tr>
<tr><td>AD_ID (advertising ID)</td><td>Lets Google AdMob read your advertising ID to serve and measure ads. You can reset or delete it in your Android settings.</td></tr>
</table>
<p>The ad and purchase libraries and the keep-screen-on feature add a few ordinary Android permissions of their own (for example network state, purchase billing and keep awake). The app does not ask for access to your files, contacts, camera, microphone or precise location.</p>

<h2>6. Children</h2>
<p>CyberManiac is not directed at children under 13 and we do not knowingly collect data from them. The game is meant for players aged 13 and over. If you are a parent or guardian and think a child has used the app, contact us and we will help.</p>

<h2>7. Your rights and deleting data</h2>
<p>We hold no personal data about you on any server of ours. Uninstalling the app or clearing its storage removes the data stored on your device; step-by-step instructions are on the <a href="delete-data.html">delete your data</a> page. Under the GDPR you may ask us about access, correction or deletion at <a href="mailto:{mail}">{mail}</a>. For data held by Google, such as advertising data, use your Google account and Android settings. You also have the right to complain to your data protection authority; in the Netherlands this is the Autoriteit Persoonsgegevens.</p>

<h2>8. Website visits</h2>
<p>This website counts page views with a cookie-free script that stores nothing on your device and sends only the page address, the referring website and the country (derived from your network address, which is not kept). It is switched off if your browser sends Do Not Track.</p>

<h2>9. Changes</h2>
<p>We update this page when the app changes what it does with data. The date at the top shows the latest version. This is the first version of this policy, so there are no earlier versions.</p>

<h2>Contact</h2>
<p>Kalmarium Services B.V., the Netherlands - <a href="mailto:{mail}">{mail}</a></p>
""".format(mail=EMAIL)

DELETE = """
<p>CyberManiac has no account and no server of ours, so almost everything it stores is on your own device. This page explains how to delete each part and how to ask us about anything we might hold.</p>

<h2>1. Nothing is stored on our servers</h2>
<p>We do not run a server for the game and we do not keep your game data. There is nothing for us to delete on our side, but the steps below remove everything the app keeps on your device.</p>

<h2>2. Data on your device</h2>
<p>Your game progress and settings are stored only on your phone or tablet. To delete them, either:</p>
<ul>
<li>open Android Settings, then Apps, then CyberManiac, then Storage, and choose Clear storage (on some devices it is called Clear data); or</li>
<li>uninstall the app, which also removes its data.</li>
</ul>
<p>Clearing storage resets your progress: you will start again at floor 1.</p>

<h2>3. Device backups</h2>
<p>If Android's device backup is switched on for your Google account, a copy of app data may be included in that backup. That backup belongs to your Google account, not to us. You can manage or delete it in your Google account or in your device's backup settings.</p>

<h2>4. Advertising data (Google AdMob)</h2>
<p>The free version shows ads from Google AdMob, which may use your advertising ID. This data is held by Google, not by us. You can reset or delete your advertising ID or turn off ad personalisation in your Android settings (Settings, Privacy, Ads; the path depends on your device), and you can change your consent choice in the app under Privacy options. The Remove ads purchase stops the app from showing ads.</p>

<h2>5. Purchases</h2>
<p>Purchases are handled by Google Play. Your purchase record is kept by Google under your Google account. For refunds and purchase history use Google Play.</p>

<h2>6. Ask us</h2>
<p>If you believe we hold any personal data about you, email <a href="mailto:{mail}?subject=CyberManiac%20data%20deletion%20request">{mail}</a> with the subject "CyberManiac data deletion request". We will answer within 30 days. In practice we hold no personal data ourselves, so we will tell you which of the steps above applies to you.</p>

<p><a href="privacy-policy.html">Read the full privacy policy</a></p>
""".format(mail=EMAIL)


def page_404():
    h = head("Page not found - CyberManiac", "This page does not exist. Go back to the CyberManiac home page.", "/404.html",
             root_prefix="/", with_og=False, noindex=True)
    h = h.replace('<meta name="theme-color"', '<meta name="theme-color"')
    return (h + '\n<body>\n<main id="main" class="doc">\n<h1>Page not found</h1>\n'
            '<p class="lead">This page does not exist. The floor you are looking for may have been sealed.</p>\n'
            '<p><a class="btn" href="/">Back to CyberManiac</a></p>\n</main>\n</body>\n</html>\n')


def sitemap():
    urls = ["/", "/privacy-policy.html", "/delete-data.html"]
    out = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        out.append("  <url>\n    <loc>%s%s</loc>\n    <lastmod>%s</lastmod>\n  </url>" % (SITE, u, TODAY))
    out.append("</urlset>")
    return "\n".join(out) + "\n"


def write(name, text):
    with open(os.path.join(HERE, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote", name, len(text), "chars")


if __name__ == "__main__":
    write("index.html", index_html())
    write("privacy-policy.html", doc_page(
        "Privacy Policy - CyberManiac",
        "Privacy policy for the CyberManiac Android game by Kalmarium Services: local storage, Google AdMob ads, consent choices, purchases, children and contact.",
        "/privacy-policy.html", "CyberManiac - Privacy Policy",
        "Last updated: 2026-11-28. Applies to CyberManiac for Android.", PRIVACY))
    write("delete-data.html", doc_page(
        "Delete your data - CyberManiac",
        "How to delete your CyberManiac data: nothing is stored on our servers, how to clear the data on your device, and how to reach us.",
        "/delete-data.html", "Delete your data",
        "Last updated: 2026-11-28.", DELETE))
    write("404.html", page_404())
    write("sitemap.xml", sitemap())
