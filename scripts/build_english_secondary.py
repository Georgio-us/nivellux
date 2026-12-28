from site_footer import footer, FOOTER_STYLE
"""Publish the English journal and privacy policy with reciprocal language links."""

from html import escape
import re
from english_articles import ARTICLES
from site_languages import LANGUAGES, SITE, HEADER_STYLE, header_phone, alternates, language_picker

PRIVACY = [
    ('Data controller', 'NIVELLUX OBRAS S.L. (tax ID B24746745), Plaça Num 71 Res Urb, 51A, Benicalap, 46025 València, Valencia. Email: nivellux.slu@gmail.com. Phone: +34 664 791 777.'),
    ('Data we collect', 'Your name, phone number, email address and any message you submit through the website forms.'),
    ('Purpose', 'To manage enquiries, prepare estimates, contact you about your enquiry and follow up on the service you requested.'),
    ('Legal basis', 'Your consent and steps you ask us to take before entering into a contract.'),
    ('Retention period', '12 months, or longer if required by law.'),
    ('Recipients', 'We use your data internally and in our customer relationship management system to manage clients and enquiries. We do not sell personal data to third parties.'),
    ('Cookies and analytics', 'The site may use cookies, Google Tag Manager, Google Analytics and advertising pixels, including Meta, to measure traffic and improve campaigns.'),
    ('Your rights', 'You can request access, correction, erasure or restriction of processing, or object to processing, by emailing nivellux.slu@gmail.com.'),
]
ALTERNATE_TAG = r'<link rel="alternate" href="' + re.escape(SITE) + r'(/[^"]*)" hreflang="([\w-]+)">'
HEADER = r'<header class="v4-secondary-header">.*?</header>'


def secondary_header(lang, paths):
    return (
        f'<header class="v4-secondary-header"><div class="v4-wrap"><a class="v4-secondary-logo" '
        f'href="/{lang}/" aria-label="NIVELLUX"><span>NIVEL</span>LUX</a>'
        f'<div class="nl-header-tools">{header_phone(lang)}{language_picker(paths, lang)}</div></div></header>'
    )


def shell(source, paths, title, description, main):
    head = source.split('</head>', 1)[0].replace('lang="es"', 'lang="en"')
    page_title = escape(title + ' | NIVELLUX')
    description = escape(description, quote=True)
    metadata_start = head.index('  <title>')
    metadata_end = head.index('  <link rel="stylesheet" href="/site-base.css">')
    head = head[:metadata_start] + f"""  <title>{page_title}</title>
  <meta name="description" content="{description}">
  <link rel="canonical" href="{SITE}{paths['en']}">
  {alternates(paths).replace(chr(10), chr(10) + '  ')}
  <meta property="og:title" content="{page_title}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="{SITE}{paths['en']}">
  <meta property="og:locale" content="en_GB">
""" + head[metadata_end:]
    head = head.replace(f'  {FOOTER_STYLE}\n', '')
    head = head.replace(f'  {HEADER_STYLE}\n', '')
    return head + f"""  {HEADER_STYLE}
  {FOOTER_STYLE}
</head>
<body class="v4-secondary">
  {secondary_header('en', paths)}
  {main}
  {footer('en', paths)}
</body>
</html>
"""


def build_secondary(root):
    back = '<a href="/en/" class="text-sm font-semibold text-brand-accent">Back to home</a>'
    articles = []
    entries = []
    for slug, article in ARTICLES.items():
        path = f'/en/blog/{slug}/'
        image = f'https://images.unsplash.com/{article["photo"]}?auto=format&fit=crop&w=1200&q=80'
        title = escape(article['title'])
        articles.append(f"""<article class="bg-white rounded-[32px] border border-gray-100 overflow-hidden">
        <div class="h-56 bg-cover bg-center" style="background-image:url('{image}');"></div>
        <div class="p-8"><h2 class="text-2xl font-bold mb-3">{title}</h2>
        <p class="text-gray-500 text-sm mb-6">{escape(article['description'])}</p>
        <a href="{path}" class="text-sm font-bold text-brand-dark" aria-label="{title}">Read guide</a></div></article>""")
        main = f"""<main class="container mx-auto px-6 max-w-4xl py-16">
    <a href="/en/blog/" class="text-sm font-semibold text-brand-accent">Back to renovation guides</a>
    <h1 class="text-4xl md:text-5xl font-bold mt-6 mb-4">{title}</h1>
    <p class="text-gray-500 mb-10"><time datetime="2026-04-21">21 April 2026</time></p>
    <article class="prose prose-lg max-w-none">{article['body']}
    <p><a href="/en/#estimate">Discuss your renovation with Nivellux</a></p></article>
  </main>"""
        entries.append((f'/es/blog/{article["source"]}/', path, article['title'], article['description'], main))

    entries.append(('/es/blog/', '/en/blog/', 'Renovation guides for Valencia',
                    'Practical guides to renovation costs, planning and buying property in Valencia.', f"""<main class="container mx-auto px-6 max-w-5xl py-16">
    {back}<h1 class="text-4xl font-bold mt-4 mb-4">Renovation guides</h1>
    <p class="text-gray-600 mb-10">Planning, budgeting and buying property in Valencia.</p>
    <div class="grid grid-cols-1 md:grid-cols-2 gap-8">{''.join(articles)}</div>
  </main>"""))
    policy = ''.join(f'<p><strong>{escape(label)}.</strong> {escape(value)}</p>' for label, value in PRIVACY)
    entries.append(('/es/privacy/', '/en/privacy/', 'Privacy policy', 'Privacy policy for NIVELLUX OBRAS S.L.', f"""<main class="container mx-auto px-6 max-w-4xl py-16">
    {back}<h1 class="text-4xl md:text-5xl font-bold mt-6 mb-8">Privacy policy</h1>
    <div class="space-y-4 text-gray-600 leading-relaxed">{policy}</div>
  </main>"""))

    for es_path, en_path, title, description, main in entries:
        source = (root / es_path.strip('/') / 'index.html').read_text()
        paths = {code: path for path, code in re.findall(ALTERNATE_TAG, source) if code not in ('x-default', 'en')}
        paths['en'] = en_path
        paths = {code: paths[code] for code in LANGUAGES}
        target = root / en_path.strip('/') / 'index.html'
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(shell(source, paths, title, description, main))

        aliases = [('ru', '/privacy/')] if en_path == '/en/privacy/' else []
        for lang, path in [(code, paths[code]) for code in LANGUAGES if code != 'en'] + aliases:
            target = root / path.strip('/') / 'index.html'
            page = target.read_text()
            page = re.sub(r'(?:  <link rel="alternate"[^\n]*\n)+',
                          lambda _: '  ' + alternates(paths).replace('\n', '\n  ') + '\n', page)
            page = page.replace(f'  {HEADER_STYLE}\n', '').replace('</head>', f'  {HEADER_STYLE}\n</head>')
            page = page.replace(f'  {FOOTER_STYLE}\n', '').replace('</head>', f'  {FOOTER_STYLE}\n</head>')
            page = re.sub(r'<footer\b.*?</footer>', lambda _: footer(lang, paths), page, flags=re.S)
            target.write_text(re.sub(HEADER, lambda _: secondary_header(lang, paths), page, flags=re.S))

    sitemap = root / 'sitemap.xml'
    existing = sitemap.read_text()
    urls = ['/en/', *(entry[1] for entry in entries)]
    for url in urls:
        line = f'  <url><loc>{SITE}{url}</loc></url>\n'
        existing = existing.replace(line, '').replace('</urlset>', line + '</urlset>')
    sitemap.write_text(existing)
