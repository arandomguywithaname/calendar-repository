#!/usr/bin/env python3
"""Build the Gravita Empresarial website (gravita-website/) in four languages.

All page text lives in TEXT below. Edit it there, then run:

    python3 scripts/build-gravita.py

The output is plain static HTML (no scripts, no cookies, nothing loaded from
other servers). English is at the site root; Spanish, Russian and Latvian are
in es/, ru/ and lv/. The aviso legal page is a single Spanish page.
"""
from html import escape
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "gravita-website"

COMPANY = "Gravita Empresarial, S.L."
EMAIL = "agrivkovs@gmail.com"  # TODO: switch to an address on the company domain when it exists
YEAR = 2026

# Family photo for the front of the page. When this file exists the build
# shows it in the hero; otherwise the orbit drawing is shown instead.
PHOTO = "images/family.jpg"

LANGS = ["en", "es", "ru", "lv"]
LANG_NAMES = {"en": "English", "es": "Español", "ru": "Русский", "lv": "Latviešu"}

TEXT = {
    "en": {
        "description": "Gravita Empresarial, S.L. is a family company that owns and manages the family's businesses.",
        "skip": "Skip to content",
        "nav_about": "About us",
        "nav_work": "What we do",
        "nav_contact": "Contact",
        "lang_label": "Language",
        "photo_alt": "The family behind Gravita Empresarial",
        "nav_label": "Main",
        "lead": "A family company that owns and manages the family's businesses.",
        "about_title": "About us",
        "about": [
            "Gravita Empresarial, S.L. is a family company based in Spain. It holds and manages the companies that belong to our family.",
            "We take a long-term view and prefer steady, careful growth. We keep our structure simple and our commitments clear.",
        ],
        "work_title": "What we do",
        "work": [
            ("We own and manage the family's companies", "We look after the companies that belong to our family."),
            ("We develop new projects", "We start and build new projects of our own."),
            ("We help companies grow", "We support our companies as they develop."),
        ],
        "contact_title": "Contact",
        "contact_intro": "For any questions, write to us by email.",
        "email": "Email",
        "office": "Registered office",
        "office_value": "[Registered office address: to be provided]",
        "rights": "All rights reserved.",
        "legal_link": "Aviso legal (legal notice)",
        "copyright": "All content on this website, including text, design, graphics and code, is protected by copyright. It may not be copied, reproduced, distributed or published, in whole or in part, on any platform, service or device, without the prior written permission of Gravita Empresarial, S.L.",
        "created": "Website created on 7 December 2026.",
    },
    "es": {
        "description": "Gravita Empresarial, S.L. es una empresa familiar que posee y gestiona los negocios de la familia.",
        "skip": "Saltar al contenido",
        "nav_about": "Quiénes somos",
        "nav_work": "Qué hacemos",
        "nav_contact": "Contacto",
        "lang_label": "Idioma",
        "photo_alt": "La familia de Gravita Empresarial",
        "nav_label": "Principal",
        "lead": "Una empresa familiar que posee y gestiona los negocios de la familia.",
        "about_title": "Quiénes somos",
        "about": [
            "Gravita Empresarial, S.L. es una empresa familiar con sede en España. Es titular de las empresas que pertenecen a nuestra familia y se encarga de su gestión.",
            "Tenemos una visión a largo plazo y preferimos un crecimiento estable y prudente. Mantenemos una estructura sencilla y unos compromisos claros.",
        ],
        "work_title": "Qué hacemos",
        "work": [
            ("Somos propietarios de las empresas de la familia y las gestionamos", "Cuidamos de las empresas que pertenecen a nuestra familia."),
            ("Desarrollamos nuevos proyectos", "Ponemos en marcha y construimos proyectos propios."),
            ("Ayudamos a las empresas a crecer", "Acompañamos a nuestras empresas en su desarrollo."),
        ],
        "contact_title": "Contacto",
        "contact_intro": "Para cualquier consulta, escríbanos por correo electrónico.",
        "email": "Correo electrónico",
        "office": "Domicilio social",
        "office_value": "[Domicilio social: pendiente]",
        "rights": "Todos los derechos reservados.",
        "legal_link": "Aviso legal",
        "copyright": "Todo el contenido de este sitio web, incluidos los textos, el diseño, los gráficos y el código, está protegido por derechos de autor. Queda prohibida su copia, reproducción, distribución o publicación, total o parcial, en cualquier plataforma, servicio o dispositivo, sin la autorización previa y por escrito de Gravita Empresarial, S.L.",
        "created": "Sitio web creado el 7 de diciembre de 2026.",
    },
    "ru": {
        "description": "Gravita Empresarial, S.L. — семейная компания, которая владеет бизнесом семьи и управляет им.",
        "skip": "Перейти к содержанию",
        "nav_about": "О нас",
        "nav_work": "Чем мы занимаемся",
        "nav_contact": "Контакты",
        "lang_label": "Язык",
        "photo_alt": "Семья Gravita Empresarial",
        "nav_label": "Основное меню",
        "lead": "Семейная компания, которая владеет бизнесом семьи и управляет им.",
        "about_title": "О нас",
        "about": [
            "Gravita Empresarial, S.L. — семейная компания, зарегистрированная в Испании. Ей принадлежат компании нашей семьи, и она управляет ими.",
            "Мы ориентируемся на долгосрочную перспективу и предпочитаем стабильный, взвешенный рост. Наша структура проста, а обязательства понятны.",
        ],
        "work_title": "Чем мы занимаемся",
        "work": [
            ("Владеем компаниями семьи и управляем ими", "Заботимся о компаниях, которые принадлежат нашей семье."),
            ("Развиваем новые проекты", "Запускаем и строим собственные проекты."),
            ("Помогаем компаниям расти", "Поддерживаем наши компании в их развитии."),
        ],
        "contact_title": "Контакты",
        "contact_intro": "По всем вопросам пишите нам по электронной почте.",
        "email": "Эл. почта",
        "office": "Юридический адрес",
        "office_value": "[Юридический адрес: будет указан]",
        "rights": "Все права защищены.",
        "legal_link": "Aviso legal (правовая информация)",
        "copyright": "Все материалы этого сайта, включая тексты, дизайн, графику и программный код, охраняются авторским правом. Их копирование, воспроизведение, распространение или публикация, полностью или частично, на любой платформе, в любом сервисе или на любом устройстве без предварительного письменного разрешения Gravita Empresarial, S.L. запрещены.",
        "created": "Сайт создан 7 декабря 2026 года.",
    },
    "lv": {
        "description": "Gravita Empresarial, S.L. ir ģimenes uzņēmums, kam pieder ģimenes uzņēmumi un kas tos pārvalda.",
        "skip": "Pāriet uz saturu",
        "nav_about": "Par mums",
        "nav_work": "Ko mēs darām",
        "nav_contact": "Kontakti",
        "lang_label": "Valoda",
        "photo_alt": "Gravita Empresarial ģimene",
        "nav_label": "Galvenā izvēlne",
        "lead": "Ģimenes uzņēmums, kam pieder ģimenes uzņēmumi un kas tos pārvalda.",
        "about_title": "Par mums",
        "about": [
            "Gravita Empresarial, S.L. ir ģimenes uzņēmums, kas atrodas Spānijā. Tam pieder mūsu ģimenes uzņēmumi, un tas tos pārvalda.",
            "Mēs domājam ilgtermiņā un dodam priekšroku stabilai, pārdomātai izaugsmei. Mūsu struktūra ir vienkārša, un mūsu saistības ir skaidras.",
        ],
        "work_title": "Ko mēs darām",
        "work": [
            ("Mums pieder ģimenes uzņēmumi, un mēs tos pārvaldām", "Mēs rūpējamies par uzņēmumiem, kas pieder mūsu ģimenei."),
            ("Mēs attīstām jaunus projektus", "Mēs uzsākam un veidojam paši savus projektus."),
            ("Mēs palīdzam uzņēmumiem augt", "Mēs atbalstām mūsu uzņēmumu attīstību."),
        ],
        "contact_title": "Kontakti",
        "contact_intro": "Ar jebkuriem jautājumiem rakstiet mums e-pastu.",
        "email": "E-pasts",
        "office": "Juridiskā adrese",
        "office_value": "[Juridiskā adrese: tiks norādīta]",
        "rights": "Visas tiesības aizsargātas.",
        "legal_link": "Aviso legal (juridiskā informācija)",
        "copyright": "Viss šīs tīmekļa vietnes saturs, tostarp teksti, dizains, grafika un programmatūras kods, ir aizsargāts ar autortiesībām. To aizliegts kopēt, reproducēt, izplatīt vai publicēt pilnībā vai daļēji jebkurā platformā, pakalpojumā vai ierīcē bez Gravita Empresarial, S.L. iepriekšējas rakstiskas atļaujas.",
        "created": "Tīmekļa vietne izveidota 2026. gada 7. decembrī.",
    },
}

# Line icons for "What we do" (24px grid, stroke only).
ICONS = [
    '<path d="M3 21h18"/><path d="M5 21V8l7-4 7 4v13"/><path d="M10 21v-5h4v5"/><path d="M9 10h.01M15 10h.01M9 13h.01M15 13h.01"/>',
    '<path d="M12 21v-9"/><path d="M12 12c0-4 3-7 8-7 0 4-3 7-8 7z"/><path d="M12 15c0-3-2.5-5-7-5 0 3 2.5 5 7 5z"/>',
    '<path d="M3 20h18"/><path d="M5 16l5-5 4 3 6-7"/><path d="M15 7h5v5"/>',
]

MARK = ('<svg class="mark" viewBox="0 0 32 32" aria-hidden="true">'
        '<circle cx="16" cy="16" r="13" fill="none" stroke="currentColor" stroke-width="2"/>'
        '<circle cx="16" cy="23" r="4" fill="currentColor"/></svg>')

# Hero artwork: a mass with two orbits (gravity), drawn in theme colours.
ORBITS = '''<svg class="orbits" viewBox="0 0 400 400" aria-hidden="true">
  <g fill="none" stroke-width="1.25">
    <ellipse class="o1" cx="200" cy="200" rx="170" ry="62" transform="rotate(-24 200 200)"/>
    <ellipse class="o2" cx="200" cy="200" rx="120" ry="160" transform="rotate(32 200 200)"/>
    <circle class="o3" cx="200" cy="200" r="96"/>
  </g>
  <circle class="core" cx="200" cy="200" r="30"/>
  <circle class="moon" cx="355" cy="131" r="7"/>
  <circle class="moon2" cx="115" cy="336" r="5"/>
</svg>'''


def page_path(lang, page="index.html"):
    return page if lang == "en" else f"{lang}/{page}"


def root_of(lang):
    """Path from a language's home page back to the site root."""
    return "" if lang == "en" else "../"


def lang_switch(current, t, root, here_is_legal=False):
    items = []
    for code in LANGS:
        href = root + page_path(code)
        attrs = f' href="{href}" hreflang="{code}" lang="{code}" title="{LANG_NAMES[code]}"'
        if code == current and not here_is_legal:
            attrs += ' aria-current="true"'
        items.append(f'<li><a{attrs}>{code.upper()}</a></li>')
    return f'<ul class="langs" aria-label="{escape(t["lang_label"])}">' + "".join(items) + "</ul>"


def head(lang, title, description, root):
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<!-- Test phase: remove this line once the company is registered and the aviso legal is complete. -->
<meta name="robots" content="noindex, nofollow">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}">
<meta name="color-scheme" content="light dark">
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{root}style.css">
</head>'''


def header(lang, t, home, root, legal=False):
    nav = "" if legal else f'''
    <nav class="nav" aria-label="{escape(t["nav_label"])}">
      <a href="#about">{escape(t["nav_about"])}</a>
      <a href="#work">{escape(t["nav_work"])}</a>
      <a href="#contact">{escape(t["nav_contact"])}</a>
    </nav>'''
    return f'''<a class="skip" href="#main">{escape(t["skip"])}</a>
<header class="site-header">
  <div class="wrap bar">
    <a class="brand" href="{home}">{MARK}<span>GRAVITA</span></a>{nav}
    {lang_switch(lang, t, root, legal)}
  </div>
</header>'''


def footer(t, root):
    return f'''<footer class="site-footer">
  <div class="wrap footer-grid">
    <div class="footer-brand">{MARK}<span>{COMPANY}</span></div>
    <p class="footer-meta">© {YEAR} {COMPANY} {escape(t["rights"])}<br>
      <a href="{root}aviso-legal.html">{escape(t["legal_link"])}</a></p>
    <p class="footer-legal">{escape(t["copyright"])}</p>
    <p class="footer-legal">{escape(t["created"])}</p>
  </div>
</footer>'''


def hero_media(t, root):
    """The family photo if it has been added, else the orbit drawing."""
    if not (SITE / PHOTO).is_file():
        return ORBITS
    return (f'<figure class="hero-photo"><img src="{root}{PHOTO}" alt="{escape(t["photo_alt"])}" '
            f'width="1200" height="900" fetchpriority="high"></figure>')


def home_page(lang):
    t = TEXT[lang]
    root = root_of(lang)
    work = "\n".join(
        f'''        <li>
          <svg class="icon" viewBox="0 0 24 24" aria-hidden="true">{ICONS[i]}</svg>
          <h3>{escape(h)}</h3>
          <p>{escape(p)}</p>
        </li>''' for i, (h, p) in enumerate(t["work"]))
    about = "\n".join(f"        <p>{escape(p)}</p>" for p in t["about"])
    return f'''{head(lang, COMPANY, t["description"], root)}
<body>
{header(lang, t, "#top", root)}
<main id="main">
  <section class="hero" id="top">
    <div class="wrap hero-grid">
      <div class="hero-text">
        <p class="eyebrow">{COMPANY}</p>
        <h1>Gravita</h1>
        <p class="lead">{escape(t["lead"])}</p>
      </div>
      {hero_media(t, root)}
    </div>
  </section>

  <section class="band" id="about">
    <div class="wrap split">
      <h2>{escape(t["about_title"])}</h2>
      <div class="prose">
{about}
      </div>
    </div>
  </section>

  <section class="band alt" id="work">
    <div class="wrap">
      <h2>{escape(t["work_title"])}</h2>
      <ul class="work">
{work}
      </ul>
    </div>
  </section>

  <section class="band" id="contact">
    <div class="wrap split">
      <div>
        <h2>{escape(t["contact_title"])}</h2>
        <p class="muted">{escape(t["contact_intro"])}</p>
      </div>
      <dl class="contact">
        <div><dt>{escape(t["email"])}</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
        <div><dt>{escape(t["office"])}</dt><dd>{escape(t["office_value"])}</dd></div>
      </dl>
    </div>
  </section>
</main>
{footer(t, root)}
</body>
</html>
'''


def legal_page():
    t = TEXT["es"]
    return f'''{head("es", "Aviso legal · " + COMPANY, "Aviso legal de " + COMPANY + ".", "")}
<body>
{header("es", t, "index.html", "", legal=True)}
<main id="main">
  <section class="band legal">
    <div class="wrap narrow">
      <h1>Aviso legal</h1>
      <!--
        The owner's text goes here EXACTLY as given. Do not edit, shorten or translate it.
        Replace the placeholder below with one <p> per paragraph.
      -->
      <div class="placeholder">Texto del aviso legal: lo proporciona el titular. Pendiente.</div>
    </div>
  </section>
</main>
{footer(t, "")}
</body>
</html>
'''


def main():
    for lang in LANGS:
        out = SITE / page_path(lang)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(home_page(lang), encoding="utf-8")
        print("wrote", out.relative_to(SITE.parent))
    (SITE / "aviso-legal.html").write_text(legal_page(), encoding="utf-8")
    print("wrote", (SITE / "aviso-legal.html").relative_to(SITE.parent))


if __name__ == "__main__":
    main()
