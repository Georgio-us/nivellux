import {test} from 'node:test';
import assert from 'node:assert/strict';
import {measurementFor, deliverPending} from './leadDelivery.js';
import {createTelegramNotifier} from './telegramNotifier.js';

test('No marketing fields on native fallback, no inferred consent for legacy clients', () => {
  assert.deepEqual(measurementFor({}, true), {route:'html'});
  assert.deepEqual(measurementFor({}, false), {route:'unknown'});
  const data = measurementFor({measurement:{version:1, ads:'true', googleSearch:true, tag:'bad'}},false);
  assert.equal(data.ads,false);
  assert.equal(data.googleSearch,false);
  assert.equal(data.tag,'unknown');
});

test('Database ID is visible, raw click IDs and private URL parameters stay out of chat', async t => {
  const mock = t.mock.method(globalThis,'fetch',async () => new Response('{"ok":true}'));
  const notifier = createTelegramNotifier({botToken:'dummy',chatId:'dummy'});
  await notifier.sendLead({leadId:42,fields:{},measurement:{route:'js',choice:true,ads:true,tag:'loaded'},
    pageUrl:'https://nivellux.com/es/?gclid=private-id&utm_campaign=search&arbitrary=private',
    submittedAt:new Date(),createdAt:new Date()});
  const message = JSON.parse(mock.mock.calls[0].arguments[1].body).text;
  assert.match(message,/#42/);
  assert.match(message,/рекламного клика Google/);
  assert.match(message,/Кампания: search/);
  assert.doesNotMatch(message,/private/);
});

test('Transient Telegram failure schedules a retry instead of failing a saved lead',async () => {
  const queries=[];
  const pool={async query(sql,params){ queries.push([sql,params]); return {rows:[{id:12,notify_attempts:1}]}; }};
  assert.equal(await deliverPending(pool,{async sendLead(){throw Error('offline')}}),false);
  assert.match(queries[1][0],/SET notify_at/);
  assert.deepEqual(queries[1][1],[12,30]);
});
