import { migration, insertLead, measurementFor, deliverPending } from './leadDelivery.js';
import 'dotenv/config';
import { nativeEstimate, receipt } from './nativeEstimate.js';
import express from 'express';
import cors from 'cors';
import pg from 'pg';
import { createTelegramNotifier } from './telegramNotifier.js';

const { Pool } = pg;

const PORT = Number(process.env.PORT || 3000);
const DATABASE_URL = process.env.DATABASE_URL;
const TELEGRAM_BOT_TOKEN = process.env.TELEGRAM_BOT_TOKEN;
const TELEGRAM_CHAT_ID = process.env.TELEGRAM_CHAT_ID;
const ALLOWED_ORIGINS = String(process.env.CORS_ORIGIN || '*')
  .split(',')
  .map((v) => v.trim())
  .filter(Boolean);

if (!DATABASE_URL) {
  throw new Error('DATABASE_URL is required');
}
if (!TELEGRAM_BOT_TOKEN) {
  throw new Error('TELEGRAM_BOT_TOKEN is required');
}
if (!TELEGRAM_CHAT_ID) {
  throw new Error('TELEGRAM_CHAT_ID is required');
}

const telegramNotifier = createTelegramNotifier({
  botToken: TELEGRAM_BOT_TOKEN,
  chatId: TELEGRAM_CHAT_ID
});

const shouldUseSSL =
  process.env.PG_SSL === 'true' ||
  (!process.env.PG_SSL && !/localhost|127\.0\.0\.1/.test(DATABASE_URL));

const pool = new Pool({
  connectionString: DATABASE_URL,
  ssl: shouldUseSSL ? { rejectUnauthorized: false } : false
});

async function ensureSchema() {
  await pool.query(`
    CREATE TABLE IF NOT EXISTS leads (
      id BIGSERIAL PRIMARY KEY,
      source TEXT NOT NULL,
      page_url TEXT,
      language VARCHAR(16),
      submitted_at TIMESTAMPTZ,
      fields JSONB NOT NULL,
      created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
    );
  `);
}

function validateLead(body) {
  if (!body || typeof body !== 'object') return 'Invalid JSON body';
  if (!body.source || typeof body.source !== 'string') return 'source is required';
  if (!body.fields || typeof body.fields !== 'object' || Array.isArray(body.fields)) {
    return 'fields must be an object';
  }
  return null;
}

const app = express();
app.use(express.json({ limit: '1mb' }));
app.use(
  cors({
    origin(origin, callback) {
      if (!origin || ALLOWED_ORIGINS.includes('*') || ALLOWED_ORIGINS.includes(origin)) {
        return callback(null, true);
      }
      return callback(new Error('CORS origin denied'));
    }
  })
);

app.get('/health', async (_req, res) => {
  try {
    await pool.query('SELECT 1');
    res.json({ ok: true, leadDelivery: 2 });
  } catch (err) {
    res.status(500).json({ ok: false, error: err.message });
  }
});

app.post('/api/leads', saveLead);
app.post('/api/leads/form/:lang', express.urlencoded({ extended: false, limit: '8kb', parameterLimit: 20 }), (req, res) => {
  const data = nativeEstimate(req.params.lang, req.body);
  if (!data) return receipt(res, req.params.lang, 400);
  req.body = data;
  return saveLead(req, res);
});

async function saveLead(req, res) {
  const error = validateLead(req.body);
  if (error) {
    return res.status(400).json({ ok: false, error });
  }

  const source = String(req.body.source || '').trim();
  const pageUrl = req.body.pageUrl ? String(req.body.pageUrl).trim() : null;
  const language = req.body.language ? String(req.body.language).trim() : null;
  const submittedAt = req.body.submittedAt ? new Date(req.body.submittedAt) : new Date();
  const fields = req.body.fields;

  try {
    const submissionId = typeof req.body.submissionId === 'string' &&
      /^[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-f0-9]{3}-[a-f0-9]{12}$/i.test(req.body.submissionId)
      ? req.body.submissionId : null;
    const measurement = measurementFor(req.body, Boolean(req.params.lang));
    const id = await insertLead(pool, {source, pageUrl, language, submittedAt, fields, measurement, submissionId});
    void flushNotifications();
    if (req.params.lang) return receipt(res, language, 200);
    return res.json({ ok: true, id });
  } catch (err) {
    console.error('[Lead API] Failed to process lead', err.code);
    if (req.params.lang) return receipt(res, language, 500);
    return res.status(500).json({ ok: false, error: 'Failed to process lead' });
  }
}

let flushing = false;
async function flushNotifications() {
  if (flushing) return;
  flushing = true;
  try {
    for (let count = 0; count < 10; count++) {
      if (!await deliverPending(pool, telegramNotifier)) break;
    }
  } catch (error) {
    console.error('[Telegram] queue error', error.code);
  } finally {
    flushing = false;
  }
}

await ensureSchema();
await pool.query(migration);
setInterval(flushNotifications, 15000).unref();
void flushNotifications();

app.listen(PORT, () => {
  console.log(`[Lead API] Listening on port ${PORT}`);
});
