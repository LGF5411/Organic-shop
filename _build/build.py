#!/usr/bin/env python3
# Сборка концепта Organic Shop «Витрина десертов»: index.html, js/data.js, css/font.css, JSON-LD, og, inline-версия для чата.
# Запуск из корня проекта: python3 -I _build/build.py [--inline OUT.html]
import json, os, re, sys, html, base64
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import *
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LUCIDE = os.environ.get('LUCIDE', '/tmp/np/node_modules/lucide-static/icons')
IMG = json.load(open(os.path.join(ROOT, '_build', 'images.json')))
E = html.escape
P = {h: v for h, v in P.items() if f'{h}|jar' in IMG['img']}   # без фото — не показываем

def ico(name, cls='ico'):
    s = open(f'{LUCIDE}/{name}.svg').read()
    s = re.sub(r'<!--.*?-->', '', s, flags=re.S).strip(); s = re.sub(r'\s*\n\s*', ' ', s)
    s = re.sub(r'class="[^"]*"', f'class="{cls}" aria-hidden="true" focusable="false"', s, count=1)
    return s.replace('stroke-width="2"', 'stroke-width="1.6"').replace(' width="24" height="24"', '')

def eur(v): return '€%.2f' % v
def name(h): return P[h][0]
def short(h): return SHORT.get(h, P[h][0])
def pimg(h, kind='full', cls='', lazy=True, alt=None):
    f, w, hh = IMG['img'][f'{h}|{kind}']
    return f'<img class="{cls}" src="{f}" width="{w}" height="{hh}" alt="{E(alt if alt is not None else name(h))}"{" loading=\"lazy\"" if lazy else ""} decoding="async">'

TITLE = 'Body scrubs & body desserts, made in Tallinn | Organic Shop concept'
DESC = 'Sugar and salt body scrubs that smell like dessert: gingerbread, raspberry, coconut, salted caramel. Find a scrub for dry, rough or dull skin and build a 3-step shower ritual.'

def head():
    s0 = SLIDES[0]
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(TITLE)}</title>
<meta name="description" content="{E(DESC)}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="{s0['bg']}">
<meta property="og:type" content="website"><meta property="og:title" content="{E(TITLE)}"><meta property="og:description" content="{E(DESC)}">
<meta property="og:image" content="{BASE}img/og.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" as="image" href="{IMG['hero'][s0['key']]['layers'][0]['f']}" fetchpriority="high">
<link rel="stylesheet" href="css/font.css">
<link rel="stylesheet" href="css/style.css">
<script type="application/ld+json">{json.dumps(ld(), ensure_ascii=False)}</script>
</head>'''

def nav():
    links = [('#finder', 'Scrubs'), ('#menu', 'Menu'), ('#gifts', 'Gifts'), ('#guides', 'Guides'), ('#faq', 'FAQ')]
    lk = ''.join(f'<a href="{u}">{t}</a>' for u, t in links)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="nav" id="nav">
  <a class="nav__logo" href="#top" aria-label="Organic Shop concept, back to top"><span class="nav__mark" aria-hidden="true"></span>organic shop</a>
  <nav class="nav__links" aria-label="Main">{lk}</nav>
  <div class="nav__tools">
    <button class="nav__btn" type="button" data-open="search" aria-label="Search products">{ico('search', 'ico-n')}</button>
    <button class="nav__btn nav__bag" type="button" data-open="bag" aria-label="Bag, 0 items">{ico('shopping-bag', 'ico-n')}<b class="nav__count" data-count>0</b></button>
    <button class="nav__menu" type="button" data-open="menu" aria-expanded="false" aria-controls="m-menu"><span>Menu</span></button>
  </div>
</header>'''

def style_vars(s, pre):
    return ';'.join(f'--{pre}-{k}:{s[k]}' for k in ('bg', 'halo', 'ink', 'wd', 'deep'))

def comp(i, s):
    m = IMG['hero'][s['key']]; L = m['layers']; main = L[0]
    sh = f'left:{main["x"] + main["w"] * .14:.2f}%;width:{main["w"] * .72:.2f}%;top:{main["y"] + main["h"] * .955:.2f}%'
    out = [f'<div class="comp{" is-cur" if i == 0 else ""}" data-i="{i}"><i class="comp__shadow" style="{sh}"></i>']
    for n, l in enumerate(L):
        d = .35 if l['main'] else round(.9 + 1.6 * min(1, l['share'] * 6), 2)
        bob = '' if l['main'] else f';--bob:{3.2 + (n * 0.7) % 2.2:.1f}s;--bd:-{(n * 0.9) % 3:.1f}s'
        load = '' if i == 0 else ' loading="lazy"'
        out.append(f'<span class="pc{" pc--main" if l["main"] else ""}" style="left:{l["x"]}%;top:{l["y"]}%;width:{l["w"]}%;height:{l["h"]}%" data-cx="{l["cx"]}" data-cy="{l["cy"]}">'
                   f'<span class="pc__par" style="--d:{d}{bob}"><img class="pc__img" src="{l["f"]}" alt=""{load} decoding="async"{" fetchpriority=\"high\"" if i == 0 and l["main"] else ""}></span></span>')
    out.append('</div>'); return ''.join(out)

def bokeh(i, s):
    L = IMG['hero'][s['key']]['layers']; pcs = sorted([l for l in L if not l['main']], key=lambda l: -l['share'])
    if not pcs: return ''
    return f'<img class="bk{" is-cur" if i == 0 else ""}" data-i="{i}" src="{pcs[0]["f"]}" alt="" loading="lazy" decoding="async">'

def slide(i, s):
    h = s['hero']; facts = ''.join(f'<li>{ico(ic, "ico-s")}{E(t)}</li>' for ic, t in s['facts'])
    cur = ' is-cur' if i == 0 else ''
    hid = '' if i == 0 else ' aria-hidden="true" inert'
    return f'''<article class="slide{cur}" data-i="{i}" style="{style_vars(s, 's')}" aria-roledescription="slide" aria-label="{i + 1} of {len(SLIDES)}: {E(s['name'])}"{hid}>
  <p class="slide__eyebrow">{E(name(h))}</p>
  <p class="slide__title">{E(s['title'])}</p>
  <p class="slide__sub">{E(s['sub'])}</p>
  <ul class="slide__facts">{facts}</ul>
  <div class="slide__cta"><button class="btn" type="button" data-add="{h}">{ico('plus', 'ico-s')}Add to bag <span>· {eur(P[h][2])}</span></button><a class="lnk" href="{s['more'][1]}">{E(s['more'][0])}{ico('arrow-right', 'ico-s')}</a></div>
</article>'''

def rset(i, s):
    t, note, items = s['panel']; total = sum(P[h][2] for _, _, h in items)
    lis = ''.join(f'''<li><label class="item"><input type="checkbox" name="p" value="{h}" data-price="{P[h][2]}" checked><span class="item__tick" aria-hidden="true">{ico('check', 'ico-t')}</span>{pimg(h, 'jar', 'item__img', alt='')}<span class="item__txt"><span class="item__step">{ico(ic, 'ico-x')}{E(step)}</span><span class="item__row"><span class="item__name">{E(short(h))}</span><i class="item__dots" aria-hidden="true"></i><span class="item__price">{eur(P[h][2])}</span></span></span></label></li>''' for ic, step, h in items)
    hid = '' if i == 0 else ' aria-hidden="true" inert'
    return f'''<form class="set{" is-cur" if i == 0 else ""}" data-i="{i}" style="{style_vars(s, 's')}"{hid}>
  <div class="set__head"><p class="set__title">{E(t)}</p><p class="set__note">{E(note)}</p></div>
  <ul class="set__list">{lis}</ul>
  <button class="btn btn--deep set__add" type="submit">{ico('shopping-bag', 'ico-s')}Add {"trio" if len(items) == 3 and s['key'] == 'gingerbread' else "ritual"} · <b class="set__total">{eur(total)}</b></button>
</form>'''

def hero():
    s0 = SLIDES[0]; n = len(SLIDES)
    words = ''.join(f'<span class="hero__word{" is-cur" if i == 0 else ""}" data-i="{i}" style="--len:{len(s["word"])};--s-wd:{s["wd"]}">{s["word"]}</span>' for i, s in enumerate(SLIDES))
    tabs = ''.join(f'<button class="tab{" is-cur" if i == 0 else ""}" type="button" role="tab" id="tab-{i}" aria-selected="{"true" if i == 0 else "false"}" aria-controls="slides" tabindex="{0 if i == 0 else -1}" data-i="{i}"><span class="tab__n">{i + 1:02d}</span><span class="tab__name">{E(s["name"])}</span><i class="tab__bar" aria-hidden="true"></i></button>' for i, s in enumerate(SLIDES))
    t0, _, it0 = s0['panel']
    return f'''<section class="hero" id="top" style="{style_vars(s0, 'h')}" aria-roledescription="carousel" aria-label="Body desserts showcase">
  <div class="hero__bg" aria-hidden="true"></div>
  <svg class="hero__syrup" aria-hidden="true" focusable="false"><defs><radialGradient id="syrup-g" gradientUnits="userSpaceOnUse"><stop offset="0" class="sy-h"/><stop offset="1" class="sy-b"/></radialGradient></defs><path class="sy-shade"/><path class="sy-main" fill="url(#syrup-g)"/></svg>
  <div class="hero__words" aria-hidden="true">{words}</div>
  <div class="hero__stage" aria-hidden="true">{''.join(comp(i, s) for i, s in enumerate(SLIDES))}</div>
  <div class="hero__bokeh" aria-hidden="true">{''.join(bokeh(i, s) for i, s in enumerate(SLIDES))}</div>
  <div class="hero__copy">
    <h1 class="hero__h1">Body desserts<span> · natural scrubs made in Tallinn</span></h1>
    <div class="slides" id="slides" aria-live="off">{''.join(slide(i, s) for i, s in enumerate(SLIDES))}</div>
  </div>
  <aside class="ritual" id="ritual" aria-label="Make it a ritual">
    <button class="ritual__bar" type="button" aria-expanded="false" aria-controls="ritual-sets">{ico('sparkles', 'ico-s')}<span class="ritual__bar-t">{E(t0)}</span><span class="ritual__bar-n">{len(it0)} {'jars' if s0['key'] == 'gingerbread' else 'steps'}</span>{ico('chevron-down', 'ico-s ritual__chev')}</button>
    <div class="ritual__sets" id="ritual-sets">{''.join(rset(i, s) for i, s in enumerate(SLIDES))}</div>
  </aside>
  <div class="hero__nav">
    <div class="hero__tabs" role="tablist" aria-label="Choose a dessert" data-allow-overlap>{tabs}</div>
    <p class="hero__count" aria-hidden="true"><b data-cur>01</b> / {n:02d}</p>
    <div class="hero__arrows"><button class="arrow" type="button" data-dir="-1" aria-label="Previous dessert">{ico('arrow-left', 'ico-a')}</button><button class="arrow" type="button" data-dir="1" aria-label="Next dessert">{ico('arrow-right', 'ico-a')}</button></div>
  </div>
</section>'''

def proof():
    items = [('badge-check', 'COSMOS Natural', 'certified scrubs'), ('rabbit', 'Vegan formulas', 'and a cruelty-free maker'), ('map-pin', 'Made in Tallinn', 'Estonia, EU'), ('euro', 'From €4.90', 'for a 250 ml scrub')]
    li = ''.join(f'<li data-reveal data-delay="{n * 70}">{ico(ic)}<b>{E(a)}</b><span>{E(b)}</span></li>' for n, (ic, a, b) in enumerate(items))
    return f'<section class="proof" aria-label="Why Organic Shop"><ul>{li}</ul></section>'

def card(h):
    nm, typ, price, base, need, claim = P[h]
    bt = {'sugar': ('candy', 'Sugar'), 'salt': ('waves', 'Salt'), 'other': ('layers', 'Slime')}.get(base)
    b = f'<span>{ico(bt[0], "ico-x")}{bt[1]}</span>' if bt else ''
    return f'''<li class="card" data-need="{need}" data-base="{base}">
  <figure class="card__img">{pimg(h)}</figure>
  <h3 class="card__name">{E(nm)}</h3>
  <p class="card__meta"><span>{ico('sparkles', 'ico-x')}{E(claim)}</span>{b}</p>
  <p class="card__buy"><b>{eur(price)}</b><button class="add" type="button" data-add="{h}" aria-label="Add {E(nm)} to bag">{ico('plus', 'ico-s')}Add</button></p>
</li>'''

def finder():
    needs = ''.join(f'<label class="opt"><input type="radio" name="need" value="{k}"{" checked" if k == "dry" else ""}>{ico(ic, "ico-s")}<span>{E(t)}</span></label>' for k, ic, t, _ in NEEDS)
    bases = ''.join(f'<label class="opt opt--b"><input type="radio" name="base" value="{k}"{" checked" if k == "any" else ""}>{ico(ic, "ico-s")}<span>{E(t)}</span></label>' for k, ic, t in BASES)
    scrubs = [h for h, v in P.items() if v[1] == 'scrub']
    why = {k: w for k, _, _, w in NEEDS}
    return f'''<section class="sec finder" id="finder" data-tone="mint" aria-labelledby="finder-h">
  <div class="sec__head" data-reveal>
    <h2 id="finder-h">Which scrub is yours?</h2>
    <p class="lead">Pick what your skin needs, then sugar or salt. We match by the claim on each label: hydrating, polishing, toning, firming.</p>
  </div>
  <form class="finder__q" data-reveal aria-label="Filter scrubs">
    <fieldset class="finder__needs"><legend>Your skin feels</legend><div class="opts">{needs}</div></fieldset>
    <fieldset class="finder__bases"><legend>Base</legend><div class="opts">{bases}</div></fieldset>
  </form>
  <p class="finder__why" data-why='{E(json.dumps(why))}' aria-live="polite">{ico('info', 'ico-s')}<span>{E(why['dry'])}</span> <b data-found></b></p>
  <ul class="finder__grid">{''.join(card(h) for h in scrubs)}</ul>
</section>'''

def cat(n, c):
    m = IMG['hero'][c['key']]; L = m['layers']; main = L[0]
    sh = f'left:{main["x"] + main["w"] * .14:.2f}%;width:{main["w"] * .72:.2f}%;top:{main["y"] + main["h"] * .955:.2f}%'
    pcs = [f'<i class="comp__shadow" style="{sh}"></i>']
    for k, l in enumerate(L):
        if l['main']: st = '--vx:0vmin;--vy:16vmin;--r:0deg;--s0:.86'
        else:
            d = (l['cx'] ** 2 + l['cy'] ** 2) ** .5 or 1
            st = f'--vx:{l["cx"] / d * 46:.1f}vmin;--vy:{l["cy"] / d * 46 - 8:.1f}vmin;--r:{(1 if k % 2 else -1) * (26 + k * 9)}deg;--s0:.5'
        pcs.append(f'<span class="cp" style="left:{l["x"]}%;top:{l["y"]}%;width:{l["w"]}%;height:{l["h"]}%;{st}"><img src="{l["f"]}" alt="" loading="lazy" decoding="async"></span>')
    picks = ''.join(f'''<li>{pimg(h, 'jar', 'pick__img', alt='')}<span class="pick__name">{E(short(h))}</span><i class="item__dots" aria-hidden="true"></i><b>{eur(P[h][2])}</b><button class="add" type="button" data-add="{h}" aria-label="Add {E(name(h))} to bag">{ico('plus', 'ico-s')}Add</button></li>''' for h in c['picks'])
    more = f'<a class="lnk" href="{c["more"][1]}">{E(c["more"][0])}{ico("arrow-right", "ico-s")}</a>' if c['more'] else ''
    return f'''<article class="cat" style="--c-bg:{c['bg']};--c-wd:{c['wd']};--c-ink:{c['ink']};--c-deep:{c['deep']};z-index:{n + 1}">
  <div class="cat__in">
    <span class="cat__word" aria-hidden="true" data-allow-overlap style="--len:{len(c['word'])}">{c['word']}</span>
    <div class="cat__copy">
      <p class="cat__course">{ico(c['icon'], 'ico-s')}{E(c['course'])}</p>
      <h3 class="cat__name">{E(c['name'])}</h3>
      <p class="cat__desc">{E(c['desc'])}</p>
      <ul class="cat__picks">{picks}</ul>
      {more}
    </div>
    <div class="cat__stage" aria-hidden="true">{''.join(pcs)}</div>
  </div>
</article>'''

def menu():
    return f'''<section class="cats" id="menu" aria-labelledby="menu-h">
  <div class="sec sec__head cats__intro" data-reveal><h2 id="menu-h">The dessert menu</h2><p class="lead">Every ritual has three courses: wash, scrub, melt. Scroll through the menu and take one from each.</p></div>
  <div class="cats__stack">{''.join(cat(n, c) for n, c in enumerate(CATS))}</div>
</section>'''

def guides():
    arts = ''.join(f'''<article class="guide" data-reveal data-delay="{n * 80}">{ico(ic)}<h3>{E(t)}</h3>{''.join(f'<p>{E(p)}</p>' for p in ps)}</article>''' for n, (ic, t, ps) in enumerate(GUIDES))
    return f'''<section class="sec guides" id="guides" data-tone="pink" aria-labelledby="guides-h">
  <div class="sec__head" data-reveal><h2 id="guides-h">Scrub school</h2><p class="lead">Short answers to the questions people actually search for: how often, sugar or salt, what comes after.</p></div>
  <div class="guides__grid">{arts}</div>
</section>'''

def gifts():
    li = ''.join(f'''<li class="gift" data-reveal data-delay="{n * 80}"><figure>{pimg(h)}</figure><h3>{E(name(h))}</h3><p>{E(d)}</p><p class="card__buy"><b>{eur(P[h][2])}</b><button class="add add--light" type="button" data-add="{h}" aria-label="Add {E(name(h))} to bag">{ico('plus', 'ico-s')}Add</button></p></li>''' for n, (h, d) in enumerate(GIFTS) if h in P)
    return f'''<section class="sec gifts" id="gifts" data-tone="red" aria-labelledby="gifts-h">
  <div class="sec__head" data-reveal><h2 id="gifts-h">Gifts for December</h2><p class="lead">Boxes that look good under the tree and smell even better in the shower. Or gift the Christmas trio from the top of the page.</p></div>
  <ul class="gifts__list">{li}</ul>
</section>'''

def about():
    li = ''.join(f'<li data-reveal data-delay="{n * 70}">{ico(ic)}<h3>{E(t)}</h3><p>{E(d)}</p></li>' for n, (ic, t, d) in enumerate(FACTS))
    return f'''<section class="sec about" id="about" data-tone="cream" aria-labelledby="about-h">
  <div class="about__lead" data-reveal><h2 id="about-h">Desserts you shouldn’t eat, made in Tallinn</h2>
  <p class="lead">Organic Shop makes body care that smells like a bakery counter: sugar and salt scrubs, whipped mousses, shower gels and mists, with organic extracts and oils on the ingredient list.</p></div>
  <ul class="about__facts">{li}</ul>
</section>'''

def faq():
    it = ''.join(f'<details{" open" if n == 0 else ""}><summary>{E(q)}{ico("plus", "ico-s faq__ic")}</summary><p>{E(a)}</p></details>' for n, (q, a) in enumerate(FAQ))
    return f'''<section class="sec faq" id="faq" data-tone="sky" aria-labelledby="faq-h">
  <div class="sec__head" data-reveal><h2 id="faq-h">Questions about scrubs</h2><p class="lead">The quick version. The guides above go a little deeper.</p></div>
  <div class="faq__list" data-reveal>{it}</div>
</section>'''

def club():
    return f'''<section class="sec club" data-tone="cream" aria-labelledby="club-h">
  <div data-reveal><h2 id="club-h">New flavours first</h2><p class="lead">Seasonal editions sell out. Get a note when the next one lands.</p></div>
  <form class="club__form" data-reveal novalidate><label for="club-mail">Email</label><div class="club__row"><input id="club-mail" type="email" name="email" placeholder="you@example.com" autocomplete="email" required><button class="btn btn--deep" type="submit">Notify me</button></div><p class="club__msg" role="status">{ico('info', 'ico-x')}Concept: nothing is sent or stored.</p></form>
</section>'''

def footer():
    return f'''<footer class="foot" data-tone="night">
  <div class="foot__cols">
    <div><h3>Shop</h3><a href="#finder">Body scrubs</a><a href="#top">Rituals</a><a href="#menu">Dessert menu</a><a href="#gifts">Gift sets</a></div>
    <div><h3>Help</h3><a href="#guides">Scrub school</a><a href="#faq">FAQ</a><a href="#about">Made in Tallinn</a></div>
    <div class="foot__note"><h3>About this page</h3><p>An unofficial design concept by Andrii, not the Organic Shop store. Checkout is off and forms send nothing. Product photos and names belong to Organic Shop; prices are taken from a catalogue copy and may differ.</p>
      <button class="lnk lnk--light" type="button" data-motion>{ico('sparkles', 'ico-s')}<span>Reduce motion</span></button></div>
  </div>
  <p class="foot__word" aria-hidden="true">organic shop</p>
</footer>'''

def overlays():
    return f'''<div class="toast" role="status" aria-live="polite" hidden></div>
<div class="scrim" hidden></div>
<aside class="drawer" id="bag" aria-label="Bag" aria-modal="true" role="dialog" hidden>
  <div class="drawer__head"><h2>Your bag</h2><button class="x" type="button" data-close aria-label="Close bag">{ico('x', 'ico-a')}</button></div>
  <ul class="drawer__list"></ul>
  <p class="drawer__empty">{ico('shopping-bag')}Your bag is empty. Start with a ritual from the showcase.</p>
  <div class="drawer__foot"><p class="drawer__sum"><span>Subtotal</span><b data-sum>€0.00</b></p><button class="btn btn--deep" type="button" disabled>Checkout is off in this concept</button></div>
</aside>
<div class="search" id="search" role="dialog" aria-modal="true" aria-label="Search" hidden>
  <div class="search__box">{ico('search', 'ico-a')}<input type="search" placeholder="Search: raspberry, salt, mist…" aria-label="Search products" autocomplete="off"><button class="x" type="button" data-close aria-label="Close search">{ico('x', 'ico-a')}</button></div>
  <ul class="search__list" aria-live="polite"></ul>
</div>
<nav class="mmenu" id="m-menu" aria-label="Menu" hidden>
  <a href="#finder">Find your scrub</a><a href="#top">Rituals</a><a href="#menu">Dessert menu</a><a href="#gifts">Gifts</a><a href="#guides">Scrub school</a><a href="#faq">FAQ</a>
</nav>'''

def ld():
    items = []
    for n, s in enumerate(SLIDES):
        h = s['hero']; nm, typ, price = P[h][:3]
        items.append({'@type': 'ListItem', 'position': n + 1, 'item': {'@type': 'Product', 'name': nm, 'brand': {'@type': 'Brand', 'name': 'Organic Shop'},
            'image': BASE + IMG['img'][f'{h}|full'][0], 'description': s['sub'],
            'offers': {'@type': 'Offer', 'price': f'{price:.2f}', 'priceCurrency': 'EUR', 'availability': 'https://schema.org/InStock'}}})
    return {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebSite', 'name': 'Organic Shop (concept)', 'url': BASE},
        {'@type': 'Organization', 'name': 'Organic Shop', 'url': 'https://organic-shop.com/', 'description': 'Natural body care made in Tallinn, Estonia.'},
        {'@type': 'ItemList', 'name': 'Body desserts showcase', 'itemListElement': items},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]}]}

def data_js():
    slides = []
    for s in SLIDES:
        slides.append(dict(key=s['key'], bg=s['bg'], halo=s['halo'], ink=s['ink'], wd=s['wd'], deep=s['deep'], panel=s['panel'][0], steps=len(s['panel'][2]), unit='jars' if s['key'] == 'gingerbread' else 'steps'))
    prods = {h: dict(n=short(h), t=v[1], p=v[2], c=v[5], i=IMG['img'][f'{h}|jar'][0]) for h, v in P.items()}
    icons = {k: ico(k, 'ico-s') for k in ('plus', 'minus', 'x', 'trash-2', 'check')}
    return 'window.OS=' + json.dumps(dict(slides=slides, products=prods, icons=icons), ensure_ascii=False, separators=(',', ':')) + ';\n'

def page():
    return head() + f'''
<body data-page="home">
{nav()}
<div class="bgfx" aria-hidden="true"><i></i><i></i><i></i></div>
<main id="main">
{hero()}
{proof()}
{finder()}
{menu()}
{guides()}
{gifts()}
{about()}
{faq()}
{club()}
</main>
{footer()}
{overlays()}
<script src="js/data.js"></script>
<script src="js/motion-core.js"></script>
<script src="js/hero.js"></script>
<script src="js/site.js"></script>
</body>
</html>
'''

def extras():
    from PIL import Image, ImageDraw, ImageFilter
    import numpy as np
    s = SLIDES[0]; W, H = 1200, 630
    bg = Image.new('RGB', (W, H), s['bg'])
    halo = Image.new('L', (W, H), 0); ImageDraw.Draw(halo).ellipse((560, -20, 1160, 660), fill=255); halo = halo.filter(ImageFilter.GaussianBlur(110))
    bg.paste(Image.new('RGB', (W, H), s['halo']), (0, 0), halo)
    m = IMG['hero'][s['key']]; side = 600
    for l in m['layers']:
        im = Image.open(os.path.join(ROOT, l['f'])).convert('RGBA'); w = round(l['w'] / 100 * side); h = round(l['h'] / 100 * side)
        im = im.resize((w, h), Image.LANCZOS); bg.paste(im, (560 + round(l['x'] / 100 * side), 15 + round(l['y'] / 100 * side)), im)
    bg.save(os.path.join(ROOT, 'img', 'og.jpg'), quality=86)
    rng = np.random.default_rng(5); n = (rng.random((160, 160)) * 255).astype('uint8')
    Image.fromarray(np.stack([n, n, n, np.full_like(n, 255)], -1), 'RGBA').save(os.path.join(ROOT, 'img', 'grain.webp'), 'WEBP', quality=60)
    open(os.path.join(ROOT, 'favicon.svg'), 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="9" fill="#B93A2F"/><circle cx="16" cy="16" r="8.5" fill="none" stroke="#FFF3E6" stroke-width="3"/><circle cx="21.5" cy="10.5" r="2.6" fill="#F2A3B7"/></svg>')
    open(os.path.join(ROOT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
    open(os.path.join(ROOT, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{BASE}</loc></url></urlset>\n')

def font_css():
    def b(f): return base64.b64encode(open(os.path.join(ROOT, 'fonts', f), 'rb').read()).decode()
    return ('/* сгенерировано _build/build.py: шрифты встроены, чтобы работали и при открытии файла напрямую */\n'
            '@font-face{font-family:"Fraunces";src:url(data:font/woff2;base64,' + b('fraunces.woff2') + ') format("woff2");font-weight:100 900;font-display:swap}\n'
            '@font-face{font-family:"Figtree";src:url(data:font/woff2;base64,' + b('figtree.woff2') + ') format("woff2");font-weight:300 900;font-display:swap}\n')

def inline(page_name, out):
    src = open(os.path.join(ROOT, page_name)).read()
    def uri(rel):
        ext = rel.rsplit('.', 1)[1]; mime = {'webp': 'image/webp', 'jpg': 'image/jpeg', 'svg': 'image/svg+xml'}[ext]
        return f'data:{mime};base64,' + base64.b64encode(open(os.path.join(ROOT, rel), 'rb').read()).decode()
    css = open(os.path.join(ROOT, 'css/style.css')).read()
    css = re.sub(r'url\((?:\.\./)?(img/[^)]+)\)', lambda m: f'url({uri(m.group(1))})', css)
    src = re.sub(r'<link rel="preload"[^>]*>\n?', '', src)
    src = src.replace('<link rel="stylesheet" href="css/font.css">', '<style>' + open(os.path.join(ROOT, 'css/font.css')).read() + '</style>')
    src = src.replace('<link rel="stylesheet" href="css/style.css">', '<style>' + css + '</style>')
    def js(m):
        code = open(os.path.join(ROOT, 'js', m.group(1) + '.js')).read()
        if m.group(1) == 'data': code = re.sub(r'"(img/[^"]+\.webp)"', lambda mm: '"' + uri(mm.group(1)) + '"', code)
        return '<script>' + code.replace('</script', '<\\/script') + '</script>'
    src = re.sub(r'<script src="js/([\w-]+)\.js"></script>', js, src)
    src = re.sub(r'(src|href|data-img)="((?:img/[^"]+\.(?:webp|jpg))|favicon\.svg)"', lambda m: f'{m.group(1)}="{uri(m.group(2))}"', src)
    open(out, 'w').write(src); print('inline', out, round(len(src) / 1e6, 2), 'MB')

if __name__ == '__main__':
    open(os.path.join(ROOT, 'css', 'font.css'), 'w').write(font_css())
    open(os.path.join(ROOT, 'js', 'data.js'), 'w').write(data_js())
    open(os.path.join(ROOT, 'index.html'), 'w').write(page())
    extras()
    if '--inline' in sys.argv: inline('index.html', sys.argv[sys.argv.index('--inline') + 1])
    print('ok')
