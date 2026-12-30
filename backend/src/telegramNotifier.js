const SOURCE_LABELS = {
  'estimate-form': 'Калькулятор сметы',
  'consultation-form': 'Консультация',
  'complex-form': 'Комплексный ремонт',
  'commercial-form': 'Коммерческая недвижимость',
  'licenses-form': 'Лицензии и документы'
};

const LANGUAGE_LABELS = {
  ru: 'Русский',
  uk: 'Украинский',
  en: 'Английский',
  es: 'Испанский'
};

const areas = new Map([['50','до 50 м²'], ['100','50–100 м²'], ['150','100–150 м²'], ['200','150–200 м²'], ['200+','более 200 м²']]);

const FIELD_LABELS = {
  name: 'Имя',
  phone: 'Телефон',
  object_type: 'Тип объекта',
  object_area: 'Площадь',
  works: 'Виды работ',
  'Ваше имя': 'Имя',
  'Su nombre': 'Имя',
  "Ваше ім'я": 'Имя',
  '+34': 'Телефон'
};

const FIELD_VALUE_LABELS = {
  apartment: 'Квартира',
  house: 'Дом',
  commercial: 'Коммерция',
  demolition: 'Демонтаж',
  electro: 'Электрика',
  plumbing: 'Сантехника',
  plastering: 'Отделка',
  cosmetic: 'Косметический ремонт',
  turnkey: 'Под ключ'
};

function formatLeadDate(value) {
  return new Intl.DateTimeFormat('ru-RU', {
    timeZone: 'Europe/Madrid',
    day: '2-digit',
    month: '2-digit',
    year: 'numeric',
    hour: '2-digit',
    minute: '2-digit'
  }).format(value);
}

function humanizeValue(value) {
  if (value === null || value === undefined) return '-';
  const raw = String(value).trim();
  return FIELD_VALUE_LABELS[raw] || raw;
}

function formatFieldValue(value) {
  if (Array.isArray(value)) return value.map(humanizeValue).join(', ');
  return humanizeValue(value);
}

function getSourceLabel(source) {
  return SOURCE_LABELS[source] || source || 'Неизвестный источник';
}

function getLanguageLabel(language) {
  return LANGUAGE_LABELS[language] || language || '-';
}

function getFieldLabel(key) {
  return FIELD_LABELS[key] || key;
}

function measurementSummary(pageUrl, m) {
  if (m?.route !== 'js') return ['Источник не определён. Данные измерения отсутствуют.'];
  let query;
  try { query = new URL(pageUrl).searchParams; } catch { query = new URLSearchParams(); }
  const click = m.ads && ['gclid','gbraid','wbraid'].some(k => query.get(k));
  const campaign = m.ads && query.get('utm_campaign');
  const term = m.ads && query.get('utm_term');
  const source = m.ads && query.get('utm_source');
  const clean = v => v.replace(/[\r\n\t]/g, ' ').slice(0,100);
  const channel = click ? 'Есть метка рекламного клика Google' :
    source ? 'UTM ' + clean(source) : m.googleSearch ? 'Переход с Google, канал не подтверждён' : 'Не определён';
  return [
    'Источник: ' + channel,
    ...(campaign ? ['Кампания: ' + clean(campaign)] : []),
    ...(term ? ['Ключ: ' + clean(term)] : []),
    m.choice ? 'Согласие: GA4 ' + (m.analytics ? 'да' : 'нет') + ', Ads ' + (m.ads ? 'да' : 'нет') : 'Согласие не выбрано',
    'GTM при отправке: ' + ({loaded:'скрипт загружен',pending:'загружается',failed:'ошибка загрузки',off:'выключен'}[m.tag] || 'нет сведений')
  ];
}

function buildTelegramLeadMessage({ measurement, leadId, source, pageUrl, language, submittedAt, createdAt, fields }) {
  const lines = [
    `📥 Новая заявка #${leadId}`,
    `🧩 Тип заявки: ${getSourceLabel(source)}`,
    `🌐 Язык сайта: ${getLanguageLabel(language)}`,
    `🔗 Страница: ${pageUrl?.split(/[?#]/)[0] || '-'}`,
    ...measurementSummary(pageUrl, measurement),
    `🕒 Время отправки: ${formatLeadDate(submittedAt)}`,
    `💾 Время сохранения: ${formatLeadDate(createdAt)}`,
    '',
    '📋 Данные клиента:'
  ];

  for (const [key, value] of Object.entries(fields)) {
    const label = getFieldLabel(key);
    const icon = label === 'Телефон' ? '📞' : label === 'Имя' ? '👤' : '▪️';
    const display = key === 'object_area' ? areas.get(String(value)) : null;
    lines.push(`${icon} ${label}: ${display || formatFieldValue(value)}`);
  }

  const text = lines.join('\n');
  return text.length > 3800 ? `${text.slice(0, 3800)}\n…` : text;
}

export function createTelegramNotifier({ botToken, chatId }) {
  if (!botToken) throw new Error('TELEGRAM_BOT_TOKEN is required');
  if (!chatId) throw new Error('TELEGRAM_CHAT_ID is required');

  return {
    async sendLead(data) {
      const messageText = buildTelegramLeadMessage(data);
      const response = await fetch(`https://api.telegram.org/bot${botToken}/sendMessage`, {
        method: 'POST',
        signal: AbortSignal.timeout(10000),
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          chat_id: chatId,
          text: messageText
        })
      });

      const payload = await response.json().catch(() => ({}));
      if (!response.ok || !payload.ok) {
        throw new Error(`Telegram send failed (${response.status}): ${payload.description || 'unknown error'}`);
      }
    }
  };
}
