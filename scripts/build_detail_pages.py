"""Render crawlable service and project pages from existing site content."""

from html import escape
from pathlib import Path
import re
import subprocess
import json
from urllib.parse import urlsplit

from english_content import DETAIL_TEXT
from site_languages import LANGUAGES, SITE, HEADER_STYLE, PHONE, alternates, language_picker
SERVICES = {
    'complex': 'turnkey-renovation',
    'consultation': 'individual-works',
    'commercial': 'commercial-renovation',
    'engineering': 'engineering',
}
PROJECTS = {
    1: 'ruzafa', 2: 'el-cabanyal', 3: 'pasqual-sheila',
    4: 'ciutat-vella', 5: 'misha', 6: 'leixample',
}
LABELS = {
    'en': dict(home='Home', services='Services', projects='Projects', contact='Contact',
               back_services='Back to all services', back_projects='Back to all projects',
               quote='Request an estimate', scope='What the work includes', browse='Photo',
               stock='Illustrative photos', privacy='Privacy policy'),
    'ru': dict(home='Главная', services='Услуги', projects='Проекты', contact='Контакты',
               back_services='Ко всем услугам', back_projects='Ко всем проектам',
               quote='Рассчитать смету', scope='Что входит в работы', browse='Фото',
               stock='Иллюстративные фотографии', privacy='Политика конфиденциальности'),
    'es': dict(home='Inicio', services='Servicios', projects='Proyectos', contact='Contacto',
               back_services='Volver a servicios', back_projects='Volver a proyectos',
               quote='Calcular presupuesto', scope='Qué incluyen los trabajos', browse='Foto',
               stock='Imágenes ilustrativas', privacy='Política de privacidad'),
    'uk': dict(home='Головна', services='Послуги', projects='Проєкти', contact='Контакти',
               back_services='До всіх послуг', back_projects='До всіх проєктів',
               quote='Розрахувати кошторис', scope='Що входить у роботи', browse='Фото',
               stock='Ілюстративні фотографії', privacy='Політика конфіденційності'),
}
INDIVIDUAL = {
    'en': ('Individual renovation works',
           'For a specific stage of a renovation or a smaller job in a property you already use. We review what you need and agree the scope before work starts.',
           [('Strip-out and demolition', 'Remove existing finishes or prepare the space for the next stage.'),
            ('Electrical and plumbing work', 'Replace or install individual connections and sections of wiring or pipework.'),
            ('Preparation and finishing', 'Prepare surfaces, plaster and paint, and install tiles or floor coverings.')]),
    'ru': ('Отдельные работы по ремонту',
           'Подходит, если нужен один этап ремонта или часть работ в уже используемом помещении. Можно обсудить конкретную задачу и согласовать её границы до начала работ.',
           [('Демонтаж', 'Снятие старой отделки и покрытий или подготовка помещения к следующему этапу.'),
            ('Электрика и сантехника', 'Замена или монтаж отдельных точек и участков коммуникаций.'),
            ('Черновая и чистовая отделка', 'Подготовка поверхностей, штукатурка, покраска, укладка плитки и напольных покрытий.')]),
    'es': ('Trabajos de reforma por separado',
           'Para una fase concreta de una reforma o una intervención parcial en un inmueble en uso. Revisamos la necesidad y acordamos el alcance antes de empezar.',
           [('Demolición', 'Retirada de revestimientos y preparación del espacio para la siguiente fase.'),
            ('Electricidad y fontanería', 'Sustitución o instalación de puntos y tramos concretos.'),
            ('Preparación y acabados', 'Preparación de superficies, enlucido, pintura, alicatado y pavimentos.')]),
    'uk': ('Окремі ремонтні роботи',
           'Підходить, якщо потрібен один етап ремонту або частина робіт у приміщенні, яке вже використовується. Обговорюємо завдання й погоджуємо обсяг перед початком.',
           [('Демонтаж', 'Зняття старого оздоблення й покриттів або підготовка приміщення до наступного етапу.'),
            ('Електрика та сантехніка', 'Заміна чи монтаж окремих точок і ділянок комунікацій.'),
            ('Підготовка та оздоблення', 'Підготовка поверхонь, штукатурка, фарбування, укладання плитки й підлогових покриттів.')]),
}


def detail_url(lang, kind, key):
    slug = (SERVICES if kind == 'services' else PROJECTS)[key]
    return f'/{lang}/{kind}/{slug}/'


def load_content(root):
    # Evaluate only the two inert data declarations shared with the legacy UI.
    read_data = r"""
        const fs = require('node:fs');
        const vm = require('node:vm');
        const src = fs.readFileSync(process.argv[1], 'utf8');
        function data(name) {
            const start = src.indexOf('const ' + name + ' = ');
            const body = src.slice(start, src.indexOf('\n        };', start) + '\n        };'.length);
            return vm.runInNewContext(body + '\n' + name, {}, {timeout: 1000});
        }
        console.log(JSON.stringify([data('portfolioProjectsData'), data('translations')]));
    """
    return json.loads(subprocess.check_output(
        ['node', '-e', read_data, str(root / 'script.js')], text=True))


def page_shell(lang, kind, key, title, description, body, photo=None):
    labels = LABELS[lang]
    url = detail_url(lang, kind, key)
    section = 'portfolio' if kind == 'projects' else kind
    summary = escape(description, quote=True)
    name = escape(title)
    paths = {code: detail_url(code, kind, key) for code in LANGUAGES}
    image = f'<meta property="og:image" content="{escape(SITE + photo if photo.startswith("/") else photo)}">' if photo else ''
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{name} | NIVELLUX</title>
<meta name="description" content="{summary}">
<link rel="canonical" href="{SITE}{url}">
{alternates(paths)}
<meta property="og:title" content="{name} | NIVELLUX">
<meta property="og:description" content="{summary}">
<meta property="og:url" content="{SITE}{url}">
{image}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/site-warm.css?v=2">
<link rel="stylesheet" href="/site-details.css?v=2">
{HEADER_STYLE}
<script src="/site-details.js?v=2" defer></script>
</head>
<body class="nl-detail-page">
<header class="nl-detail-header"><div class="nl-detail-wrap">
<a class="nl-detail-logo" href="/{lang}/">NIVEL<span>LUX</span></a>
<nav aria-label="{labels[kind]}"><a href="/{lang}/#services">{labels['services']}</a><a href="/{lang}/#portfolio">{labels['projects']}</a><a href="/{lang}/#contact">{labels['contact']}</a></nav>
<div class="nl-header-tools">{PHONE}{language_picker(paths, lang)}</div>
</div></header>
<main class="nl-detail-wrap">
<nav class="nl-crumbs" aria-label="{labels['home']} / {labels[kind]}"><ol>
<li><a href="/{lang}/">{labels['home']}</a></li>
<li><a href="/{lang}/#{section}">{labels[kind]}</a></li>
<li aria-current="page">{name}</li>
</ol></nav>
<a class="nl-back" href="/{lang}/#{section}">{labels['back_' + kind]}</a>
{body}
</main>
<footer class="nl-detail-footer"><div class="nl-detail-wrap">
<a class="nl-detail-logo" href="/{lang}/">NIVEL<span>LUX</span></a>
<a href="tel:+34664791777">+34 664 791 777</a><a href="/{lang}/privacy/">{labels['privacy']}</a>
</div></footer>
</body></html>
"""


def quote_link(lang):
    return f'<a class="nl-detail-cta" href="/{lang}/#estimate">{LABELS[lang]["quote"]}</a>'


def service_page(lang, key, t):
    photo = {'complex': '/assets/case_townhouse/second.jpeg',
             'commercial': '/assets/case_sheila/fourth.jpg'}.get(key)
    if key == 'consultation':
        title, intro, steps = INDIVIDUAL[lang]
    else:
        prefix, count = {'complex': ('comp', 5), 'commercial': ('comm', 5), 'engineering': ('eng', 4)}[key]
        title, intro = (t[f'modal_{prefix}_{suffix}'] for suffix in ('title', 'desc'))
        steps = [(t[f'modal_{prefix}_step_{i}'], t[f'modal_{prefix}_step_{i}_desc'])
                 for i in range(1, count + 1)]
    media = f'<img class="nl-detail-cover" src="{photo}" alt="" fetchpriority="high">' if photo else ''
    items = ''.join(f'<li><h3>{escape(name)}</h3><p>{escape(desc)}</p></li>' for name, desc in steps)
    body = f"""<article>
<div class="nl-detail-intro"><div><h1>{escape(title)}</h1><p>{escape(intro)}</p>{quote_link(lang)}</div>{media}</div>
<section class="nl-detail-section"><h2>{LABELS[lang]['scope']}</h2><ol class="nl-detail-steps">{items}</ol></section>
</article>"""
    return page_shell(lang, 'services', key, title, intro, body, photo)


def project_page(lang, key, t, project):
    lookup = lambda suffix: t[f'proj{key}_{suffix}']
    title, intro = lookup('title'), lookup('desc_text')
    photo = project['heroImg']
    stock = key in (4, 6)
    label = LABELS[lang]
    note = f'<p class="nl-photo-note">{label["stock"]}</p>' if stock else ''
    stats = ''.join(f'<div><dt>{escape(t[f"portf_mod_stat{i}_label"])}</dt><dd>{escape(lookup(f"stat{i}_val"))}</dd></div>'
                    for i in range(1, 3))
    steps = ''.join(f'<li><h3>{escape(lookup(f"step{i}"))}</h3><p>{escape(lookup(f"step{i}_d"))}</p></li>'
                    for i in range(1, 5))
    tech = ''.join(f'<li>{escape(t[k])}</li>' for k in project['tech'])
    # Use a single sequence, treating alternate sizes of the same photo as duplicates.
    photos = {urlsplit(src).path: src for src in project['gallery']}
    photos[urlsplit(photo).path] = photo
    ordered_photos = [photos.pop(urlsplit(photo).path), *photos.values()]
    gallery_label = escape(t['portf_mod_gallery_title'])
    slides = []
    dots = []
    for i, src in enumerate(ordered_photos, 1):
        alt = escape(f'{title} · {label["browse"]} {i}')
        loading = 'fetchpriority="high"' if i == 1 else 'loading="lazy"'
        current = ' aria-current="true"' if i == 1 else ''
        slides.append(
            f'<img src="{escape(src)}" alt="{alt}" {loading} decoding="async">')
        dots.append(
            f'<button type="button" aria-label="{label["browse"]} {i}"{current}></button>')
    body = f"""<article>
<div class="nl-detail-intro"><div><p>{escape(lookup('address'))}</p><h1>{escape(title)}</h1>
<p>{escape(intro)}</p><dl class="nl-detail-facts">{stats}</dl></div>
<section class="nl-detail-gallery" aria-label="{gallery_label}">
<div class="nl-gallery-track" tabindex="0" role="group" aria-label="{gallery_label}">{''.join(slides)}</div>
<div class="nl-gallery-nav">{''.join(dots)}</div>{note}
</section></div>
<section class="nl-detail-section"><h2>{escape(t['portf_mod_steps_title'])}</h2><ol class="nl-detail-steps">{steps}</ol></section>
<section class="nl-detail-section"><h2>{escape(t['portf_mod_tech_title'])}</h2><ul class="nl-detail-tech">{tech}</ul>{quote_link(lang)}</section>
</article>"""
    return page_shell(lang, 'projects', key, title, intro, body, None if stock else photo)


def build_details(root):
    portfolio, translations = load_content(root)
    translations['en'] = DETAIL_TEXT
    urls = []
    for lang in LANGUAGES:
        for kind, entries in (('services', SERVICES), ('projects', PROJECTS)):
            for key in entries:
                url = detail_url(lang, kind, key)
                if kind == 'services':
                    page = service_page(lang, key, translations[lang])
                else:
                    page = project_page(lang, key, translations[lang], portfolio[f'proj{key}'])
                path = root / url.strip('/') / 'index.html'
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(page)
                urls.append(url)
    sitemap = root / 'sitemap.xml'
    source = re.sub(r'^  <url><loc>https://nivellux\.com/(?:ru|es|uk|en)/(?:services|projects)/[^<]+</loc></url>\n',
                    '', sitemap.read_text(), flags=re.M)
    entries = ''.join(f'  <url><loc>{SITE}{url}</loc></url>\n' for url in urls)
    sitemap.write_text(source.replace('</urlset>', entries + '</urlset>'))
