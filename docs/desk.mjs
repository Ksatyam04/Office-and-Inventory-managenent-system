import { movementCsv, readRegister, recordMovement, serializeRegister, stockStatus } from './inventory.mjs';

const get = id => document.getElementById(id);
const storageKey = 'office-inventory.register.v1';
const browserStorage = () => window.localStorage;
const canSave = typeof navigator.locks?.request === 'function';
let register = readRegister(null);
let saving = false;

function element(tag, text, css) {
  const result = document.createElement(tag);
  result.textContent = text;
  if (css) result.className = css;
  return result;
}

for (const item of register.stock) {
  get('item').append(new Option(item.name, item.sku));
  get('history-item').append(new Option(item.name, item.sku));
}

function renderStock(filter) {
  const search = filter.trim().toLowerCase();
  const visible = register.stock.filter(item => [item.name, item.sku, item.category].join(' ').toLowerCase().includes(search));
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

function renderRegister() {
  renderStock(get('find').value);
  get('total-units').textContent = register.stock.reduce((total, item) => total + item.quantity, 0);
  get('total-reorder').textContent = register.stock.filter(item => item.quantity <= item.reorderAt).length;
  get('total-movements').textContent = register.movements.length;
  renderBalance();
  renderHistory();
}

function renderBalance() {
  const item = register.stock.find(row => row.sku === get('item').value);
  get('item-balance').textContent = `${item.quantity} on hand · Reorder at ${item.reorderAt}`;
}

function filteredMovements() {
  const sku = get('history-item').value;
  return sku ? register.movements.filter(movement => movement.sku === sku) : register.movements;
}

function renderHistory() {
  const movements = filteredMovements();
  const entries = movements.slice(-20).reverse().map(({ name, direction, units, quantity }) => {
    const label = direction === 'in' ? 'Stock in' : 'Stock out';
    const unitLabel = units === 1 ? 'unit' : 'units';
    const description = `${label} · ${units} ${unitLabel} · ${quantity} on hand`;
    const entry = element('li', '');
    entry.append(element('strong', name), element('span', description));
    return entry;
  });
  get('journal').replaceChildren(...entries);
  get('empty').hidden = entries.length > 0;
  get('empty').textContent = register.movements.length ? 'No movements match this item.' : 'Movements appear here once applied.';
  get('history-count').textContent = movements.length ? `Showing ${entries.length} of ${movements.length}. CSV includes up to the latest 200.` : '';
  get('export-history').disabled = !movements.length;
}

function refreshRegister() {
  const storageNotice = get('storage-notice');
  let saved;
  try {
    saved = browserStorage().getItem(storageKey);
  } catch {
    storageNotice.textContent = 'Browser storage could not be read. Movements cannot be saved until storage is available.';
    return false;
  }
  try {
    register = readRegister(saved);
  } catch {
    const quantities = register.movements.length ? 'the last valid quantities' : 'the opening quantities';
    storageNotice.textContent = `Saved movements could not be read. Showing ${quantities}. Saving is paused to protect the saved data.`;
    return false;
  }
  storageNotice.textContent = canSave ? '' : 'This browser can read the register. Saving requires Web Locks on HTTPS or localhost.';
  renderRegister();
  return true;
}

function applyMovement(input) {
  if (!refreshRegister()) return;

  const notice = get('notice');
  let result;
  try {
    result = recordMovement(register.stock, input);
  } catch (error) {
    notice.textContent = error.message;
    return;
  }

  const movements = [...register.movements, result.movement];
  try {
    browserStorage().setItem(storageKey, serializeRegister(movements));
  } catch {
    get('storage-notice').textContent = 'The movement could not be saved. Check browser storage and try again.';
    return;
  }

  register = { stock: result.stock, movements };
  const { name, quantity } = result.movement;
  notice.textContent = `${name} updated. ${quantity} on hand.`;
  renderRegister();
}

get('find').addEventListener('input', event => renderStock(event.target.value));
get('item').addEventListener('change', renderBalance);
get('history-item').addEventListener('change', renderHistory);
get('export-history').addEventListener('click', () => {
  if (!refreshRegister()) return;
  const url = URL.createObjectURL(new Blob([movementCsv(filteredMovements())], { type: 'text/csv;charset=utf-8' }));
  const file = document.createElement('a');
  file.href = url;
  file.download = 'stock-movements.csv';
  file.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
});
get('save-movement').disabled = !canSave;
get('movement').addEventListener('submit', async event => {
  event.preventDefault();
  if (saving || !canSave) return;
  get('notice').textContent = '';
  const input = {
    sku: get('item').value, direction: get('direction').value, units: get('units').valueAsNumber,
  };
  saving = true;
  try {
    // Read, validate and save under the same lock across tabs.
    await navigator.locks.request(storageKey, () => applyMovement(input));
  } catch {
    get('storage-notice').textContent = 'The register could not open a safe save session. Try again in a browser with Web Locks on HTTPS or localhost.';
  } finally {
    saving = false;
  }
});

window.addEventListener('storage', event => {
  if (event.key === storageKey || event.key === null) refreshRegister();
});
if (!refreshRegister()) renderRegister();
