const fixture = [
  ['BX-104', 'Archive boxes', 'Storage', 18, 10],
  ['CL-208', 'Clipboard packs', 'Desk supplies', 7, 8],
  ['LB-315', 'Box label rolls', 'Packaging', 32, 12],
  ['PC-429', 'Packing cards', 'Packaging', 0, 6],
  ['PP-507', 'Printer paper', 'Desk supplies', 26, 10],
];

export const stockFixture = () => fixture.map(([sku, name, category, quantity, reorderAt]) =>
  ({ sku, name, category, quantity, reorderAt }));

export function stockStatus(record) {
  if (record.quantity === 0) return 'Out of stock';
  return record.quantity <= record.reorderAt ? 'Reorder' : 'In stock';
}

export function recordMovement(stock, { sku, direction, units }) {
  const item = stock.find(record => record.sku === sku);
  if (!item) throw new RangeError('Choose a stock item.');
  if (!['in', 'out'].includes(direction)) throw new RangeError('Choose stock in or stock out.');
  if (!Number.isSafeInteger(units) || units < 1 || units > 999) {
    throw new RangeError('Enter a whole number from 1 to 999.');
  }
  const quantity = item.quantity + (direction === 'in' ? units : -units);
  if (quantity < 0) throw new RangeError(`Only ${item.quantity} units are on hand. Enter a smaller stock-out movement.`);
  if (quantity > 9999) throw new RangeError('The resulting stock exceeds the demo limit of 9,999 units.');
  return {
    stock: stock.map(record => record === item ? { ...record, quantity } : record),
    movement: { sku, name: item.name, direction, units, quantity },
  };
}

export function readRegister(saved) {
  let stock = stockFixture();
  const movements = [];
  if (saved === null) return { stock, movements };

  const data = JSON.parse(saved);
  if (data?.version !== 1 || !Array.isArray(data.movements) || Object.keys(data).length !== 2) {
    throw new TypeError('Invalid register format.');
  }
  for (const entry of data.movements) {
    if (!entry || Object.keys(entry).length !== 3) throw new TypeError('Invalid movement format.');
    const result = recordMovement(stock, entry);
    stock = result.stock;
    movements.push(result.movement);
  }
  return { stock, movements };
}

export function serializeRegister(movements) {
  return JSON.stringify({ version: 1, movements: movements.map(({ sku, direction, units }) => ({ sku, direction, units })) });
}

export const MOVEMENT_EXPORT_LIMIT = 200;

export function movementCsv(movements) {
  // Movement fields are validated fixture identifiers, directions or whole numbers.
  const rows = movements.slice(-MOVEMENT_EXPORT_LIMIT).map(({ sku, direction, units, quantity }) => [sku, direction, units, quantity].join(','));
  return ['sku,direction,units,quantity_after', ...rows, ''].join('\r\n');
}
