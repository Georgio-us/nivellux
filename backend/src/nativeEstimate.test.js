import assert from 'node:assert/strict';
import test from 'node:test';
import { nativeEstimate, receipt } from './nativeEstimate.js';
import { createTelegramNotifier } from './telegramNotifier.js';

const fields = {name:'TEST',phone:'+34000000000',object_type:'house',object_area:'100',works:['cosmetic']};

test('Native estimate preserves the selected area and localises receipts', async () => {
  for (const language of ['ru','es','uk','en']) {
    const data = nativeEstimate(language, fields);
    assert.deepEqual(data.fields, fields);
    const res = {status(){return this},set(){return this},send(html){return html}};
    const html = receipt(res, language, 200);
    assert.ok(html.includes('lang="'+language+'"'));
    assert.ok(!html.includes(fields.phone));
  }
  assert.equal(nativeEstimate('es', {...fields,page:'turnkey'}).fields.works,'turnkey');
  assert.equal(nativeEstimate('es', {...fields,phone:''}),null);
  assert.equal(nativeEstimate('es',{...fields,object_area:'999'}),null);
  assert.equal(nativeEstimate('unknown',fields),null);
});

test('Notification contains the range and contact labels', async t => {
  const mock = t.mock.method(globalThis,'fetch',async () => new Response('{"ok":true}'));
  const notifier = createTelegramNotifier({botToken:'dummy',chatId:'dummy'});
  await notifier.sendLead({...nativeEstimate('es', fields),leadId:42,submittedAt:new Date(),createdAt:new Date()});
  const message = JSON.parse(mock.mock.calls[0].arguments[1].body).text;
  assert.match(message,/Площадь: 50–100 м²/);
  assert.match(message,/Телефон: \+34000000000/);
});
