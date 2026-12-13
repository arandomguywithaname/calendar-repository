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
  description="Gravita Empresarial, S.L. is a family holding company in Spain that invests the family's own funds.",
  skip="Skip to content", nav_label="Main", lang_label="Language", home="Home", next="Next",
  nav=dict(values="Values", criteria="What we look for", track="Track record", contact="Contact"),
  lead="A family holding company based in Spain.",
  hero="Gravita Empresarial owns the family's assets and invests only the family's own funds. We do not manage money for others. We plan for years ahead, not for quick results.",
  explore="On this site",
  cards=dict(values="What matters to us and the rules that follow from it.",
             criteria="What we invest in, where, how much and for how long.",
             track="Areas the family has already invested in.",
             contact="Company email and legal details."),
  titles=dict(values="What we believe", criteria="What we look for", track="What we have done", contact="Contact"),
  intros=dict(values="Each value comes with a rule we follow.",
              criteria="Six short answers for entrepreneurs and companies looking for an investor.",
              track="Areas the family has already invested in.",
              contact="For questions and proposals, write to us by email."),
  value_name="[Value {n}]", value_rule="[We do … / We don't …]",
  value1=("Rising companies", "We value companies that are on the rise, and we invest in them."),
  value2=("Lasting benefit", "We put money into what helps people for years, not just us."),
  value3=("Do no harm", "We never earn from other people's suffering, even if it pays."),
  look=["What we invest in", "Where", "How much", "For how long", "Our role", "What we never invest in"],
  tbc="[to be confirmed]", track_item="[Area {n}]",
  email_label="Email", email_value="[Company email: to be provided]",
  f_office="Registered office", f_nif="Tax ID (NIF)", f_reg="Commercial Registry",
  rights="All rights reserved. No part of this website may be copied without our written permission.",
  created="Website created on 7 December 2026.",
  aviso="Aviso legal (legal notice)", privacy="Política de privacidad (privacy policy)",
 ),
 "es": dict(
  description="Gravita Empresarial, S.L. es una sociedad holding familiar en España que invierte recursos propios de la familia.",
  skip="Saltar al contenido", nav_label="Principal", lang_label="Idioma", home="Inicio", next="Siguiente",
  nav=dict(values="Valores", criteria="Qué buscamos", track="Trayectoria", contact="Contacto"),
  lead="Una sociedad holding familiar con sede en España.",
  hero="Gravita Empresarial es titular del patrimonio familiar e invierte únicamente recursos propios de la familia. No gestionamos dinero de terceros. Pensamos a largo plazo, no en resultados rápidos.",
  explore="En este sitio",
  cards=dict(values="Lo que nos importa y las reglas que se derivan de ello.",
             criteria="En qué invertimos, dónde, cuánto y durante cuánto tiempo.",
             track="Sectores en los que la familia ya ha invertido.",
             contact="Correo de la empresa y datos legales."),
  titles=dict(values="En qué creemos", criteria="Qué buscamos", track="Qué hemos hecho", contact="Contacto"),
  intros=dict(values="Cada valor va acompañado de una regla que seguimos.",
              criteria="Seis respuestas breves para emprendedores y empresas que buscan un inversor.",
              track="Sectores en los que la familia ya ha invertido.",
              contact="Para consultas y propuestas, escríbanos por correo electrónico."),
  value_name="[Valor {n}]", value_rule="[Hacemos … / No hacemos …]",
  value1=("Empresas en crecimiento", "Valoramos las empresas que están en auge e invertimos en ellas."),
  value2=("Beneficio duradero", "Invertimos en lo que ayuda a las personas durante años, no solo a nosotros."),
  value3=("No hacer daño", "Nunca ganamos dinero con el sufrimiento de otros, aunque sea rentable."),
  look=["En qué invertimos", "Dónde", "Cuánto", "Durante cuánto tiempo", "Nuestro papel", "En qué no invertimos nunca"],
  tbc="[pendiente]", track_item="[Sector {n}]",
  email_label="Correo electrónico", email_value="[Correo de la empresa: pendiente]",
  f_office="Domicilio social", f_nif="NIF", f_reg="Registro Mercantil",
  rights="Todos los derechos reservados. Prohibida la reproducción total o parcial de este sitio web sin autorización escrita.",
  created="Sitio web creado el 7 de diciembre de 2026.",
  aviso="Aviso legal", privacy="Política de privacidad",
 ),
 "ca": dict(
  description="Gravita Empresarial, S.L. és una societat holding familiar a Espanya que inverteix recursos propis de la família.",
  skip="Salta al contingut", nav_label="Principal", lang_label="Idioma", home="Inici", next="Següent",
  nav=dict(values="Valors", criteria="Què busquem", track="Trajectòria", contact="Contacte"),
  lead="Una societat holding familiar amb seu a Espanya.",
  hero="Gravita Empresarial és titular del patrimoni familiar i inverteix únicament recursos propis de la família. No gestionem diners de tercers. Pensem a llarg termini, no en resultats ràpids.",
  explore="En aquest lloc web",
  cards=dict(values="Allò que ens importa i les regles que se'n deriven.",
             criteria="En què invertim, on, quant i durant quant de temps.",
             track="Sectors en què la família ja ha invertit.",
             contact="Correu de l'empresa i dades legals."),
  titles=dict(values="En què creiem", criteria="Què busquem", track="Què hem fet", contact="Contacte"),
  intros=dict(values="Cada valor va acompanyat d'una regla que seguim.",
              criteria="Sis respostes breus per a emprenedors i empreses que busquen un inversor.",
              track="Sectors en què la família ja ha invertit.",
              contact="Per a consultes i propostes, escriviu-nos per correu electrònic."),
  value_name="[Valor {n}]", value_rule="[Fem … / No fem …]",
  value1=("Empreses en creixement", "Valorem les empreses que estan en auge i hi invertim."),
  value2=("Benefici durador", "Invertim en allò que ajuda les persones durant anys, no només a nosaltres."),
  value3=("No fer mal", "Mai no guanyem diners amb el patiment dels altres, encara que sigui rendible."),
  look=["En què invertim", "On", "Quant", "Durant quant de temps", "El nostre paper", "En què no invertim mai"],
  tbc="[pendent]", track_item="[Sector {n}]",
  email_label="Correu electrònic", email_value="[Correu de l'empresa: pendent]",
  f_office="Domicili social", f_nif="NIF", f_reg="Registre Mercantil",
  rights="Tots els drets reservats. Queda prohibida la reproducció total o parcial d'aquest lloc web sense autorització escrita.",
  created="Lloc web creat el 7 de desembre de 2026.",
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

# Colibrix intro on the home page (allowed by the owner): the Colibrix logo, a white
# hummingbird on a purple background, traced from the owner's logo image.
INTRO = '''<div class="splash" aria-hidden="true">
  <div class="splash-inner">
    <svg class="splash-logo" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 768 612" aria-hidden="true"><path fill="#fff" transform="translate(0,612) scale(0.1,-0.1)" d="M3234 5606 c-29 -21 -50 -82 -73 -211 -11 -60 -29 -153 -40 -205 -29 -137 -61 -536 -61 -758 0 -103 -10 -132 -43 -132 -43 0 -162 155 -248 322 -29 57 -74 127 -101 157 -59 65 -134 174 -173 251 -45 89 -134 230 -185 291 -27 32 -62 84 -79 116 -71 132 -127 184 -184 169 -45 -11 -57 -44 -67 -173 -38 -493 -18 -932 56 -1218 73 -282 82 -309 168 -480 60 -117 86 -181 86 -205 0 -22 -20 -75 -55 -145 -43 -85 -58 -130 -71 -200 -42 -246 0 -528 107 -710 23 -39 55 -97 71 -130 50 -98 152 -247 203 -295 93 -89 85 -118 -65 -229 -117 -88 -246 -168 -445 -281 -136 -76 -271 -163 -367 -237 -32 -24 -104 -64 -159 -88 -56 -24 -152 -78 -213 -119 -61 -40 -127 -82 -146 -91 -19 -10 -72 -40 -118 -67 -45 -27 -127 -67 -181 -88 -114 -45 -189 -81 -246 -120 -22 -15 -77 -46 -122 -69 -106 -53 -129 -93 -81 -139 48 -44 84 -46 707 -37 322 5 620 8 661 7 113 -3 543 26 730 48 320 39 387 49 624 89 266 46 285 50 406 92 46 17 134 40 195 53 164 35 401 113 475 156 36 21 94 50 130 66 36 15 112 58 170 94 58 37 146 88 195 115 111 59 205 128 315 232 47 44 117 100 155 125 65 42 130 107 257 259 26 31 70 74 98 95 29 21 97 91 152 154 116 132 138 152 233 210 38 23 90 58 115 77 157 120 516 242 911 308 85 14 201 41 259 59 58 19 152 41 210 51 153 24 225 60 184 90 -55 40 -156 54 -551 74 -153 9 -207 16 -335 46 -222 53 -245 61 -328 120 -41 29 -88 59 -105 68 -16 8 -69 47 -118 86 -48 39 -127 94 -175 122 -48 28 -105 64 -127 78 -22 15 -70 44 -106 64 -36 20 -89 52 -118 71 -151 102 -466 127 -706 56 -123 -36 -262 -101 -345 -161 -150 -108 -201 -127 -265 -96 -38 18 -58 57 -129 246 -25 68 -67 161 -92 208 -45 82 -201 458 -288 693 -24 63 -59 142 -79 175 -20 33 -49 96 -65 140 -38 103 -96 245 -127 305 -13 26 -43 103 -65 171 -48 143 -79 205 -124 247 -39 38 -74 48 -102 28z"/></svg>
    <p class="splash-name">Colibrix</p>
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
    <div class="footer-brand">{MARK}<span>{COMPANY}</span></div>
    <!-- Legal details: replace each [ ... ] with the real data before launch (on every page). -->
    <dl class="legal-data">
      <div><dt>{e(t["f_office"])}</dt><dd>{e(t["tbc"])}</dd></div>
      <div><dt>{e(t["f_nif"])}</dt><dd>{e(t["tbc"])}</dd></div>
      <div><dt>{e(t["f_reg"])}</dt><dd>{e(t["tbc"])}</dd></div>
    </dl>
    <p class="footer-links"><a href="{root}aviso-legal.html">{e(t["aviso"])}</a> <a href="{root}politica-privacidad.html">{e(t["privacy"])}</a></p>
    <p class="footer-legal">© 2026 {COMPANY} {e(t["rights"])}</p>
    <p class="footer-legal">{e(t["created"])}</p>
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


def page_head(t, key, comment):
    return f'''  <!-- {comment} -->
  <section class="page-head">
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
    vals = [t["value1"], t["value2"], t["value3"]]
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
    items = "\n".join(f'        <div><dt>{e(label)}</dt><dd>{e(t["tbc"])}</dd></div>' for label in t["look"])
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
    items = "\n".join(f'        <li>{e(t["track_item"].format(n=n))}</li>' for n in (1, 2, 3))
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
        <div><dt>{e(t["email_label"])}</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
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
