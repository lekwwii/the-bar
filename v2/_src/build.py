"""Generate both locales with Python 3.9+ and no third-party packages."""
from pathlib import Path
from urllib.parse import quote
from html import escape
from content import PAGES, EVENTS, WORK, SERVICES, DRINKS, FAQ

ROOT = Path(__file__).resolve().parents[1]
MAIL = 'thebar.event@gmail.com'
PHONE = '<a href="tel:+420775505805">+420 775 505 805</a>'
EMAIL = f'<a href="mailto:{MAIL}">{MAIL}</a>'
ARROW = '<svg class="arrow" aria-hidden="true" viewBox="0 0 24 24"><path d="M3 21 21 3M5 3h16v16"/></svg>'
DOWN = '<svg class="arrow" aria-hidden="true" viewBox="0 0 24 24"><path d="M12 1v21m-8-8 8 8 8-8"/></svg>'


def filename(key, en):
    return (PAGES[key][0] if en else key) + '.html'


def render(key, en):
    def tr(cs, english):
        return english if en else cs

    base = '../' if en else ''
    lang = tr('cs', 'en')
    other = tr('en', 'cs')
    alt = tr('en/', '../') + filename(key, not en)
    home = key == 'index'
    label, title, description = (pair[en] for pair in PAGES[key][1:])
    enquiry = tr('Poptat akci', 'Enquire')
    types = tr('Typy akcí', 'Events')
    work = tr('Naše realizace', 'Our work')

    def name(k):
        return PAGES[k][1][en]

    def href(k):
        return filename(k, en)

    def media(img):
        if img.startswith('media/'):
            return base + img
        return base + '../assets/images/SLUZBY/' + quote(img) + '.webp'

    def brand(version='Primary_Ivory'):
        return f'{base}brand/THE_BAR_{version}.svg'

    def link(k, text='', cls='', suffix=''):
        current = ' aria-current="page"' if k == key and not suffix else ''
        style = f' class="{cls}"' if cls else ''
        context = f'?event={key}' if k == 'poptavka' and key in EVENTS else ''
        return f'<a href="{href(k)}{suffix or context}"{style}{current}>{text or name(k)}</a>'

    def cta(text='', cls='btn'):
        return link('poptavka', (text or enquiry) + ARROW, cls)

    def eyebrow(text):
        return f'<p class="eyebrow">{text}</p>'

    def headline(text):
        first, last = text.split('|')
        return f'{first} <em>{last}</em>'

    def logo():
        return link('index', f'<img src="{brand()}" alt="THE BAR." width="15985" height="2673">', 'wordmark')

    def language():
        return f'<a class="lang" data-language href="{alt}" hreflang="{other}" lang="{other}" aria-label="{tr("English","Česky")}">{tr("EN","CZ")}</a>'

    def header():
        event_links = ''.join(link(k) for k in EVENTS)
        more = ''.join(link(k) for k in ('sluzby', 'menu', 'realizace'))
        nav = f'''<nav class="desktop" aria-label="{tr('Hlavní navigace','Main navigation')}">
        <details class="dropdown">
          <summary>{types}<span class="chevron"></span></summary>
          <div>{event_links}</div>
        </details>{more}
      </nav>'''
        mobile = ''.join(link(k, f'<span aria-hidden="true">0{i}</span>{name(k)}') for i,k in enumerate([*EVENTS,'sluzby','menu','realizace'], 1))
        return f'''<a href="#main" class="skip">{tr('Přeskočit na obsah','Skip to content')}</a>
  <header class="mast">
    <div class="bar">
      {logo()}
      {nav}
      <div class="actions">
        {language()}
        {cta(tr('Poptávka','Enquire'),'request')}
        <button type="button" class="opener" aria-controls="navigation" aria-haspopup="dialog" aria-expanded="false" aria-label="{tr('Otevřít menu','Open menu')}" hidden><span></span><span></span></button>
        <noscript><a href="#links">Menu</a></noscript>
      </div>
    </div>
  </header>
  <dialog id="navigation" aria-label="Menu">
    <div class="bar">{logo()}<div class="actions">{language()}
      <form method="dialog"><button class="closer" aria-label="{tr('Zavřít menu','Close menu')}" autofocus><span></span><span></span></button></form>
    </div></div>
    <div class="inside">
      <nav aria-label="{tr('Mobilní navigace','Mobile navigation')}">{mobile}</nav>
      {cta()}
      <div class="contact">{PHONE}{EMAIL}</div>
    </div>
  </dialog>'''

    def hero():
        pause, play = tr('Pozastavit video','Pause video'), tr('Přehrát video','Play video')
        h1 = tr('Koktejlový <span>catering</span> <em>na míru</em>', 'Bespoke <span>cocktail</span> <em>catering</em>')
        return f'''<section class="hero">
      <div class="film" aria-hidden="true">
        <picture>
          <source media="(orientation: portrait)" srcset="{base}media/tall.webp">
          <img src="{base}media/wide.webp" alt="" fetchpriority="high">
        </picture>
        <video playsinline muted loop preload="none" data-base="{base}../assets/video/"></video>
      </div>
      <div class="intro">
        {eyebrow(tr("Praha a celá ČR","Prague &amp; across Czechia"))}
        <h1>{h1}</h1>
        <div class="choices">{cta()}{link('realizace', work, 'underline')}</div>
      </div>
      <div class="film-controls">
        <a class="explore" href="#events">{DOWN}{tr("Objevit nabídku","Explore")}</a>
        <button class="player" aria-label="{play}" data-play="{play}" data-pause="{pause}" hidden>
          <svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="22"/><path class="play" d="M20 16 32 24 20 32Z"/><path class="pause" d="M20 17v14m8-14v14"/></svg>
        </button>
      </div>
    </section>'''

    def partners():
        logos = [('HM-LOGO.png','H&amp;M'), ('LOGO WARNER.svg','Warner Bros. Discovery'), ('APTOS LOGO.svg','Aptos'), ('ZO SKIN LOGO.webp','ZO Skin Health')]
        images = ''.join(f'<img src="{base}../assets/images/{quote(file)}" alt="{client}">' for file,client in logos)
        return f'''<section class="clients" aria-label="{tr('Klienti','Clients')}">
      <p class="micro">{tr("Důvěřují nám","Trusted by")}</p><div>{images}</div>
    </section>'''

    def occasions():
        rows, photos = [], []
        for i,(k,(image,_,_)) in enumerate(EVENTS.items(),1):
            rows.append(link(k, f'<span class="number">0{i}</span>{name(k)}{ARROW}', 'event-link'))
            photos.append(f'<img class="{"selected" if i==1 else ""}" src="{media(image)}" alt="" loading="lazy">')
        return f'''<section id="events" class="wrap duo occasions">
      <div class="gallery">{''.join(photos)}</div>
      <div>{eyebrow(types)}
        <h2>{headline(tr('Jakou akci|plánujete?', 'What are you|planning?'))}</h2>
        <div class="event-links">{''.join(rows)}</div>
      </div>
    </section>'''

    def projects(front=False):
        rows = []
        for client,place,n,copy in WORK:
            where = f'{place} · {tr("Praha","Prague")} &nbsp; / &nbsp; {n} {tr("hostů","guests")}'
            rows.append(f'''<article>
          <p class="micro">{where}</p><h3>{client}</h3>
          <p class="lead">{copy[en]}</p>
        </article>''')
        top = f'<div class="section-top"><h2>{PAGES["realizace"][2][en]}</h2>{link("realizace",work+ARROW,"underline")}</div>' if front else ''
        if front:
            rows = [link('realizace',f'{client} {ARROW}', 'case-link', f'#event-{i}') for i,(client,*_) in enumerate(WORK)]
        else:
            rows = [row.replace('<article>',f'<article id="event-{i}">') for i,row in enumerate(rows)]
        return f'''<section class="wrap work">{top}
      <div class="cases">{''.join(rows)}</div>
    </section>'''

    def drinks(front=False):
        cards = []
        for item, file, flavours in (DRINKS[:3] if front else DRINKS):
            src = base + '../assets/images/foto%20web%20novy%202/' + quote(file) + '.webp'
            cards.append(f'''<figure>
          <img src="{src}" alt="" loading="lazy" decoding="async" width="2048" height="2048">
          <figcaption>{item}<small>{flavours[en]}</small></figcaption>
        </figure>''')
        top = f'<div class="section-top"><h2>{PAGES["menu"][2][en]}</h2>{link("menu",tr("Další koktejly","More cocktails")+ARROW,"underline")}</div>' if front else ''
        return f'''<section class="paper wrap collection">
      {top}<div class="drinks">{''.join(cards)}</div>
    </section>'''

    def services(ids):
        cards = []
        for code in ids:
            names, pic, copy = SERVICES[code]
            cards.append(f'''<article id="{code}">
          <img src="{media(pic)}" alt="" loading="lazy">
          <h3>{names[en]}</h3><p>{copy[en]}</p>
        </article>''')
        return f'''<section class="wrap services">
      <div class="section-top"><h2>{tr("Co pro vás zajistíme","What we provide")}</h2>
        {link("sluzby",tr("Všechny služby","All services")+ARROW,"underline") if key!="sluzby" else ""}</div>
      <div class="service-grid">{''.join(cards)}</div>
    </section>'''

    def questions():
        rows = ''.join(f'<details><summary>{q[en]}</summary><p>{a[en]}</p></details>' for q,a in FAQ)
        return f'''<section class="wrap duo faq">
      <div>{eyebrow(tr("Před akcí","Planning"))}<h2>{tr("Časté dotazy","Common questions")}</h2></div>
      <div>{rows}</div>
    </section>'''

    def request():
        options = ''.join(f'<option value="{k}">{name(k)}</option>' for k in EVENTS)
        return f'''<section class="wrap duo enquiry">
      <div>{eyebrow(tr("Nezávazná poptávka","Request a quote"))}
        <h1>{title}</h1><p class="lead">{description}</p>
        <div class="contact">{EMAIL}{PHONE}</div>
      </div>
      <form id="enquiry" hidden data-to="{MAIL}" data-subject="{tr('Poptávka','Event enquiry')}">
        <label>{tr('Typ akce','Event type')}
          <select name="event"><option value="">{tr('Jiná akce / zatím nevím','Other / undecided')}</option>{options}</select>
        </label>
        <div class="pair">
          <label>{tr("Datum","Date")}<input type="date" name="date"></label>
          <label>{tr("Počet hostů","Guests")}<input name="guests" type="number" min="1" step="1" inputmode="numeric" placeholder="80"></label>
        </div>
        <label>{tr("Místo konání","Venue or town")}<input type="text" name="venue" maxlength="100" placeholder="{tr("Praha","Prague")}"></label>
        <label>{tr("Co máte na mysli?","What do you have in mind?")}<textarea name="details" maxlength="500" rows="3" placeholder="{tr("Čas, oblíbené drinky, logo na koktejlu…","Timings, favourite drinks, your logo on a cocktail…")}"></textarea></label>
        <p class="note">{tr("Všechny údaje jsou volitelné. Zprávu zkontrolujete a odešlete až v e-mailové aplikaci.","All fields are optional. Review and send your message in your email app.")}</p>
        <button class="btn" type="submit">{tr("Otevřít e-mail","Open email app")}{ARROW}</button>
        <div class="manual" hidden><label>{tr("Pokud se e-mail neotevřel, zkopírujte text a napište nám na","If your email app didn’t open, copy the text and email us at")} {MAIL}
          <textarea readonly rows="5"></textarea></label></div>
      </form>
    </section>'''

    def interior():
        if key == 'poptavka':
            return request()
        if key in EVENTS:
            pic, heading, ids = EVENTS[key]
            return f'''<section class="wrap duo event-head">
      <div>
        {eyebrow(label)}
        <h1>{headline(heading[en])}</h1>
        <p class="lead">{description}</p>
        {cta()}
      </div>
      <img src="{media(pic)}" fetchpriority="high" alt="">
    </section>''' + services(ids) + (projects(True) if key in ('znacky','firmy') else questions())
        intro = f'''<section class="wrap page-head">{eyebrow("THE BAR. &nbsp; / &nbsp; "+label)}
      <h1>{title}</h1><p class="lead">{description}</p>
    </section>'''
        if key == 'sluzby':
            return intro + services(SERVICES) + questions()
        if key == 'menu':
            return intro + drinks() + services(('print','bubble','zero'))
        return intro + projects() + occasions()

    def footer():
        recap = ''
        if key != 'poptavka':
            summary = tr('Probereme vaši akci?', 'Let’s plan your event')
            recap = f'''<section class="closing paper">
      <img src="{brand('Symbol_MidnightSapphire')}" width="56" height="45" alt="">
      <h2>{summary}</h2>{cta()}
    </section>'''
        foot_links = ''.join(link(k) for k in ('sluzby','menu','realizace','poptavka'))
        return f'''{recap}
  <footer id="links">
    <div class="foot">
      {link('index',f'<img class="signature" src="{brand("Descriptor_Ivory")}" alt="THE BAR. Premium Cocktail Catering" width="15985" height="4381">')}
      <nav>{''.join(link(k) for k in EVENTS)}</nav>
      <nav>{foot_links}</nav>
      <div class="contact">{EMAIL}{PHONE}<a href="https://www.instagram.com/thebar.catering/">Instagram {ARROW}</a></div>
    </div>
    <div class="fine"><span>© THE BAR.</span>{language()}<a href="#top">{tr('Nahoru','Back to top')}{DOWN}</a></div>
  </footer>'''

    sections = (hero()+partners()+occasions()+projects(True)+drinks(True)+services(('bar','print','workshop'))+questions()) if home else interior()
    return f'''<!doctype html>
<html lang="{lang}" id="top">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex,nofollow">
  <meta name="theme-color" content="#08111E">
  <title>{escape(title)} | THE BAR.</title>
  <meta name="description" content="{escape(description)}">
  <link rel="alternate" hreflang="{other}" href="{alt}">
  <link rel="icon" type="image/svg+xml" href="{base}brand/favicon.svg">
  <link rel="apple-touch-icon" href="{base}brand/apple-touch-icon.png">
  <link rel="preload" href="{base}fonts/BodoniModa.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="{base}fonts/Jost.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="{base}style.css">
  <script defer src="{base}site.js"></script>
</head>
<body class="{'home' if home else 'inner'}">
  {header()}
  <main id="main">
    {sections}
  </main>
  {footer()}
</body>
</html>
'''


if __name__ == '__main__':
    for english in (False, True):
        directory = ROOT / ('en' if english else '')
        directory.mkdir(exist_ok=True)
        for slug in PAGES:
            (directory / filename(slug, english)).write_bytes(render(slug, english).encode('utf-8'))
