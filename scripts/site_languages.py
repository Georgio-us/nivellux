"""Language links shared by the homepage, detail pages and articles."""

LANGUAGES = ('ru', 'es', 'uk', 'en')
SITE = 'https://nivellux.com'
NAMES = {'ru': 'Русский', 'es': 'Español', 'uk': 'Українська', 'en': 'English'}
LANG_LABELS = {'ru': 'Язык сайта', 'es': 'Idioma del sitio', 'uk': 'Мова сайту', 'en': 'Site language'}
MAIN_PHONE = '+34 664 791 777'
EN_PHONE = '+34 655 762 309'
EN_CALL = {'ru': 'Звонки на английском', 'uk': 'Дзвінки англійською',
           'es': 'Atención en inglés', 'en': 'Call us in English'}


def header_phone(lang):
    phone = EN_PHONE if lang == 'en' else MAIN_PHONE
    return f'<a class="nl-header-phone" href="tel:{phone.replace(" ", "")}">{phone}</a>'


HEADER_STYLE = '<link rel="stylesheet" href="/site-header.css?v=1">'


def language_links(paths, lang, compact=False):
    return ''.join(
        f'<a href="{paths[code]}" lang="{code}" hreflang="{code}"'
        + (' aria-current="page" class="is-active"' if code == lang else '')
        + f'>{code.upper() if compact else NAMES[code]}</a>'
        for code in LANGUAGES
    )


def language_picker(paths, lang):
    return (
        f'<details class="nl-language-picker"><summary aria-label="{LANG_LABELS[lang]}: {NAMES[lang]}">'
        f'{lang.upper()}</summary><nav aria-label="{LANG_LABELS[lang]}">'
        f'{language_links(paths, lang)}</nav></details>'
    )


def alternates(paths):
    return '\n'.join(
        f'<link rel="alternate" href="{SITE}{path}" hreflang="{code}">'
        for code, path in (*paths.items(), ('x-default', paths['ru']))
    )
