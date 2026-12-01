'use strict';
const assert = require('node:assert/strict');
const {load, valid} = require('../web/progress.js');
const key = 'claude-foundations-progress-v1';
for (const raw of ['{bad json', '{"version":2,"lessons":{}}', '{"version":1,"lessons":[]}', '{"version":1,"lessons":{"one":[]}}', '{"version":1,"lessons":{"one":{"complete":"yes"}}}']) {
  let bytes = raw;
  const storage = {getItem: () => bytes, setItem: (_, value) => { bytes = value; }};
  const store = load(storage, key);
  assert.equal(store.blocked, true);
  assert.equal(store.raw, raw);
  store.state.lessons.one = {complete: true};
  assert.equal(store.save(), false);
  assert.equal(bytes, raw);
  assert.equal(store.reset(false), false);
  assert.equal(bytes, raw);
  assert.equal(store.reset(true), true);
  assert.deepEqual(JSON.parse(bytes), {version: 1, lessons: {}});
  assert.equal(store.blocked, false);
}
const disabled = load({getItem: () => { throw Error('disabled'); }, setItem: () => { throw Error('disabled'); }}, key);
assert.equal(disabled.blocked, true);
assert.equal(disabled.save(), false);
assert.equal(disabled.reset(true), false);
assert.equal(disabled.blocked, true);
assert.equal(valid({version: 1, lessons: {one: {quiz: {score: 2, total: 1}}}}), false);
assert.equal(valid({version: 1, lessons: {one: {answers: []}}}), false);
assert.equal(valid({version: 1, lessons: {}, resume: {lesson: 'one', action: 'Next step'}}), true);
console.log('Progress: corrupt/unsupported/array maps preserved, explicit recovery and disabled-storage failures passed');
