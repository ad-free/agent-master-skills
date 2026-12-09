import assert from 'node:assert/strict';
import { test } from 'node:test';

import { discountPct, finalPrice } from '../src/pricing.js';

test('normal discount', () => {
  assert.equal(discountPct(10), 10);
});

test('cap', () => {
  assert.equal(discountPct(70), 50);
});

test('final price', () => {
  assert.equal(finalPrice(1000, 20), 800);
});
