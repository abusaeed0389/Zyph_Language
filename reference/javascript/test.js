'use strict';
const assert = require('assert');
const fs = require('fs');
const path = require('path');
const Zyph = require('./zyph.js');

const V = JSON.parse(fs.readFileSync(path.join(__dirname, '..', '..', 'spec', 'test-vectors.json'), 'utf8'));
let passed = 0;
function test(name, fn) { fn(); passed++; }

test('spec version', () => assert.strictEqual(V.spec_version, Zyph.VERSION));

V.encode.forEach(row => test('encode: ' + row.name, () => {
  assert.strictEqual(Zyph.encode(row.input), row.spaced);
  assert.strictEqual(Zyph.encode(row.input, { compact: true }), row.compact);
}));

V.decode.forEach(row => ['lower', 'title', 'upper'].forEach(c => test('decode: ' + row.name + ' [' + c + ']', () => {
  const r = Zyph.decode(row.input, { case: c });
  assert.strictEqual(r.text, row[c]);
  assert.strictEqual(r.unmatched, row.unmatched);
})));

test('table is a bijection', () => {
  const codes = Object.keys(Zyph.MAP).map(k => Zyph.MAP[k]);
  assert.strictEqual(codes.length, 26);
  assert.strictEqual(new Set(codes).size, 26);
  assert.ok(codes.indexOf(Zyph.SPACE_CODE) < 0);
});

['Hello World', 'ami valo achi', 'Call 911 [now]!', 'line one\nline two', 'a  b'].forEach(s =>
  [false, true].forEach(compact => test('roundtrip: ' + JSON.stringify(s), () => {
    assert.strictEqual(Zyph.decode(Zyph.encode(s, { compact })).text, s.toLowerCase());
  })));

console.log('ok - ' + passed + ' checks passed');
