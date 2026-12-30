from build_english_secondary import build_secondary
from build_detail_pages import build_details, detail_url, load_content, LEADS_API
from english_content import UI
from price_guides import FAQ_LINK, build_prices
from site_copy import copy, quick_copy, detail_copy, home_paths
from site_footer import footer, CALCULATOR, FOOTER_STYLE
from site_languages import EN_CALL, EN_PHONE, LANGUAGES, SITE, HEADER_STYLE, header_phone, alternates, language_links, language_picker
from pathlib import Path
import json
from html import escape
import re

root = Path(__file__).resolve().parents[1]
def e(s): return escape(s, quote=True)


def quote_select(label, name, values, labels, index):
    opts = ''.join(f'<option value="{e(value)}">{e(text)}</option>' for value,text in zip(values, labels))
    return f'<label class="v4-quote-field"><span class="v4-quote-field-label"><b>0{index}</b> {e(label)}</span><select name="{name}" aria-label="{e(label)}">{opts}</select></label>'
def wordmark(): return '<span class="v4-wordmark"><span>NIVEL</span>LUX</span>'
def nav_items(d, mobile=False):
    cls = 'mobile-nav-link' if mobile else ''
    return ''.join(f'<a class="{cls}" href="#{id}">{e(label)}</a>' for id,label in zip(['services','portfolio','process','contact'], d['nav']))
def langs(lang):
    return language_links(home_paths, lang, compact=True)

COSMETIC_RATE = 350
COSMETIC = {
    'es': ('Reforma estética', 'desde {rate} €/m²'),
    'ru': ('Косметический ремонт', 'от {rate} €/м²'),
    'uk': ('Косметичний ремонт', 'від {rate} €/м²'),
    'en': ('Cosmetic renovation', 'from €{rate}/m²'),
}


def estimate_picker(lang):
    q = quick_copy[lang]
    estimate_help = {'ru': 'Укажите параметры — подготовим предварительный расчёт', 'es': 'Seleccione el inmueble, la superficie y el tipo de reforma. En el siguiente paso le pediremos sus datos de contacto.', 'uk': 'Вкажіть параметри, щоб запросити попередній кошторис', 'en': 'Start with the property, its size and the work you need.'}[lang]
    quote_fields = ''.join([
        quote_select(q['obj'], 'quick_object', ['apartment','house','commercial'], q['objects'], 1),
        quote_select(q['area'], 'quick_area', ['50','100','150','200','200+'], q['areas'], 2),
        quote_select(q['work'], 'quick_work', ['turnkey','cosmetic','demolition','electro','plumbing','plastering'], [q['works'][0], COSMETIC[lang][0], *q['works'][1:]], 3),
    ])
    return f'''<form class="v4-quote" id="v4-quick-quote" aria-labelledby="quick-quote-title"><div class="v4-quote-heading"><span class="v4-quote-icon" aria-hidden="true">{CALCULATOR}</span><div><h2 id="quick-quote-title">{e(q['quote'])}</h2><p>{e(estimate_help)}</p></div></div><div class="v4-quote-fields">{quote_fields}</div><div class="v4-quote-action"><button type="submit">{e(q['send'])}<span aria-hidden="true">+</span></button><small>{e(q['note'])}</small></div></form>'''

HERO_CITIES = {
    'ru': 'Валенсия, Аликанте, Бенидорм и Торревьеха',
    'uk': 'Валенсія, Аліканте, Бенідорм і Торрев’єха',
    'es': 'Valencia, Alicante, Benidorm y Torrevieja',
    'en': 'Valencia, Alicante, Benidorm and Torrevieja',
}

HERO_COAST = {
    'ru': 'на побережье Испании',
    'uk': 'на узбережжі Іспанії',
    'es': 'en la costa española',
    'en': 'on the Spanish coast',
}


def body(lang,d):
    x = detail_copy[lang]
    estimate_cta = {'ru': 'Рассчитать смету', 'es': 'Pedir presupuesto', 'uk': 'Розрахувати кошторис', 'en': 'Request an estimate'}[lang]
    separate_works, commercial = (entry[0] for entry in x['service_cards'][:2])
    service_shortcuts = [
        ('complex', d['feature'], 'M3 10.5 12 3l9 7.5V21H3z M9 21v-7h6v7'),
        ('consultation', separate_works, 'm3 17 10-10 4 4L7 21H3z M13 7l3-3 4 4-3 3 M8 12l2 2 M11 9l2 2'),
        ('commercial', commercial, 'M3 21h18 M5 21V10m14 11V10 M3 10l2-6h14l2 6 M3 10c0 3 4 3 4 0 0 3 5 3 5 0 0 3 5 3 5 0 0 3 4 3 4 0 M9 21v-6h6v6'),
    ]
    shortcut_links = ''.join(
        f'<a href="{detail_url(lang, "services", key)}">'
        f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" '
        f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{icon}"/></svg>'
        f'<span>{e(label)}</span></a>'
        for key, label, icon in service_shortcuts
    )
    illustrative = {'ru': 'Фото для иллюстрации', 'es': 'Imagen ilustrativa', 'uk': 'Ілюстративне фото', 'en': 'Illustrative photo'}[lang]
    extra_cases = {
        'ru': ('Апартаменты · Ciutat Vella', 'Квартира · L’Eixample'),
        'es': ('Apartamento · Ciutat Vella', 'Piso · L’Eixample'),
        'uk': ('Апартаменти · Ciutat Vella', 'Квартира · L’Eixample'),
        'en': ('Apartment · Ciutat Vella', 'Apartment · L’Eixample'),
    }[lang]
    names = d['cases']
    case_cards = [
        (2, names[1], '/assets/case_townhouse/second.jpeg', False),
        (1, names[0], '/assets/case_house/Title.jpeg', False),
        (3, names[2], '/assets/case_sheila/fourth.jpg', False),
        (5, names[3], '/assets/case_misha/fifth.jpg', False),
        (4, extra_cases[0], 'https://images.unsplash.com/photo-1600210492486-724fe5c67fb0?auto=format&fit=crop&w=960&q=80', True),
        (6, extra_cases[1], 'https://images.unsplash.com/photo-1522708323590-d24dbb6b0267?auto=format&fit=crop&w=960&q=80', True),
    ]

    def render_case(project_id, name, image, stock):
        note = f'<small class="v4-case-stock">{e(illustrative)}</small>' if stock else ''
        return f"""<a class="v4-project" href="{detail_url(lang, 'projects', project_id)}" aria-label="{e(d['case_action'])}: {e(name)}"><img src="{e(image)}" loading="lazy" decoding="async" alt=""><span class="v4-project-caption"><span>{e(name)}</span>{note}</span></a>"""

    service_rows = ''.join(f'<a class="v4-service-row" href="{detail_url(lang, "services", modal)}" id="service-format-{modal}"><span><strong>{e(title)}</strong><small>{e(desc)}</small><em>{e(d["detail"])}</em></span></a>' for (title,desc),modal in zip(x['service_cards'],['consultation','commercial','engineering']))
    projects = ''.join(render_case(*case) for case in case_cards)
    steps = ''.join(f'<li><span>0{i+1}</span><h3>{e(title)}</h3><p>{e(desc)}</p><small>{e(result)}</small></li>' for i,(title,desc,result) in enumerate(zip(d['steps'],d['step_desc'],x['process_results'])))
    faqs = ''.join(f'<div class="faq-item v4-faq-item"><button type="button" aria-expanded="false"><span>{e(q)}</span><span aria-hidden="true">+</span></button><div class="faq-content">{e(a)}</div></div>' for q,a in x['faqs'])
    estimate_items = ''.join(f'<li><span>{no}</span><strong>{e(title)}</strong><p>{e(desc)}</p></li>' for no,title,desc in x['estimate_items'])
    articles = ''.join(f'<a class="v4-article" href="{url}"><span class="v4-article-no">0{i+1}</span><strong>{e(title)}</strong></a>' for i,(title,url) in enumerate(d['articles']))
    return f'''<div class="v4-site">
<header class="v4-header"><div class="v4-wrap v4-header-inner"><a href="/{lang}/" aria-label="NIVELLUX" class="v4-logo">{wordmark()}</a><nav class="v4-nav" aria-label="Navigation">{nav_items(d)}</nav><div class="v4-header-right"><div class="v4-langs">{langs(lang)}</div>{header_phone(lang)}{language_picker(home_paths, lang)}<button class="v4-header-cta nl-open-estimate" type="button">{CALCULATOR}{e(d['estimate'])}</button><button id="mobile-menu-btn" class="v4-menu-toggle" type="button" aria-controls="mobile-menu-panel" aria-expanded="false" aria-label="{e(d['menu'])}"><span id="mobile-menu-icon-open-wrap"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="square" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg></span><span id="mobile-menu-icon-close-wrap" class="hidden"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 4l16 16M20 4L4 20"/></svg></span></button></div></div><div id="mobile-menu-panel" class="v4-mobile-menu hidden"><nav aria-label="Mobile navigation">{nav_items(d,True)}</nav><button class="nl-open-estimate" type="button">{CALCULATOR}{e(d['estimate'])} </button></div></header>
<main>
<section class="v4-hero" aria-labelledby="hero-title">
  <div class="v4-hero-scene">
    <div class="v4-hero-image">
      <picture>
        <source media="(max-width: 760px)" srcset="/assets/case_townhouse/hero-portrait.webp">
        <img src="/assets/case_townhouse/hero-wide.webp" width="1600" height="900" alt="" fetchpriority="high" decoding="async">
      </picture>
    </div>
    <div class="v4-wrap v4-hero-inner">
      <div class="v4-hero-copy">
        <h1 id="hero-title">{d['hero']} <span class="v4-hero-coast">{e(HERO_COAST[lang])}</span></h1>
        <div class="v4-hero-cities">{e(HERO_CITIES[lang])}</div>
        <p>{e(d['sub'])}</p>
        <div class="nl-hero-price">{e(COSMETIC[lang][0])} <strong>{e(COSMETIC[lang][1].format(rate=COSMETIC_RATE))}</strong></div>
        <div class="v4-hero-primary">
          <button type="button" class="v4-open-calculator" aria-haspopup="dialog" aria-controls="estimate-modal">{CALCULATOR}{e(estimate_cta)}</button>
        </div>
      </div>
    </div>
  </div>
  <nav class="v4-hero-services" aria-label="{e(d['services'])}">
    <div class="v4-wrap">{shortcut_links}</div>
  </nav>
  <div class="v4-hero-work-link"><a href="#portfolio">{e(d['works'])}</a></div>
</section>
<section id="services" class="v4-services" aria-labelledby="services-title"><div class="v4-wrap v4-services-inner"><div class="v4-services-head"><h2 id="services-title">{e(d['services'])}</h2><p>{e(d['services_intro'])}</p></div><a class="v4-service-feature" href="{detail_url(lang, 'services', 'complex')}"><span class="v4-service-feature-image"><img src="/assets/case_townhouse/second.jpeg" alt="" loading="lazy" decoding="async"></span><span class="v4-service-feature-content"><strong>{e(d['feature'])}</strong><small>{e(d['feature_desc'])}</small><span class="v4-service-feature-points">{''.join(f'<span>{e(t)}</span>' for t in x['service_points'])}</span><em>{e(d['detail'])}</em></span></a><div class="v4-service-list"><span class="v4-service-list-label">{e(x['service_label'])}</span>{service_rows}</div></div></section>
<section id="portfolio" class="v4-portfolio" aria-labelledby="portfolio-title"><div class="v4-wrap"><div class="v4-section-head"><h2 id="portfolio-title">{e(d['projects'])}</h2></div><div class="v4-project-grid">{projects}</div></div></section>
<section id="process" class="v4-process" aria-labelledby="process-title"><div class="v4-wrap"><div class="v4-section-head"><div><h2 id="process-title">{e(d['process'])}</h2><p>{e(x['process_label'])}. {e(d['process_intro'])}</p></div></div><ol class="v4-process-list">{steps}</ol></div></section>
<div class="v4-planning-band"><div class="v4-wrap v4-planning">
<section class="v4-scope" aria-labelledby="scope-title"><div class="v4-wrap"><div class="v4-scope-head"><div><h2 id="scope-title">{e(x['estimate_title'])}</h2><p>{e(x['estimate_intro'])}</p></div><button class="nl-open-estimate" type="button">{CALCULATOR}{e(x['estimate_action'])}</button></div><ol class="v4-scope-list">{estimate_items}</ol></div></section>
<section id="faq" class="v4-faq" aria-labelledby="faq-title"><div class="v4-wrap v4-faq-grid"><div><h2 id="faq-title">{e(d['faq'])}</h2><p class="v4-faq-intro">{e(x['faq_intro'])}</p>{FAQ_LINK if lang == 'es' else ''}</div><div class="v4-faq-list">{faqs}</div></div></section>
</div></div>
<section id="blog" class="v4-blog" aria-labelledby="blog-title"><div class="v4-wrap v4-blog-grid"><div><h2 id="blog-title">{e(d['journal'])}</h2><a href="/{lang}/blog/" class="v4-text-link">{e(d['all_articles'])}</a></div><div class="v4-article-list">{articles}</div></div></section>
<section id="contact" class="v4-contact" aria-labelledby="contact-title"><div class="v4-wrap v4-contact-inner"><div class="v4-contact-lead"><span class="v4-contact-eyebrow">{e(x['contact_eyebrow'])}</span><h2 id="contact-title">{e(x['contact_title'])}</h2><p>{e(x['contact_intro'])}</p><button class="v4-contact-quote nl-open-estimate" type="button">{CALCULATOR}{e(x['contact_quote'])}</button></div><div class="v4-contact-direct"><div class="v4-contact-photo"><img src="/assets/case_house/Title.jpeg" width="1200" height="1600" alt="" loading="lazy" decoding="async"></div><a href="tel:+34664791777"><small>{e(x['contact_call'])}</small><strong>+34 664 791 777</strong></a><a href="tel:{EN_PHONE.replace(' ', '')}"><small>{EN_CALL[lang]}</small><strong>{EN_PHONE}</strong></a><a href="https://wa.me/34664791777" rel="noopener noreferrer" target="_blank"><small>WhatsApp</small><strong>+34 664 791 777</strong></a><a href="mailto:nivellux.slu@gmail.com"><small>{e(x['contact_email'])}</small><strong>nivellux.slu@gmail.com</strong></a></div></div></section>
</main>{footer(lang, home_paths)}
</div>
'''

HOME_META = {
    'ru': ('Ремонт под ключ на побережье Испании | NIVELLUX',
           'Ремонт квартир, домов и коммерческих помещений по всей Испании. Посмотрите наши проекты и получите смету за 24 часа после замера.'),
    'uk': ('Ремонт під ключ на узбережжі Іспанії | NIVELLUX',
           'Ремонт квартир, будинків і комерційних приміщень по всій Іспанії. Перегляньте наші проєкти й отримайте кошторис за 24 години після замірів.'),
    'es': ('Reformas integrales en la costa española | NIVELLUX',
           'Reformas de pisos, casas y locales comerciales en toda España. Consulte nuestros proyectos y reciba un presupuesto en 24 horas tras la visita.'),
    'en': ('Turnkey renovations on the Spanish coast | NIVELLUX',
           'We renovate flats, houses and commercial spaces across Spain. Explore our projects and get a quote within 24 hours of the site visit.'),
}


def home_meta(head, lang):
    title, description = HOME_META[lang]
    head = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', head)
    head = re.sub(r'(<meta (?:name|property)="(?:description|og:description|twitter:description)" content=")[^"]+', rf'\g<1>{description}', head)
    head = re.sub(r'(<meta (?:name|property)="(?:og:title|twitter:title)" content=")[^"]+', rf'\g<1>{title}', head)
    return head


def english_home_template(source):
    head = source.split('<body', 1)[0].replace('<html lang="ru">', '<html lang="en">')
    head = re.sub(r'(<link rel="canonical" href="|<meta property="og:url" content=")https://nivellux.com/ru/', rf'\g<1>{SITE}/en/', head)
    head = head.replace('"ru_RU"', '"en_GB"')
    head = head.replace('/ru/#webpage', '/en/#webpage').replace('"url":"https://nivellux.com/ru/"', '"url":"https://nivellux.com/en/"').replace('"inLanguage":"ru"', '"inLanguage":"en"')
    head = re.sub(r'^\s*<!--.*?-->\n', '\n', head, flags=re.M)
    head = re.sub(r', +// [^\n]+', ',', head)

    return head


translations = load_content(root)[1]
translations['en'] = UI
template = (root / 'scripts/estimate.html').read_text()


def quote_dialog(lang):
    picker = '<div id="estimate-picker" hidden>' + estimate_picker(lang) + '</div>'
    strings = {key: e(value) for key, value in translations[lang].items() if isinstance(value, str)}
    form = template.format(**strings, api=LEADS_API, lang=lang, picker=picker,
                           phone_label={'en': 'Phone number', 'es':'Teléfono', 'ru':'Телефон', 'uk':'Телефон'}[lang],
                           cosmetic=e(COSMETIC[lang][0]), upto=quick_copy[lang]['areas'][0])
    return f"""<div id="estimate">{form}</div>
    <script src="/script.js?v=4" defer></script>
</body>
</html>
"""


for lang, data in copy.items():
    paths = [root / lang / 'index.html']
    if lang == 'ru':
        paths.append(root / 'index.html')
    for path in paths:
        if lang == 'en':
            head = english_home_template((root / 'ru/index.html').read_text())
        else:
            head = path.read_text().split('<body', 1)[0]
        head = home_meta(head, lang)
        tail = quote_dialog(lang)
        head = head.replace(f'    {FOOTER_STYLE}\n', '')
        head = re.sub(r'^    <link rel="alternate"[^\n]*\n', '', head, flags=re.M)
        head = re.sub(r'(^    <link rel="canonical"[^\n]*\n)', lambda m: m[1] + '    ' + alternates(home_paths).replace('\n', '\n    ') + '\n', head, flags=re.M)
        head = re.sub(r'"inLanguage":\[[^]]+\]', '"inLanguage":' + json.dumps(LANGUAGES, separators=(',', ':')), head)
        head = re.sub(r'^    <link rel="stylesheet" href="/site-(?:rhythm|warm|v4|header)\.css\?v=[0-9]+">\n', '', head, flags=re.M)
        styles = ['/styles.css?v=3', '/site-v4.css?v=10', '/site-warm.css?v=2', '/site-rhythm.css?v=3']
        style_tags = '\n    '.join(f'<link rel="stylesheet" href="{href}">' for href in styles)
        head = head.replace('<link rel="stylesheet" href="/styles.css?v=3">', style_tags + '\n    ' + HEADER_STYLE + '\n    ' + FOOTER_STYLE)
        head = head.replace('family=Inter:wght@400;500;600;700', 'family=Manrope:wght@400;500;600;700;800')
        path.parent.mkdir(parents=True, exist_ok=True)
        content = re.sub(r'<button([^>]*(?:nl-open-estimate|v4-open-calculator)[^>]*)>(.*?)</button>',
                         lambda m: '<a href="#estimate"' + m[1].replace(' type="button"', '') + '>' + m[2] + '</a>',
                         body(lang, data))
        path.write_text(head + '<body class="v4-body">\n' + content + tail)

build_details(root)
build_secondary(root)
build_prices(root)
