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
  let tag = 'off';
  const refKey = 'nl-google-ref';
  let googleSearch = false;
  window.nlMeasurement = () => ({
    version: 1, choice: !!choice, analytics: choice?.analytics === true,
    ads: choice?.ads === true, tag, googleSearch
  });
  function apply() {
    const analytics = choice?.analytics === true;
    const ads = choice?.ads === true;
    gtag('consent', 'update', permissions(analytics, ads));
    layer.push({ nl_analytics: String(analytics), nl_ads: String(ads) });
    if (!ads) {
      try { sessionStorage.removeItem(attribution); } catch {}
    }
    if (analytics) {
      try {
        const ref = document.referrer && new URL(document.referrer);
        if (ref && ref.origin !== location.origin) {
          googleSearch = /^(www\.)?google\.(com|es|co\.uk|com\.ua)$/i.test(ref.hostname);
          sessionStorage.setItem(refKey, String(googleSearch));
        } else if (ref) {
          googleSearch = sessionStorage.getItem(refKey) === 'true';
        } else {
          sessionStorage.removeItem(refKey);
        }
      } catch {}
    } else {
      googleSearch = false;
      try { sessionStorage.removeItem(refKey); } catch {}
    }
    if (!analytics && !ads) { layer.push({nl_ec:null}); return; }
    if (!loaded && /^GTM-[A-Z0-9]+$/.test(container)) {
      loaded = true;
      layer.push({ 'gtm.start': Date.now(), event: 'gtm.js' });
      const script = document.createElement('script');
      tag = 'pending';
      script.onload = () => { tag = 'loaded'; };
      script.onerror = () => { tag = 'failed'; };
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
    if (choice?.ads !== true || choice.expires <= Date.now()) return url.href;
    const query = new URLSearchParams(location.search);
    const fresh = allowed.some(key => query.get(key));
    // Reuse a click only on the same visit, never for a new external entry.
    let internal = false;
    try { internal = new URL(document.referrer).origin === location.origin; } catch {}
    if (!internal && !fresh) {
      try { sessionStorage.removeItem(attribution); } catch {}
      return url.href;
    }
    let source = query;
    try {
      if (internal) {
        const saved = new URLSearchParams(sessionStorage.getItem(attribution) || '');
        if (!fresh) source = saved;
        else if (!['gclid','gbraid','wbraid','utm_source','utm_medium','utm_campaign','utm_id'].some(k => query.get(k))) {
          for (const [k,v] of query) saved.set(k,v);
          source = saved;
        }
      }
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
    if (choice?.expires > Date.now() && (choice.ads === true || choice.analytics === true)) {
      if (event === 'generate_lead' && !data.nl_ec) data = { ...data, nl_ec: null };
      try {
        layer.push({ event, ...data, site_language: locale });
      } finally {
        if (data.nl_ec) layer.push({ nl_ec: null });
      }
    }
  }
  window.nlMeasure = measure;
  // Only the matching form script registers support for the optional checkbox.
  let enhancedEnabled = false;
  const optInText = {
    es: 'Opcional. Acepto que NIVELLUX comparta con Google Ads el hash de mi teléfono para medir qué anuncios generan solicitudes.',
    en: 'Optional. I allow NIVELLUX to share a hash of my phone number with Google Ads to measure which ads generate enquiries.',
    ru: 'Необязательно. Разрешаю NIVELLUX передать Google Ads хеш моего телефона, чтобы определить, какие объявления приводят к заявкам.',
    uk: 'Необов’язково. Дозволяю NIVELLUX передати Google Ads хеш мого телефону, щоб визначити, які оголошення приводять до заявок.'
  };
  function advertisingAllowed() {
    try {
      const current = JSON.parse(localStorage.getItem(preference));
      return choice?.ads === true && current?.ads === true && current.expires > Date.now();
    } catch { return false; }
  }
  function offerMatching() {
    if (!enhancedEnabled || !advertisingAllowed() || !window.crypto?.subtle) return;
    for (const phone of document.querySelectorAll('form input[type="tel"]')) {
      const form = phone.form;
      const submit = form?.querySelector('button[type="submit"]');
      if (!submit || form.querySelector('[data-nl-match]')) continue;
      const label = document.createElement('label');
      label.style.cssText = 'display:flex;align-items:flex-start;gap:8px;font-size:13px;line-height:1.45;text-align:left';
      const box = document.createElement('input');
      box.type = 'checkbox';
      box.autocomplete = 'off';
      box.dataset.nlMatch = 'v1';
      box.style.cssText = 'appearance:auto;flex:none;width:17px;height:17px;margin:1px 0;padding:0';
      label.append(box, optInText[locale] || optInText.en);
      submit.before(label);
      phone.addEventListener('input', () => { box.checked = false; });
      window.addEventListener('pageshow', () => { box.checked = false; });
    }
  }
  window.nlEnableMatching = () => {
    enhancedEnabled = true;
    offerMatching();
  };
  window.nlPrepareMatch = form => {
    if (!enhancedEnabled || !advertisingAllowed()) return;
    const box = form.querySelector('[data-nl-match]');
    if (!box?.checked) return;
    const phone = form.querySelector('input[type="tel"]');
    const original = phone.value;
    let number = original.replace(/[\s().-]/g, '').replace(/^00/, '+');
    if (/^[6789]\d{8}$/.test(number)) number = '+34' + number;
    if (!/^\+[1-9]\d{10,14}$/.test(number)) return;
    return async () => {
      const bytes = await window.crypto.subtle.digest('SHA-256', new TextEncoder().encode(number));
      if (!box.checked || original !== phone.value || !advertisingAllowed()) return;
      box.checked = false;
      return Array.from(new Uint8Array(bytes), x => x.toString(16).padStart(2, '0')).join('');
    };
  };
  document.addEventListener('click', e => {
    const link = e.target.closest('a[href]');
    if (!link) return;
    if (link.protocol === 'tel:') measure('phone_click');
    if (link.protocol === 'https:' && ['wa.me','api.whatsapp.com'].includes(link.hostname)) measure('whatsapp_click');
  }, true);
  window.addEventListener('storage', event => {
    if (event.key !== preference && event.key !== null) return;
    const previous = choice;
    try { choice = JSON.parse(localStorage.getItem(preference)); } catch { choice = null; }
    if (!(choice?.expires > Date.now())) choice = null;
    if (previous?.ads === choice?.ads && previous?.analytics === choice?.analytics) return;
    apply();
    leadUrl();
  });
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
      offerMatching();
    }
  }
  accept.onclick = () => store(true,true);
  reject.onclick = () => store(false,false);
  save.onclick = () => store(analytics.checked,ads.checked);
  panel.hidden = !!choice;
})();
