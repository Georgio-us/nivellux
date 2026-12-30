"""Shared footer and estimate icon for all page templates."""

from html import escape
from price_guides import price_nav
from site_copy import copy, detail_copy
from site_languages import EN_CALL, EN_PHONE, language_links

FOOTER_STYLE = '<link rel="stylesheet" href="/site-footer.css?v=2"><script defer src="/site-measurement.js?v=2"></script>'
CALCULATOR = """<svg class="nl-calculator" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="2" width="16" height="20" rx="2.5"/><path d="M7.5 6h9v3h-9zM8 13h.2M12 13h.2M16 13h.2M8 17h.2M12 17h.2M16 17h.2"/></svg>"""
COUNTRIES = {'ru': 'Испания', 'uk': 'Іспанія', 'es': 'España', 'en': 'Spain'}


def footer(lang, paths):
    labels = copy[lang]
    details = detail_copy[lang]
    home = f'/{lang}/'
    links = ''.join(
        f'<a href="{home}#{section}">{escape(label)}</a>'
        for section, label in zip(('services', 'portfolio', 'process', 'contact', 'faq'),
                                  [*labels['nav'], labels['faq']])
    )
    return f"""<footer class="nl-footer">
  <div class="nl-footer-inner">
    <div class="nl-footer-grid">
      <div class="nl-footer-brand">
        <a href="{home}" aria-label="NIVELLUX">NIVEL<span>LUX</span></a>
        <p>{escape(details['footer_desc'])}</p>
      </div>
      <nav aria-label="{escape(details['footer_nav'])}">
        <strong>{escape(details['footer_nav'])}</strong>
        {links}<a href="{home}blog/">{escape(labels['journal'])}</a>
      </nav>
      <div class="nl-footer-contact">
        <strong>{escape(details['footer_contacts'])}</strong>
        <a href="tel:+34664791777">+34 664 791 777</a>
        <a href="tel:{EN_PHONE.replace(' ', '')}"><span>{EN_CALL[lang]}<br>{EN_PHONE}</span></a>
        <a href="https://wa.me/34664791777" rel="noopener noreferrer" target="_blank">WhatsApp</a>
        <a href="mailto:nivellux.slu@gmail.com">nivellux.slu@gmail.com</a>
        <address>Plaça Num 71 Res Urb, 51A<br>Benicalap, 46025 València<br>{COUNTRIES[lang]}</address>
      </div>
      <nav class="nl-footer-langs" aria-label="{escape(details['footer_lang'])}">
        <strong>{escape(details['footer_lang'])}</strong>
        {language_links(paths, lang, compact=True)}
      </nav>
    </div>
    {price_nav() if lang == 'es' else ''}<div class="nl-footer-legal">
      <span>© 2026 NIVELLUX OBRAS S.L. · NIF B24746745</span>
      <a href="{home}privacy/">{escape(labels['privacy'])}</a>
      <span>{escape(labels['rights'])}</span>
    </div>
  </div>
</footer>"""
