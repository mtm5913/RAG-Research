import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import vm from 'node:vm';
import test from 'node:test';

// Load the actual browser script without starting a browser/provider request.
const context = vm.createContext({
  document: { querySelector: () => ({ addEventListener() {} }), querySelectorAll: () => [] },
  fetch: () => new Promise(() => {})
});
vm.runInContext(readFileSync(new URL('./web/app.js', import.meta.url), 'utf8'), context);
function classify(data) {
  context.input = data;
  return JSON.parse(JSON.stringify(vm.runInContext('evidencePlan(input)', context)));
}
const passages = ['PHOTO-05-C01', 'PHOTO-05-C02', 'PHOTO-05-C03', 'PHOTO-06-C02'].map(source_id => ({source_id}));

test('supported answer separates cited night-sky passages from uncited waterfall', () => {
  const result = classify({status:'generated', answer:'Equipment [PHOTO-05-C01]. Settings [PHOTO-05-C02]. Focus [PHOTO-05-C03].', passages});
  assert.deepEqual(result.cited.map(p => p.source_id), passages.slice(0,3).map(p => p.source_id));
  assert.deepEqual(result.candidates.map(p => p.source_id), ['PHOTO-06-C02']);
});
test('refusal never labels candidates as cited support even if its text mentions IDs', () => {
  const result = classify({status:'insufficient_evidence', answer:'[PHOTO-05-C02] cannot answer this.', passages});
  assert.equal(result.refused, true); assert.deepEqual(result.cited, []); assert.deepEqual(result.candidates, passages);
});
test('both supported citation formats work without duplicating repeated citations', () => {
  const result = classify({status:'generated', answer:'【PHOTO-05-C02】 [PHOTO-05-C02]', passages});
  assert.deepEqual(result.cited.map(p => p.source_id), ['PHOTO-05-C02']);
});
test('an unknown citation cannot turn an unrelated returned passage into cited evidence', () => {
  const result = classify({status:'generated', answer:'[PHOTO-99-C01]', passages});
  assert.deepEqual(result.cited, []); assert.deepEqual(result.candidates, passages);
});
test('missing status is treated as no supported answer', () => {
  assert.equal(classify({answer:'[PHOTO-05-C02]', passages}).cited.length, 0);
});
test('empty retrieval produces no cited or candidate passages', () => {
  assert.deepEqual(classify({status:'generated', answer:'No evidence.'}), {refused:false,cited:[],candidates:[]});
});
