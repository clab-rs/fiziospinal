# Generiše statične blog stranice: python -I landing/blog/_build.py
# Tekst izmenite ovde i ponovo pokrenite; ne menjajte generisane .html ručno.
import json
from html import escape
from pathlib import Path

OUT = Path(__file__).parent
MONTHS = ['januar', 'februar', 'mart', 'april', 'maj', 'jun', 'jul', 'avgust', 'septembar', 'oktobar', 'novembar', 'decembar']

POSTS = [
  dict(slug='rehabilitacija-posle-povreda', date='2026-05-11', img='rehab.jpg', alt='Fizioterapeut FizioSpinal tokom terapije',
    title='Rehabilitacija posle povrede: kako se vratiti u formu bez komplikacija',
    excerpt='Pravilna i pravovremena rehabilitacija odlučuje koliko brzo i koliko potpuno ćete se oporaviti.',
    body='''
<p>Posle povrede većina ljudi čeka da bol prođe sam od sebe. Bol se često i povuče, ali snaga i pokretljivost se ne vrate same. Zato je pravilna i pravovremena rehabilitacija ključna za potpun oporavak.</p>
<h2>Šta je cilj rehabilitacije</h2>
<ul>
<li>da povratite snagu, pokretljivost i funkcionalnost povređenog dela tela,</li>
<li>da smanjite bol,</li>
<li>da sprečite komplikacije i ponovnu povredu.</li>
</ul>
<h2>Kako izgleda program kod nas</h2>
<p>Svaki program počinje pregledom, a plan zavisi od vrste povrede i od toga čemu želite da se vratite: poslu, treningu ili svakodnevnim aktivnostima bez bola. U program kombinujemo:</p>
<ul>
<li>fizikalnu terapiju i vežbe snage,</li>
<li>manualnu terapiju i masažu,</li>
<li>elektroterapiju i druge savremene metode, kao što su shockwave i Indiba TECAR.</li>
</ul>
<p>Sve procedure izvode fizioterapeuti sa iskustvom u oporavku posle povreda.</p>
<h2>Kada početi</h2>
<p>Što ranije, to bolje, u dogovoru sa vašim lekarom. Ako niste sigurni da li je za terapiju prerano, zakažite prvi pregled, pa ćemo zajedno proceniti stanje i dogovoriti sledeće korake.</p>
'''),
  dict(slug='shockwave-terapija', date='2026-05-06', img='shockwave.jpg', alt='Shockwave aparat tokom tretmana',
    title='Shockwave terapija: šta radi i kome pomaže',
    excerpt='Radijalni udarni talasi podstiču tkivo da se samo regeneriše. Evo šta možete da očekujete.',
    body='''
<p>Shockwave, odnosno terapija radijalnim udarnim talasima, je savremena i vrlo efikasna metoda lečenja povreda i bolova. Talasi se preko kože usmeravaju na bolno mesto i pokreću procese oporavka u samom tkivu.</p>
<h2>Kako deluje</h2>
<p>Udarni talasi stimulišu metabolizam i poboljšavaju cirkulaciju krvi. Oštećeno tkivo se zatim postepeno regeneriše i zaceljuje.</p>
<h2>Efekti terapije</h2>
<ul>
<li>smanjenje bola,</li>
<li>ubrzan metabolizam u tretiranom tkivu,</li>
<li>bolja cirkulacija i stvaranje novih krvnih sudova (neovaskularizacija),</li>
<li>smanjenje i uklanjanje kalcifikata,</li>
<li>manja napetost mišića i bolja pokretljivost,</li>
<li>pozitivan efekat na vezivno tkivo.</li>
</ul>
<h2>Da li je shockwave za vas</h2>
<p>Da li je shockwave pravi izbor zavisi od vrste i stadijuma problema, pa to procenjujemo na pregledu. Često ga kombinujemo sa vežbama i manualnom terapijom, da bi efekat trajao.</p>
'''),
  dict(slug='indiba-tecar-terapija', date='2026-04-25', img='indiba.jpg', alt='Indiba aparat u ambulanti FizioSpinal',
    title='Indiba TECAR: brži oporavak posle sportskih povreda',
    excerpt='Spoj manuelne terapije i Indiba tehnologije za regeneraciju tkiva, manje bola i upale.',
    body='''
<p>Imate sportsku povredu i želite da se što pre vratite treningu? Indiba TECAR terapija kombinuje manuelnu terapiju sa Indiba tehnologijom, pa terapeut radi rukama dok aparat deluje na tkivo u dubini.</p>
<h2>Šta postižemo</h2>
<ul>
<li>podstičemo prirodnu regeneraciju tkiva,</li>
<li>ubrzavamo oporavak,</li>
<li>smanjujemo bol i upalu.</li>
</ul>
<h2>Kod kojih stanja daje rezultate</h2>
<ul>
<li>traumatske i sportske povrede,</li>
<li>reumatske bolesti,</li>
<li>kao deo drugih fizioterapeutskih tretmana,</li>
<li>tretmani karlice i udruženih stanja.</li>
</ul>
<p>Pošto terapeut sve vreme prati reakciju tkiva, intenzitet i trajanje prilagođavamo svakom pacijentu i svakoj fazi oporavka.</p>
'''),
  dict(slug='interferentne-struje', date='2026-04-20', img='elektro.jpg', alt='Elektroterapija kolena interferentnim strujama',
    title='Interferentne struje: elektroterapija koja deluje u dubinu',
    excerpt='Zašto se kod kuka, kolena i dubljih struktura koriste baš Nemecove struje.',
    body='''
<p>Interferentne (Nemecove) struje su vrsta elektroterapije. Dve struje srednje frekvencije se preko četiri elektrode ukrštaju u tkivu, a na mestu ukrštanja nastaje nova, naizmenična struja.</p>
<h2>Zašto baš one</h2>
<p>Najveća prednost je dubinski efekat. Zato su pogodne i za dublje strukture, na primer zglob kuka, do kojih površinske metode teže dopiru.</p>
<h2>Kako deluju</h2>
<ul>
<li>smanjuju bol, otok i upalu,</li>
<li>ubrzavaju regeneraciju tkiva,</li>
<li>pospešuju zarastanje kostiju posle preloma.</li>
</ul>
<p>Tretman je prijatan: osećate blago trnjenje ili pulsiranje, a intenzitet podešavamo prema vašem osećaju.</p>
'''),
  dict(slug='ultrazvucna-dijagnostika', date='2026-04-19', img='terapeut.jpg', alt='Fizioterapeut tokom ultrazvučnog pregleda',
    title='Ultrazvučna dijagnostika: prvo vidimo, pa lečimo',
    excerpt='Muskuloskeletni ultrazvuk pokazuje gde je tačno problem i kako tkivo reaguje na terapiju.',
    body='''
<p>U ambulanti FizioSpinal koristimo muskuloskeletnu ultrazvučnu dijagnostiku. Ona nam pokazuje stanje mišića, tetiva i zglobova, pa terapiju ne planiramo naslepo.</p>
<h2>Zašto je važna</h2>
<ul>
<li><b>Precizno lociranje problema.</b> Vidimo tačno mesto i obim povrede.</li>
<li><b>Praćenje terapije.</b> Na kontrolama poredimo nalaz i vidimo kako tkivo reaguje.</li>
</ul>
<h2>Da li je pregled neprijatan</h2>
<p>Ne. Ultrazvuk je potpuno bezbedan, bezbolan i neinvazivan. Pregled traje kratko i obično je deo prvog dolaska, pre nego što dogovorimo plan terapije.</p>
'''),
  dict(slug='cupping-terapija', date='2026-04-15', img='cupping.jpg', alt='Cupping terapija na leđima',
    title='Cupping terapija: kako vakum pokreće oporavak tela',
    excerpt='Miofascijalna dekompresija oslobađa napetost i ubrzava oporavak posle treninga i povreda.',
    body='''
<p>Cupping, ili miofascijalna dekompresija, koristi vakum koji podiže kožu i tkivo ispod nje. Time se smanjuje pritisak na mišiće i fasciju, pa se lakše oslobađa napetost.</p>
<h2>Šta cupping postiže</h2>
<ul>
<li>poboljšava cirkulaciju i limfnu drenažu,</li>
<li>oslobađa napetost iz mišića i fascije,</li>
<li>ubrzava regeneraciju posle treninga ili povrede,</li>
<li>povećava pokretljivost i fleksibilnost,</li>
<li>smanjuje stres i osećaj ukočenosti.</li>
</ul>
<h2>Tragovi posle tretmana</h2>
<p>Posle tretmana na koži mogu da ostanu okrugli tragovi. Oni su posledica vakuma, nisu modrice od udarca i povlače se sami za nekoliko dana.</p>
'''),
]

def nice(d):
  y, m, dd = map(int, d.split('-')); return f'{dd}. {MONTHS[m - 1]} {y}.'

# shortcut: adresa demo sajta na GitHub Pages; pri objavi na pravi domen promeniti ovde i u index.html (canonical, og, JSON-LD)
SITE = 'https://clab-rs.github.io/fiziospinal/'
ORG = {'@type': 'Physiotherapy', '@id': SITE + '#klinika', 'name': 'FizioSpinal', 'url': SITE}

def ld(data):
  return '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', **data}, ensure_ascii=False) + '</script>'

def page(title, desc, body, root='../', path='', image='rehab.jpg', og_type='website', schema=''):
  url = SITE + path
  return f'''<!DOCTYPE html>
<html lang="sr-Latn">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#1A9DB1">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="FizioSpinal Kikinda">
<meta property="og:locale" content="sr_RS">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}img/{image}">
<meta name="twitter:card" content="summary_large_image">
{schema}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
<script>document.documentElement.dataset.theme=localStorage.theme||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light')</script>
<link rel="stylesheet" href="{root}site.css">
<link rel="icon" href="{root}img/favicon.png">
</head>
<body>
<header class="nav solid">
  <div class="wrap">
    <a class="mark" href="{root}"><img class="logo-l" src="{root}img/logo.png" alt="FizioSpinal" width="176" height="40"><img class="logo-d" src="{root}img/logo-dark.png" alt="FizioSpinal" width="176" height="40"></a>
    <nav>
      <a href="{root}#usluge">Usluge</a>
      <a href="{root}#tim">Tim</a>
      <a href="{root}#kontakt">Kontakt</a>
      <a href="{root}blog/">Blog</a>
      <button class="theme" type="button" aria-label="Promeni temu" onclick="const t=document.documentElement.dataset.theme==='dark'?'light':'dark';document.documentElement.dataset.theme=t;localStorage.theme=t"><svg class="moon" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg><svg class="sun" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button>
      <a class="btn" href="{root}#zakazi">Zakaži termin</a>
    </nav>
  </div>
</header>
<main>
{body}
</main>
<footer>
  <div class="wrap">
    <p class="big" aria-hidden="true">Fizio<span>Spinal</span></p>
    <div class="row"><span>Ambulanta za fizikalnu medicinu i rehabilitaciju · Oslobođenja 10, Kikinda</span><a href="https://www.instagram.com/fizio.spinal/">Instagram</a></div>
  </div>
</footer>
</body>
</html>
'''

def card(p, root='../'):
  return f'''  <a class="post-card" href="{root}blog/{p['slug']}.html">
    <div class="ph"><img src="{root}img/{p['img']}" alt="{escape(p['alt'])}" loading="lazy"></div>
    <time datetime="{p['date']}">{nice(p['date'])}</time>
    <h2>{escape(p['title'])}</h2>
    <p>{escape(p['excerpt'])}</p>
  </a>'''

posts = sorted(POSTS, key=lambda p: p['date'], reverse=True)

(OUT / 'index.html').write_text(page('Blog · FizioSpinal Kikinda',
  'Saveti o oporavku posle povreda i terapijama koje radimo: shockwave, Indiba TECAR, elektroterapija, cupping.',
  f'''<section class="page-hero"><div class="wrap">
  <h1>Blog.</h1>
  <p>Kratko i jasno o terapijama koje radimo i o tome šta možete da očekujete.</p>
</div></section>
<div class="wrap posts">
{chr(10).join(card(p) for p in posts)}
</div>''', path='blog/', schema=ld({'@type': 'Blog', 'name': 'FizioSpinal blog', 'url': SITE + 'blog/', 'publisher': ORG,
  'blogPost': [{'@type': 'BlogPosting', 'headline': p['title'], 'url': f"{SITE}blog/{p['slug']}.html", 'datePublished': p['date']} for p in posts]})), encoding='utf-8')

for p in posts:
  others = [o for o in posts if o is not p][:3]
  (OUT / f"{p['slug']}.html").write_text(page(f"{p['title']} · FizioSpinal", p['excerpt'], f'''<section class="page-hero"><div class="wrap">
  <a class="back" href="./">← Svi tekstovi</a>
  <h1 style="font-size:clamp(40px,5.6vw,92px);max-width:16em">{escape(p['title'])}</h1>
  <p><time datetime="{p['date']}">{nice(p['date'])}</time></p>
</div></section>
<div class="post-cover"><img src="../img/{p['img']}" alt="{escape(p['alt'])}"></div>
<div class="wrap"><article class="prose">{p['body']}</article>
<div class="post-cta"><b>Pregled i plan terapije u Kikindi.</b><a class="btn" href="../#zakazi">Zakaži termin</a></div></div>
<section class="more"><div class="wrap">
  <h2>Još tekstova.</h2>
  <div class="posts" style="padding-bottom:60px">
{chr(10).join(card(o) for o in others)}
  </div>
</div></section>''', path=f"blog/{p['slug']}.html", image=p['img'], og_type='article', schema=ld({'@graph': [
    {'@type': 'BlogPosting', 'headline': p['title'], 'description': p['excerpt'], 'image': SITE + 'img/' + p['img'],
     'datePublished': p['date'], 'dateModified': p['date'], 'inLanguage': 'sr-Latn', 'url': f"{SITE}blog/{p['slug']}.html",
     'mainEntityOfPage': f"{SITE}blog/{p['slug']}.html", 'author': ORG, 'publisher': {**ORG, 'logo': SITE + 'img/logo.png'}},
    {'@type': 'BreadcrumbList', 'itemListElement': [
      {'@type': 'ListItem', 'position': 1, 'name': 'Početna', 'item': SITE},
      {'@type': 'ListItem', 'position': 2, 'name': 'Blog', 'item': SITE + 'blog/'},
      {'@type': 'ListItem', 'position': 3, 'name': p['title']}]}]})), encoding='utf-8')

# sitemap i robots (robots.txt važi tek na korenu domena, na github.io podfolderu ga pretraživači ne čitaju)
urls = [(SITE, posts[0]['date']), (SITE + 'blog/', posts[0]['date'])] + [(f"{SITE}blog/{p['slug']}.html", p['date']) for p in posts]
(OUT.parent / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
  + ''.join(f'  <url><loc>{u}</loc><lastmod>{d}</lastmod></url>\n' for u, d in urls) + '</urlset>\n', encoding='utf-8')
(OUT.parent / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n', encoding='utf-8')

print('blog:', len(posts), 'tekstova')
