import assert from 'node:assert/strict';
import { test } from 'node:test';

import { orderTotal } from '../src/total.js';

test('sums lines', () => {
  assert.equal(orderTotal([{ priceCents: 250, qty: 2 }, { priceCents: 100, qty: 1 }]), 600);
});
