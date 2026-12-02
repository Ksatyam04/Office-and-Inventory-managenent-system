import assert from 'node:assert/strict';
import test from 'node:test';
import { stockFixture, recordMovement, stockStatus } from '../docs/inventory.mjs';

test('records real stock changes and recalculates status without mutating the source', () => {
  const before = stockFixture();
  const issued = recordMovement(before, { sku: 'BX-104', direction: 'out', units: 12 });
  assert.equal(before[0].quantity, 18);
  assert.equal(issued.stock[0].quantity, 6);
  assert.equal(stockStatus(issued.stock[0]), 'Reorder');
  const restocked = recordMovement(issued.stock, { sku: 'BX-104', direction: 'in', units: 22 });
  assert.equal(restocked.movement.quantity, 28);
  assert.equal(stockStatus(restocked.stock[0]), 'In stock');
});

test('prevents negative inventory and invalid movements', () => {
  const stock = stockFixture();
  assert.equal(stockStatus(stock.find(item => item.sku === 'PC-429')), 'Out of stock');
  assert.throws(() => recordMovement(stock, { sku: 'PC-429', direction: 'out', units: 1 }), /Only 0 units/);
  for (const units of [0, -1, 1000, 1.1, NaN]) {
    assert.throws(() => recordMovement(stock, { sku: 'BX-104', direction: 'in', units }), /Enter a whole number/);
  }
  assert.throws(() => recordMovement(stock, { sku: 'bad', direction: 'in', units: 1 }), /Choose a stock item/);
});
