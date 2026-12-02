import { recordMovement, stockFixture, stockStatus } from './inventory.mjs';

const get = id => document.getElementById(id);
let stock = stockFixture();
const entries = [];

function element(tag, text, css) {
  const result = document.createElement(tag);
  result.textContent = text;
  if (css) result.className = css;
  return result;
}

for (const item of stock) get('item').append(new Option(item.name, item.sku));

function renderStock(filter) {
  const search = filter.trim().toLowerCase();
  const visible = stock.filter(item => [item.name, item.sku, item.category].join(' ').toLowerCase().includes(search));
  get('stock').replaceChildren(...visible.map(item => {
    const row = document.createElement('tr');
    const title = element('th', item.name);
    title.scope = 'row';
    title.append(element('small', `${item.sku} · ${item.category}`));
    row.append(title, element('td', item.quantity, 'quantity'), element('td', stockStatus(item), 'state'));
    row.dataset.sku = item.sku;
    return row;
  }));
  get('match-note').textContent = visible.length ? '' : 'No stock items match your filter.';
}

get('find').addEventListener('input', event => renderStock(event.target.value));
get('movement').addEventListener('submit', event => {
  event.preventDefault();
  try {
    const result = recordMovement(stock, {
      sku: get('item').value, direction: get('direction').value, units: get('units').valueAsNumber,
    });
    stock = result.stock;
    const { name, direction, units, quantity } = result.movement;
    const description = `${direction === 'in' ? 'Stock in' : 'Stock out'} · ${units} units · ${quantity} now on hand`;
    const entry = element('li', '');
    entry.append(element('strong', name), element('span', description));
    entries.unshift(entry);
    if (entries.length > 8) entries.pop();
    get('journal').replaceChildren(...entries);
    get('empty').hidden = true;
    get('notice').textContent = `${name} updated. ${quantity} on hand.`;
    renderStock(get('find').value);
  } catch (error) {
    get('notice').textContent = error.message;
  }
});
renderStock('');
