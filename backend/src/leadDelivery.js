// Only new submissions enter the queue. Historical rows must never be replayed.
export const migration = `
  ALTER TABLE leads
    ADD COLUMN IF NOT EXISTS submission_id UUID,
    ADD COLUMN IF NOT EXISTS measurement JSONB,
    ADD COLUMN IF NOT EXISTS notify_at TIMESTAMPTZ,
    ADD COLUMN IF NOT EXISTS notify_attempts INT NOT NULL DEFAULT 0,
    ADD COLUMN IF NOT EXISTS notified_at TIMESTAMPTZ;
  CREATE UNIQUE INDEX IF NOT EXISTS leads_submission_id ON leads(submission_id);
`;

export function measurementFor(body, native) {
  if (native) return { route: 'html' };
  const m = body.measurement;
  if (!m || m.version !== 1) return { route: 'unknown' };
  return {
    route: 'js',
    analytics: m.analytics === true,
    ads: m.ads === true,
    choice: m.choice === true,
    tag: ['loaded', 'pending', 'failed', 'off'].includes(m.tag) ? m.tag : 'unknown',
    googleSearch: m.analytics === true && m.googleSearch === true
  };
}

export async function insertLead(pool, data) {
  const {source, pageUrl, language, submittedAt, fields, measurement, submissionId} = data;
  const result = await pool.query(`
    INSERT INTO leads (source,page_url,language,submitted_at,fields,measurement,submission_id,notify_at)
    VALUES ($1,$2,$3,$4,$5,$6,$7,NOW())
    ON CONFLICT (submission_id) DO NOTHING RETURNING id
  `, [source,pageUrl,language,submittedAt,fields,measurement,submissionId]);
  if (result.rows.length) return result.rows[0].id;
  // Separate statement sees the winning transaction after a concurrent retry.
  const prior = await pool.query('SELECT id FROM leads WHERE submission_id=$1', [submissionId]);
  return prior.rows[0].id;
}

export async function deliverPending(pool, notifier) {
  const {rows} = await pool.query(`
    UPDATE leads SET notify_attempts=notify_attempts+1, notify_at=NOW()+INTERVAL '2 minutes'
    WHERE id = (
      SELECT id FROM leads WHERE notify_at<=NOW() AND notified_at IS NULL
      ORDER BY notify_at,id FOR UPDATE SKIP LOCKED LIMIT 1
    )
    RETURNING id,source,page_url,language,submitted_at,created_at,fields,measurement,notify_attempts
  `);
  const lead = rows[0];
  if (!lead) return false;
  try {
    await notifier.sendLead({
      leadId: lead.id, source: lead.source, pageUrl: lead.page_url, language: lead.language,
      submittedAt: lead.submitted_at, createdAt: lead.created_at, fields: lead.fields,
      measurement: lead.measurement
    });
  } catch {
    const delay = Math.min(3600, 15 * 2 ** Math.min(lead.notify_attempts, 8));
    await pool.query(`UPDATE leads SET notify_at=NOW()+($2::integer * INTERVAL '1 second')
      WHERE id=$1 AND notified_at IS NULL`, [lead.id, delay]);
    console.warn('[Telegram] queued for retry', lead.id, lead.notify_attempts);
    return false;
  }
  await pool.query('UPDATE leads SET notified_at=NOW(),notify_at=NULL WHERE id=$1', [lead.id]);
  return true;
}
