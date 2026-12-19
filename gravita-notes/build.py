#!/usr/bin/env python3
"""One-off generator for the multi-page Gravita site. After this run the HTML
files in gravita-website/ are the source of truth and are edited by hand."""
from html import escape
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from legal_texts import AVISO, PRIVACIDAD

SITE = Path(__file__).resolve().parent.parent / "gravita-website"
COMPANY = "Gravita Empresarial, S.L."
EMAIL = "artjoms.grivkovs@gravita.fund"
DOMAIN = "gravita.fund"
LANGS = ["en", "es", "ca"]
LANG_NAMES = {"en": "English", "es": "Español", "ca": "Català"}
# Page order: file name, key. The same file names are used in every language.
PAGES = [("values.html", "values"), ("criteria.html", "criteria"), ("track-record.html", "track"), ("contact.html", "contact")]

T = {
 "en": dict(
  description="Gravita Empresarial, S.L. is a family holding company that invests the family's own funds.",
  skip="Skip to content", nav_label="Main", lang_label="Language", home="Home", next="Next",
  nav=dict(values="Values", criteria="What we look for", track="Track record", contact="Contact"),
  lead="The holding company of our family.",
  hero="Gravita Empresarial holds our family's companies and assets and invests only the family's own funds. We do not manage money for others. We think in generations, so that what we build lasts.",
  explore="On this site",
  cards=dict(values="What matters to us and the rules that follow from it.",
             criteria="What we invest in, where, how much and for how long.",
             track="Companies the family owns and has invested in.",
             contact="Company email and legal details."),
  titles=dict(values="What we believe", criteria="What we look for", track="What we have done", contact="Contact"),
  intros=dict(values="Each value comes with a rule.",
              criteria="For entrepreneurs looking for an investor.",
              track="Areas the family has already invested in.",
              contact="For questions and proposals, write to us by email."),
  value_name="[Value {n}]", value_rule="[We do … / We don't …]",
  value1=("Rising companies", "We value companies that are on the rise, and we invest in them."),
  value2=("Lasting benefit", "We put money into what helps people for years, not just us."),
  value3=("Do no harm", "We never earn from other people's suffering, even if it pays."),
  value4=("Honesty", "We say what we do and do what we say."),
  value5=("Patience", "We give companies time to grow."),
  look=["What we invest in", "Where", "How much", "For how long", "Our role", "What we never invest in"],
  tbc="[to be confirmed]", track_item="[Area {n}]",
  look_answers=['Growing companies and projects of lasting benefit to people', 'All over the world', '€50,000 – €500,000', 'Long term, with no fixed exit date', 'Long-term partner to the founders', 'Anything that makes people suffer'],
  track_intro='Companies the family owns and has invested in.',
  email_label="Email", email_value="[Company email: to be provided]",
  f_office="Registered office", f_nif="Tax ID (NIF)", f_reg="Commercial Registry",
  rights="All rights reserved. No part of this website may be copied without our written permission.",
  updated="Last updated: 19 December 2026",
  aviso="Aviso legal (legal notice)", privacy="Política de privacidad (privacy policy)",
 ),
 "es": dict(
  description="Gravita Empresarial, S.L. es una sociedad holding familiar que invierte recursos propios de la familia.",
  skip="Saltar al contenido", nav_label="Principal", lang_label="Idioma", home="Inicio", next="Siguiente",
  nav=dict(values="Valores", criteria="Qué buscamos", track="Trayectoria", contact="Contacto"),
  lead="La sociedad holding de nuestra familia.",
  hero="Gravita Empresarial es titular de las empresas y el patrimonio de nuestra familia e invierte únicamente recursos propios de la familia. No gestionamos dinero de terceros. Pensamos en generaciones, para que lo que construimos perdure.",
  explore="En este sitio",
  cards=dict(values="Lo que nos importa y las reglas que se derivan de ello.",
             criteria="En qué invertimos, dónde, cuánto y durante cuánto tiempo.",
             track="Empresas que la familia posee y en las que ha invertido.",
             contact="Correo de la empresa y datos legales."),
  titles=dict(values="En qué creemos", criteria="Qué buscamos", track="Qué hemos hecho", contact="Contacto"),
  intros=dict(values="Cada valor va acompañado de una regla.",
              criteria="Para emprendedores que buscan un inversor.",
              track="Sectores en los que la familia ya ha invertido.",
              contact="Para consultas y propuestas, escríbanos por correo electrónico."),
  value_name="[Valor {n}]", value_rule="[Hacemos … / No hacemos …]",
  value1=("Empresas en crecimiento", "Valoramos las empresas que están en auge e invertimos en ellas."),
  value2=("Beneficio duradero", "Invertimos en lo que ayuda a las personas durante años, no solo a nosotros."),
  value3=("No hacer daño", "Nunca ganamos dinero con el sufrimiento de otros, aunque sea rentable."),
  value4=("Honestidad", "Decimos lo que hacemos y hacemos lo que decimos."),
  value5=("Paciencia", "Damos a las empresas tiempo para crecer."),
  look=["En qué invertimos", "Dónde", "Cuánto", "Durante cuánto tiempo", "Nuestro papel", "En qué no invertimos nunca"],
  tbc="[pendiente]", track_item="[Sector {n}]",
  look_answers=['Empresas en crecimiento y proyectos de beneficio duradero para las personas', 'En todo el mundo', '50.000 € – 500.000 €', 'A largo plazo, sin fecha fija de salida', 'Socio a largo plazo de los fundadores', 'Nada que haga sufrir a las personas'],
  track_intro='Empresas que la familia posee y en las que ha invertido.',
  email_label="Correo electrónico", email_value="[Correo de la empresa: pendiente]",
  f_office="Domicilio social", f_nif="NIF", f_reg="Registro Mercantil",
  rights="Todos los derechos reservados. Prohibida la reproducción total o parcial de este sitio web sin autorización escrita.",
  updated="Última actualización: 19 de diciembre de 2026",
  aviso="Aviso legal", privacy="Política de privacidad",
 ),
 "ca": dict(
  description="Gravita Empresarial, S.L. és una societat holding familiar que inverteix recursos propis de la família.",
  skip="Salta al contingut", nav_label="Principal", lang_label="Idioma", home="Inici", next="Següent",
  nav=dict(values="Valors", criteria="Què busquem", track="Trajectòria", contact="Contacte"),
  lead="La societat holding de la nostra família.",
  hero="Gravita Empresarial és titular de les empreses i el patrimoni de la nostra família i inverteix únicament recursos propis de la família. No gestionem diners de tercers. Pensem en generacions, perquè el que construïm perduri.",
  explore="En aquest lloc web",
  cards=dict(values="Allò que ens importa i les regles que se'n deriven.",
             criteria="En què invertim, on, quant i durant quant de temps.",
             track="Empreses que la família posseeix i en què ha invertit.",
             contact="Correu de l'empresa i dades legals."),
  titles=dict(values="En què creiem", criteria="Què busquem", track="Què hem fet", contact="Contacte"),
  intros=dict(values="Cada valor va acompanyat d'una regla.",
              criteria="Per a emprenedors que busquen un inversor.",
              track="Sectors en què la família ja ha invertit.",
              contact="Per a consultes i propostes, escriviu-nos per correu electrònic."),
  value_name="[Valor {n}]", value_rule="[Fem … / No fem …]",
  value1=("Empreses en creixement", "Valorem les empreses que estan en auge i hi invertim."),
  value2=("Benefici durador", "Invertim en allò que ajuda les persones durant anys, no només a nosaltres."),
  value3=("No fer mal", "Mai no guanyem diners amb el patiment dels altres, encara que sigui rendible."),
  value4=("Honestedat", "Diem el que fem i fem el que diem."),
  value5=("Paciència", "Donem a les empreses temps per créixer."),
  look=["En què invertim", "On", "Quant", "Durant quant de temps", "El nostre paper", "En què no invertim mai"],
  tbc="[pendent]", track_item="[Sector {n}]",
  look_answers=['Empreses en creixement i projectes de benefici durador per a les persones', 'Arreu del món', '50.000 € – 500.000 €', 'A llarg termini, sense data fixa de sortida', 'Soci a llarg termini dels fundadors', 'Res que faci patir les persones'],
  track_intro='Empreses que la família posseeix i en què ha invertit.',
  email_label="Correu electrònic", email_value="[Correu de l'empresa: pendent]",
  f_office="Domicili social", f_nif="NIF", f_reg="Registre Mercantil",
  rights="Tots els drets reservats. Queda prohibida la reproducció total o parcial d'aquest lloc web sense autorització escrita.",
  updated="Darrera actualització: 19 de desembre de 2026",
  aviso="Aviso legal (avís legal)", privacy="Política de privacidad (política de privadesa)",
 ),
 "ru": dict(
  description="Gravita Empresarial, S.L. — семейная холдинговая компания в Испании, которая инвестирует собственные средства семьи.",
  skip="Перейти к содержанию", nav_label="Основное меню", lang_label="Язык", home="Главная", next="Далее",
  nav=dict(values="Ценности", criteria="Что мы ищем", track="Что мы сделали", contact="Контакты"),
  lead="Семейная холдинговая компания в Испании.",
  hero="Gravita Empresarial владеет имуществом семьи и инвестирует только собственные средства семьи. Мы не управляем чужими деньгами. Мы планируем на годы вперёд и не гонимся за быстрым результатом.",
  explore="На этом сайте",
  cards=dict(values="Что для нас важно и какие правила из этого следуют.",
             criteria="Во что, где, сколько и на какой срок мы инвестируем.",
             track="Направления, в которые семья уже инвестировала.",
             contact="Почта компании и юридические данные."),
  titles=dict(values="Во что мы верим", criteria="Что мы ищем", track="Что мы уже сделали", contact="Контакты"),
  intros=dict(values="У каждой ценности есть правило, которому мы следуем.",
              criteria="Шесть коротких ответов для предпринимателей и компаний, которые ищут инвестора.",
              track="Направления, в которые семья уже инвестировала.",
              contact="С вопросами и предложениями пишите нам по электронной почте."),
  value_name="[Ценность {n}]", value_rule="[Делаем … / Не делаем …]",
  look=["Во что инвестируем", "Где", "Сколько", "На какой срок", "Наша роль", "Во что никогда не инвестируем"],
  tbc="[уточняется]", track_item="[Направление {n}]",
  email_label="Эл. почта", email_value="[Почта компании: уточняется]",
  f_office="Юридический адрес", f_nif="Налоговый номер (NIF)", f_reg="Торговый реестр (Registro Mercantil)",
  rights="Все права защищены. Копирование материалов сайта без письменного разрешения запрещено.",
  created="Сайт создан 7 декабря 2026 года.",
  aviso="Aviso legal (правовая информация)", privacy="Política de privacidad (политика конфиденциальности)",
 ),
 "lv": dict(
  description="Gravita Empresarial, S.L. ir ģimenes holdinga uzņēmums Spānijā, kas iegulda ģimenes pašu līdzekļus.",
  skip="Pāriet uz saturu", nav_label="Galvenā izvēlne", lang_label="Valoda", home="Sākums", next="Tālāk",
  nav=dict(values="Vērtības", criteria="Ko meklējam", track="Paveiktais", contact="Kontakti"),
  lead="Ģimenes holdinga uzņēmums Spānijā.",
  hero="Uzņēmumam Gravita Empresarial pieder ģimenes aktīvi, un tas iegulda tikai ģimenes pašu līdzekļus. Mēs nepārvaldām citu cilvēku naudu. Mēs plānojam gadiem uz priekšu, nevis tiecamies pēc ātriem rezultātiem.",
  explore="Šajā vietnē",
  cards=dict(values="Kas mums ir svarīgs un kādi noteikumi no tā izriet.",
             criteria="Kurās jomās, kur, cik un uz cik ilgu laiku mēs ieguldām.",
             track="Jomas, kurās ģimene jau ir ieguldījusi.",
             contact="Uzņēmuma e-pasts un juridiskā informācija."),
  titles=dict(values="Kam mēs ticam", criteria="Ko mēs meklējam", track="Ko mēs jau esam paveikuši", contact="Kontakti"),
  intros=dict(values="Katrai vērtībai ir noteikums, kuru mēs ievērojam.",
              criteria="Sešas īsas atbildes uzņēmējiem un uzņēmumiem, kas meklē investoru.",
              track="Jomas, kurās ģimene jau ir ieguldījusi.",
              contact="Ar jautājumiem un priekšlikumiem rakstiet mums e-pastu."),
  value_name="[Vērtība {n}]", value_rule="[Mēs darām … / Mēs nedarām …]",
  look=["Kurās jomās ieguldām", "Kur", "Cik", "Uz cik ilgu laiku", "Mūsu loma", "Kurās jomās mēs nekad neieguldām"],
  tbc="[tiks precizēts]", track_item="[Joma {n}]",
  email_label="E-pasts", email_value="[Uzņēmuma e-pasts: tiks precizēts]",
  f_office="Juridiskā adrese", f_nif="Nodokļu numurs (NIF)", f_reg="Komercreģistrs (Registro Mercantil)",
  rights="Visas tiesības aizsargātas. Šīs vietnes saturu aizliegts kopēt bez rakstiskas atļaujas.",
  created="Tīmekļa vietne izveidota 2026. gada 7. decembrī.",
  aviso="Aviso legal (juridiskā informācija)", privacy="Política de privacidad (privātuma politika)",
 ),
}

MARK = ('<svg class="mark" viewBox="0 0 32 32" aria-hidden="true">'
        '<circle cx="16" cy="16" r="13" fill="none" stroke="currentColor" stroke-width="2"/>'
        '<circle cx="16" cy="23" r="4" fill="currentColor"/></svg>')

# Gravita intro on the home page: the circle of the mark is drawn, the dot falls into
# place (gravity), the name appears, then the intro fades into the page.
INTRO = '''<div class="splash" aria-hidden="true">
  <div class="splash-inner">
    <svg class="splash-logo" viewBox="0 0 120 120">
      <circle class="splash-ring" cx="60" cy="60" r="48" pathLength="1"/>
      <circle class="splash-dot" cx="60" cy="86" r="15"/>
    </svg>
    <p class="splash-name">Gravita</p>
  </div>
</div>'''

# Skip the intro when the visitor comes from another page of this site. Stores nothing.
INTRO_SCRIPT = '<script>if (document.referrer.indexOf(location.origin + "/") === 0) document.documentElement.classList.add("no-splash");</script>'

ORBITS = '''<svg class="orbits" viewBox="0 0 400 400" aria-hidden="true">
        <g class="spin">
          <g fill="none" stroke-width="1.25">
            <ellipse class="o1" cx="200" cy="200" rx="170" ry="62" transform="rotate(-24 200 200)"/>
            <ellipse class="o2" cx="200" cy="200" rx="120" ry="160" transform="rotate(32 200 200)"/>
            <circle class="o3" cx="200" cy="200" r="96"/>
          </g>
          <circle class="moon" cx="355" cy="131" r="7"/>
          <circle class="moon2" cx="115" cy="336" r="5"/>
        </g>
        <circle class="core" cx="200" cy="200" r="30"/>
      </svg>'''


def e(s):
    return escape(s, quote=False)


def folder(lang):
    return "" if lang == "en" else f"{lang}/"


def langs_html(current, t, root, page, legal):
    items = []
    for code in LANGS:
        target = "index.html" if legal else page
        cur = ' aria-current="true"' if code == current and not legal else ""
        items.append(f'<li><a href="{root}{folder(code)}{target}" hreflang="{code}" lang="{code}" '
                     f'title="{LANG_NAMES[code]}"{cur}>{code.upper()}</a></li>')
    return f'<ul class="langs" aria-label="{escape(t["lang_label"])}">' + "".join(items) + "</ul>"


def head(lang, title, desc, root, extra=""):
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<!-- Test phase: remove this line when the site goes public. -->
<meta name="robots" content="noindex, nofollow">
<title>{e(title)}</title>
<meta name="description" content="{escape(desc)}">
<meta name="color-scheme" content="light dark">
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{root}apple-touch-icon.png">
<link rel="preload" href="{root}fonts/source-serif-4-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}style.css">{extra}
</head>'''


def header(lang, t, root, page, legal=False):
    links = []
    for fname, key in PAGES:
        cur = ' aria-current="page"' if fname == page else ""
        links.append(f'      <a href="{root}{folder(lang)}{fname}"{cur}>{e(t["nav"][key])}</a>')
    nav = f'\n    <nav class="nav" aria-label="{escape(t["nav_label"])}">\n' + "\n".join(links) + "\n    </nav>"
    return f'''<a class="skip" href="#main">{e(t["skip"])}</a>
<header class="site-header">
  <div class="wrap bar">
    <a class="brand" href="{root}{folder(lang)}index.html" aria-label="Gravita — {e(t["home"])}">{MARK}<span>GRAVITA</span></a>{nav}
    {langs_html(lang, t, root, page, legal)}
  </div>
</header>'''


def footer(t, root):
    return f'''<footer class="site-footer">
  <div class="wrap footer-grid">
    <div class="footer-main">
    <div class="footer-brand">{MARK}<span>{COMPANY}</span></div>
    <p class="footer-links"><a href="{root}aviso-legal.html">{e(t["aviso"])}</a> <a href="{root}politica-privacidad.html">{e(t["privacy"])}</a></p>
    </div>
    <!-- Legal details: replace each [ ... ] with the real data before launch (on every page). -->
    <dl class="legal-data">
      <div><dt>{e(t["f_office"])}</dt><dd>{e(t["tbc"])}</dd></div>
      <div><dt>{e(t["f_nif"])}</dt><dd>{e(t["tbc"])}</dd></div>
      <div><dt>{e(t["f_reg"])}</dt><dd>{e(t["tbc"])}</dd></div>
    </dl>
    <div class="footer-bottom">
    <p class="footer-legal">© 2026 {COMPANY}</p>
    <p class="footer-legal">{e(t["updated"])}</p>
    </div>
  </div>
</footer>'''


def page(lang, fname, title, body, body_class=""):
    t = T[lang]
    root = "" if lang == "en" else "../"
    full_title = COMPANY if fname == "index.html" else f"{title} · {COMPANY}"
    cls = f' class="{body_class}"' if body_class else ""
    is_home = fname == "index.html"
    extra = "\n" + INTRO_SCRIPT if is_home else ""
    intro = INTRO + "\n" if is_home else ""
    return f'''{head(lang, full_title, t["description"], root, extra)}
<body{cls}>
{intro}{header(lang, t, root, fname)}
<main id="main">
{body}
</main>
{footer(t, root)}
</body>
</html>
'''


# Line icons for the home cards (24px grid, stroke only).
CARD_ICONS = dict(
    values='<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',
    criteria='<circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4.2-4.2"/>',
    track='<path d="M3 20h18"/><path d="M5 16l5-5 4 3 6-7"/><path d="M15 7h5v5"/>',
    contact='<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 6.5l8.5 6.5 8.5-6.5"/>',
)


def page_head(t, key, comment):
    return f'''  <!-- {comment} -->
  <section class="page-head">
    <svg class="head-orbits" viewBox="0 0 400 400" aria-hidden="true">
      <ellipse cx="200" cy="200" rx="180" ry="70" transform="rotate(-24 200 200)"/>
      <ellipse cx="200" cy="200" rx="125" ry="170" transform="rotate(32 200 200)"/>
      <circle cx="200" cy="200" r="100"/>
      <circle class="head-core" cx="200" cy="200" r="22"/>
    </svg>
    <div class="wrap">
      <h1>{e(t["titles"][key])}</h1>
      <p class="intro">{e(t["intros"][key])}</p>
    </div>
  </section>'''


def pager(lang, t, key):
    keys = [k for _, k in PAGES]
    i = keys.index(key)
    if i + 1 < len(PAGES):
        fname, nkey = PAGES[i + 1]
        label, title = t["next"], t["nav"][nkey]
    else:
        fname, label, title = "index.html", t["next"], t["home"]
    return f'''  <nav class="pager" aria-label="{e(t["next"])}">
    <div class="wrap">
      <a href="{fname}"><span class="label">{e(label)}</span><span class="title">{e(title)} →</span></a>
    </div>
  </nav>'''


def home(lang):
    t = T[lang]
    cards = "\n".join(f'''        <li><a href="{fname}">
          <svg class="card-icon" viewBox="0 0 24 24" aria-hidden="true">{CARD_ICONS[key]}</svg>
          <h3>{e(t["nav"][key])}</h3>
          <p>{e(t["cards"][key])}</p>
          <span class="arrow" aria-hidden="true">→</span>
        </a></li>''' for fname, key in PAGES)
    body = f'''  <!-- 1. Who are you? -->
  <section class="hero">
    <div class="wrap hero-grid">
      <div class="hero-text">
        <p class="eyebrow">{COMPANY}</p>
        <h1>Gravita</h1>
        <p class="lead">{e(t["lead"])}</p>
        <p class="hero-body">{e(t["hero"])}</p>
      </div>
      {ORBITS}
    </div>
  </section>

  <section class="explore">
    <div class="wrap">
      <h2>{e(t["explore"])}</h2>
      <ul class="cards">
{cards}
      </ul>
    </div>
  </section>'''
    return page(lang, "index.html", COMPANY, body, "home")


def values(lang):
    t = T[lang]
    # Value 1 from Tim; values 2-3 from the owner's interview answers (13 December 2026)
    vals = [t["value1"], t["value2"], t["value3"], t["value4"], t["value5"]]
    items = "\n".join(f'''        <li>
          <h2>{e(name)}</h2>
          <p>{e(rule)}</p>
        </li>''' for name, rule in vals)
    body = page_head(t, "values", '2. What do you believe in? Values come from the family interviews: a name and a rule ("We do ..." or "We don\'t ..."). Three to five values.') + f'''
  <section class="content">
    <div class="wrap">
      <ul class="values">
{items}
      </ul>
    </div>
  </section>
{pager(lang, t, "values")}'''
    return page(lang, "values.html", t["titles"]["values"], body)


def criteria(lang):
    t = T[lang]
    items = "\n".join(f'        <div><dt>{e(label)}</dt><dd>{e(ans)}</dd></div>' for label, ans in zip(t["look"], t["look_answers"]))
    body = page_head(t, "criteria", "3. What are you looking for? Six short answers; facts come from the owner.") + f'''
  <section class="content">
    <div class="wrap">
      <dl class="facts">
{items}
      </dl>
    </div>
  </section>
{pager(lang, t, "criteria")}'''
    return page(lang, "criteria.html", t["titles"]["criteria"], body)


def track(lang):
    t = T[lang]
    # The family's companies. Add more <li> items as the owner names them (areas only, no amounts or addresses).
    items = '        <li><a href="https://colibrix.one">Colibrix</a></li>'
    t = dict(t, intros=dict(t["intros"], track=t["track_intro"]))
    body = page_head(t, "track", '4. What have you done? Areas only (e.g. "residential real estate in Spain"), no company names unless the owner allows it. No amounts or addresses.') + f'''
  <section class="content">
    <div class="wrap">
      <ul class="areas">
{items}
      </ul>
    </div>
  </section>
{pager(lang, t, "track")}'''
    return page(lang, "track-record.html", t["titles"]["track"], body)


def contact(lang):
    t = T[lang]
    body = page_head(t, "contact", "5. How do we contact you? Company email only (no personal email, no form).") + f'''
  <section class="content">
    <div class="wrap">
      <dl class="contact">
        <div><dt>{e(t["email_label"])}</dt><dd><a class="email" href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
        <div><dt>{e(t["f_office"])}</dt><dd>{e(t["tbc"])}</dd></div>
      </dl>
    </div>
  </section>
{pager(lang, t, "contact")}'''
    return page(lang, "contact.html", t["titles"]["contact"], body)


def legal_body(parts):
    out = []
    for kind, val in parts:
        if kind == "h":
            out.append(f"      <h2>{e(val)}</h2>")
        elif kind == "p":
            out.append(f"      <p>{e(val)}</p>")
        else:
            out.append("      <ul>\n" + "\n".join(f"        <li>{e(x)}</li>" for x in val) + "\n      </ul>")
    return "\n".join(out)


def legal(title, parts):
    t = T["es"]
    body = f'''  <section class="page-head legal">
    <div class="wrap narrow">
      <h1>{e(title)}</h1>
      <!-- Standard text (LSSI art. 10 / RGPD art. 13). Replace every [pendiente] with the company's data before launch. -->
      <div class="legal-text">
{legal_body(parts)}
      </div>
    </div>
  </section>'''
    return f'''{head("es", title + " · " + COMPANY, title + " de " + COMPANY + ".", "")}
<body>
{header("es", t, "", None, legal=True)}
<main id="main">
{body}
</main>
{footer(t, "")}
</body>
</html>
'''


for lang in LANGS:
    d = SITE / folder(lang)
    d.mkdir(exist_ok=True)
    for fname, fn in [("index.html", home), ("values.html", values), ("criteria.html", criteria),
                      ("track-record.html", track), ("contact.html", contact)]:
        (d / fname).write_text(fn(lang), encoding="utf-8")
(SITE / "aviso-legal.html").write_text(
    legal("Aviso legal", AVISO), encoding="utf-8")
(SITE / "politica-privacidad.html").write_text(
    legal("Política de privacidad", PRIVACIDAD), encoding="utf-8")
print("built", sum(1 for _ in SITE.rglob("*.html")), "pages")
