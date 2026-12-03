import assert from 'node:assert/strict';
import test from 'node:test';
import { movementCsv, readRegister, recordMovement, serializeRegister, stockFixture, stockStatus } from '../docs/inventory.mjs';

test('exports the most recent 200 verified movements in chronological order', () => {
  const saved = serializeRegister(Array.from({ length: 201 }, () => ({ sku: 'BX-104', direction: 'in', units: 1 })));
  const lines = movementCsv(readRegister(saved).movements).trimEnd().split('\r\n');
  assert.equal(lines.length, 201);
  assert.equal(lines[0], 'sku,direction,units,quantity_after');
  assert.equal(lines[1], 'BX-104,in,1,20');
  assert.equal(lines.at(-1), 'BX-104,in,1,219');
});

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

test('replays the entire saved journal through the stock rules', () => {
  const opening = readRegister(null);
  assert.deepEqual(opening, { stock: stockFixture(), movements: [] });
  let stock = opening.stock;
  const movements = [];
  for (let i = 0; i < 10; i += 1) {
    const result = recordMovement(stock, { sku: 'BX-104', direction: 'in', units: 1 });
    stock = result.stock;
    movements.push(result.movement);
  }
  const issue = recordMovement(stock, { sku: 'BX-104', direction: 'out', units: 23 });
  movements.push(issue.movement);
  const saved = serializeRegister(movements);
  assert.deepEqual(JSON.parse(saved).movements.at(-1), { sku: 'BX-104', direction: 'out', units: 23 });
  assert.deepEqual(readRegister(saved), { stock: issue.stock, movements });
  assert.equal(stockStatus(readRegister(saved).stock[0]), 'Reorder');
});

test('rejects malformed, unsupported and invalid saved movements', () => {
  assert.throws(() => readRegister('{'), SyntaxError);
  for (const data of [null, { version: 2, movements: [] }, { version: 1, movements: {} }]) {
    assert.throws(() => readRegister(JSON.stringify(data)), /Invalid register format/);
  }
  const receipt = { sku: 'BX-104', direction: 'in', units: 3 };
  for (const [entry, error] of [
    [null, /Invalid movement format/],
    [{ ...receipt, quantity: 10 }, /Invalid movement format/],
    [{ ...receipt, sku: 'missing' }, /Choose a stock item/],
    [{ ...receipt, direction: 'return' }, /Choose stock in or stock out/],
    [{ ...receipt, units: 0 }, /Enter a whole number/],
    [{ ...receipt, direction: 'out', units: 22 }, /Only 21 units/],
  ]) {
    assert.throws(() => readRegister(JSON.stringify({ version: 1, movements: [receipt, entry] })), error);
  }
});
