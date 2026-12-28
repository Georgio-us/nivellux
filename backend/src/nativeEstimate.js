// Native HTML POST. Only render fixed strings, never submitted contact data.
const messages = {
  es: ['Solicitud recibida. Le llamaremos para concretar los trabajos.', 'Revise el nombre y el teléfono.', 'No pudimos confirmar el envío. Llámenos.', 'Volver a NIVELLUX'],
  en: ['Request received. We’ll call to discuss your renovation.', 'Please check your name and phone number.', 'We could not confirm delivery. Please call us.', 'Back to NIVELLUX'],
  ru: ['Заявка получена. Мы позвоним, чтобы обсудить ремонт.', 'Проверьте имя и телефон.', 'Не удалось подтвердить отправку. Позвоните нам.', 'Вернуться на сайт'],
  uk: ['Заявку отримано. Ми зателефонуємо, щоб обговорити ремонт.', 'Перевірте ім’я та телефон.', 'Не вдалося підтвердити надсилання. Зателефонуйте нам.', 'Повернутися на сайт']
};

export function nativeEstimate(language, body) {
  if (!Object.hasOwn(messages, language) || !body) return null;
  const {name, phone, object_area, object_type, works} = body;
  if (typeof name !== 'string' || !name.trim() || name.length > 100 ||
      typeof phone !== 'string' || !/^[+0-9 ().-]{7,30}$/.test(phone) ||
      phone.replace(/\D/g,'').length < 7 ||
      !['apartment','house','commercial'].includes(object_type) ||
      !['50','100','150','200','200+'].includes(object_area)) return null;
  const jobs = works === undefined ? [] : [works].flat();
  if (jobs.some(job => !['demolition','electro','plumbing','plastering','cosmetic','turnkey'].includes(job))) return null;
  const detail = language === 'es' && body.page === 'turnkey';
  return {
    source: 'estimate-form', language,
    pageUrl: 'https://nivellux.com/' + language + (detail ? '/services/turnkey-renovation/' : '/'),
    fields: {name: name.trim(), phone: phone.trim(), object_type, object_area, works: detail ? 'turnkey' : jobs}
  };
}

export function receipt(res, language, status) {
  const lang = Object.hasOwn(messages, language) ? language : 'es';
  const labels = messages[lang];
  const text = labels[status === 200 ? 0 : status === 400 ? 1 : 2];
  return res.status(status).set('Cache-Control', 'no-store').send(`<!doctype html>
<html lang="${lang}"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>NIVELLUX</title><style>body{margin:12vh auto;padding:24px;max-width:36rem;color:white;background:#181818;font:18px/1.5 system-ui}h1{font-size:1.55rem}a{color:#e9772b;display:block;padding:12px 0}</style>
<h1>${text}</h1><a href="tel:+34664791777">+34 664 791 777</a><a href="https://nivellux.com/${lang}/">${labels[3]}</a></html>`);
}
