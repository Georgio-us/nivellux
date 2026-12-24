(() => {
  'use strict';
  const container = 'GTM-NWK2FB2N';
  const locale = document.documentElement.lang;
  const copy = {
    es: ['Configuración de cookies', 'Usamos cookies opcionales para medir las visitas y las solicitudes de presupuesto con Google Analytics y Google Ads.', 'Analítica', 'Medición publicitaria', 'Aceptar todas', 'Rechazar todas', 'Guardar selección', 'Privacidad'],
    en: ['Cookie settings', 'We use optional cookies to measure visits and quote requests with Google Analytics and Google Ads.', 'Analytics', 'Ad measurement', 'Accept all', 'Reject all', 'Save selection', 'Privacy'],
    ru: ['Настройки cookies', 'С вашего согласия мы используем cookies для анализа посещений и заявок через Google Analytics и Google Ads.', 'Аналитика', 'Оценка рекламы', 'Принять все', 'Отклонить все', 'Сохранить выбор', 'Конфиденциальность'],
    uk: ['Налаштування cookies', 'За вашою згодою ми використовуємо cookies для аналізу відвідувань і заявок через Google Analytics і Google Ads.', 'Аналітика', 'Оцінка реклами', 'Прийняти всі', 'Відхилити всі', 'Зберегти вибір', 'Конфіденційність']
  };
  const t = copy[locale] || copy.en;
  const preference = 'nl-consent-v1';
  const attribution = 'nl-campaign';
  let choice;
  try {
    const saved = JSON.parse(localStorage.getItem(preference));
    if (saved?.expires > Date.now()) choice = saved;
  } catch {}
  const layer = window.dataLayer ||= [];
  function gtag() { layer.push(arguments); }
  function permissions(analytics, ads) {
    return {
      analytics_storage: analytics ? 'granted' : 'denied',
      ad_storage: ads ? 'granted' : 'denied',
      ad_user_data: ads ? 'granted' : 'denied',
      ad_personalization: 'denied'
    };
  }
  gtag('consent', 'default', permissions(false, false));
  let loaded = false;
  function apply() {
    const analytics = choice?.analytics === true;
    const ads = choice?.ads === true;
    gtag('consent', 'update', permissions(analytics, ads));
    layer.push({ nl_analytics: String(analytics), nl_ads: String(ads) });
    if (!ads) {
      try { sessionStorage.removeItem(attribution); } catch {}
    }
    if (!analytics && !ads) return;
    if (!loaded && /^GTM-[A-Z0-9]+$/.test(container)) {
      loaded = true;
      layer.push({ 'gtm.start': Date.now(), event: 'gtm.js' });
      const script = document.createElement('script');
      script.async = true;
      script.src = 'https://www.googletagmanager.com/gtm.js?id=' + container;
      document.head.append(script);
    }
    if (analytics) layer.push({event:'nl_analytics_ready'});
    if (ads) layer.push({event:'nl_ads_ready'});
  }

  const allowed = ['utm_source','utm_medium','utm_campaign','utm_content','utm_term','utm_id','gclid','gbraid','wbraid'];
  function leadUrl() {
    const url = new URL(location.pathname, location.origin);
    if (choice?.ads !== true) return url.href;
    const query = new URLSearchParams(location.search);
    const fresh = allowed.some(key => query.has(key));
    let source = query;
    try {
      if (!fresh) source = new URLSearchParams(sessionStorage.getItem(attribution) || '');
    } catch {}
    for (const key of allowed) {
      const value = source.get(key);
      if (value) url.searchParams.set(key, value.slice(0, 250));
    }
    if (fresh) {
      try { sessionStorage.setItem(attribution, url.search); } catch {}
    }
    return url.href;
  }
  window.nlLeadUrl = leadUrl;
  function measure(event, data = {}) {
    if (choice?.ads === true || choice?.analytics === true) {
      layer.push({ event, ...data, site_language: locale });
    }
  }
  window.nlMeasure = measure;
  document.addEventListener('click', e => {
    const link = e.target.closest('a[href]');
    if (!link) return;
    if (link.protocol === 'tel:') measure('phone_click');
    if (link.protocol === 'https:' && ['wa.me','api.whatsapp.com'].includes(link.hostname)) measure('whatsapp_click');
  }, true);
  apply();
  leadUrl();
  window.addEventListener('pageshow', event => {
    if (!event.persisted) return;
    try {
      const saved = JSON.parse(localStorage.getItem(preference));
      if (saved?.expires !== choice?.expires || saved?.expires <= Date.now()) location.reload();
    } catch {}
  });

  const panel = document.createElement('section');
  panel.className = 'nl-consent';
  panel.setAttribute('aria-label', t[0]);
  panel.innerHTML = `<p>${t[1]} <a href="/${locale}/privacy/">${t[7]}</a></p>
    <div><label><input type="checkbox"> ${t[2]}</label><label><input type="checkbox"> ${t[3]}</label></div>
    <div><button>${t[4]}</button><button>${t[5]}</button><button>${t[6]}</button></div>`;
  const [analytics, ads] = panel.querySelectorAll('input');
  const [accept, reject, save] = panel.querySelectorAll('button');
  const settings = document.createElement('button');
  settings.textContent = t[0];
  settings.className = 'nl-cookie-settings';
  document.querySelector('.nl-footer-legal')?.append(settings);
  document.body.append(panel);
  function open() {
    analytics.checked = !!choice?.analytics;
    ads.checked = !!choice?.ads;
    panel.hidden = false;
  }
  settings.onclick = () => { open(); analytics.focus(); };
  function store(a, b) {
    const previous = choice;
    choice = {analytics:a, ads:b, expires:Date.now() + 180 * 86400000};
    let persisted = false;
    try { localStorage.setItem(preference, JSON.stringify(choice)); persisted = true; } catch {}
    panel.hidden = true;
    if (loaded && persisted && (previous.analytics !== a || previous.ads !== b)) {
      gtag('consent','update',permissions(a,b));
      location.reload();
    } else if (!loaded || previous.analytics !== a || previous.ads !== b) {
      apply();
      leadUrl();
    }
  }
  accept.onclick = () => store(true,true);
  reject.onclick = () => store(false,false);
  save.onclick = () => store(analytics.checked,ads.checked);
  panel.hidden = !!choice;
})();
