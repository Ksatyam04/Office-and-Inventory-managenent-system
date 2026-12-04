import { MOVEMENT_EXPORT_LIMIT, movementCsv, readRegister, recordMovement, serializeRegister, stockStatus } from './inventory.mjs';

const get = id => document.getElementById(id);
const storageKey = 'office-inventory.register.v1';
const browserStorage = () => window.localStorage;
const canSave = typeof navigator.locks?.request === 'function';
const historyPageSize = 20;
const detail = get('item-detail');
let register = readRegister(null);
const openingQuantities = new Map(register.stock.map(item => [item.sku, item.quantity]));
let journalReadable = false;
let saving = false;
let detailSku = '';
let historyPage = 0;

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
  const focusedSku = document.activeElement?.dataset.itemDetail;
  get('stock').replaceChildren(...visible.map(item => {
    const row = document.createElement('tr');
    const title = element('th', '');
    const open = element('button', item.name, 'item-link');
    open.type = 'button';
    open.dataset.itemDetail = item.sku;
    open.setAttribute('aria-haspopup', 'dialog');
    title.scope = 'row';
    title.append(open, element('small', `${item.sku} · ${item.category}`));
    row.append(title, element('td', item.quantity, 'quantity'), element('td', stockStatus(item), 'state'));
    row.dataset.sku = item.sku;
    return row;
  }));
  if (focusedSku) focusStockItem(focusedSku);
  get('match-note').textContent = visible.length ? '' : 'No stock items match your filter.';
}

function focusStockItem(sku) {
  const itemButton = get('stock').querySelector(`[data-item-detail="${sku}"]`);
  (itemButton ?? get('find')).focus({ preventScroll: true });
}

function closeDetail(nextFocus) {
  detail.close();
  if (nextFocus) nextFocus.focus();
  else focusStockItem(detailSku);
}

function renderDetail() {
  const item = register.stock.find(row => row.sku === detailSku);
  get('detail-title').textContent = item.name;
  get('detail-meta').textContent = `${item.sku} · ${item.category}`;
  get('detail-quantity').textContent = item.quantity;
  get('detail-status').textContent = stockStatus(item);
  get('detail-reorder').textContent = item.reorderAt;
  get('detail-opening').textContent = openingQuantities.get(item.sku);
  get('detail-movements').textContent = register.movements.filter(movement => movement.sku === detailSku).length;
}

function renderRegister() {
  renderStock(get('find').value);
  get('total-units').textContent = register.stock.reduce((total, item) => total + item.quantity, 0);
  get('total-reorder').textContent = register.stock.filter(item => item.quantity <= item.reorderAt).length;
  get('total-movements').textContent = register.movements.length;
  renderBalance();
  renderHistory();
  if (detail.open) renderDetail();
}

function renderBalance() {
  const item = register.stock.find(row => row.sku === get('item').value);
  get('item-balance').textContent = `${item.quantity} on hand · Reorder at ${item.reorderAt}`;
}

function filteredMovements() {
  const sku = get('history-item').value;
  const entries = register.movements.map((movement, index) => ({ ...movement, sequence: index + 1 }));
  return sku ? entries.filter(movement => movement.sku === sku) : entries;
}

function renderHistory() {
  const movements = filteredMovements();
  const total = movements.length;
  const lastPage = Math.max(0, Math.ceil(total / historyPageSize) - 1);
  historyPage = Math.min(historyPage, lastPage);
  const end = total - historyPage * historyPageSize;
  const start = Math.max(0, end - historyPageSize);
  const rows = movements.slice(start, end).reverse().map(({ sku, name, direction, units, quantity, sequence }) => {
    const row = document.createElement('tr');
    const item = element('th', name);
    item.scope = 'row';
    item.append(element('small', `${sku} · #${sequence}`));
    const received = direction === 'in';
    const change = element('td', received ? 'Stock in' : 'Stock out');
    change.append(element('small', `${received ? '+' : '−'}${units} ${units === 1 ? 'unit' : 'units'}`));
    const before = quantity + (received ? -units : units);
    const balance = element('td', '', 'audit-balance');
    balance.append(element('span', before, 'balance-before'), ' → ', element('strong', quantity));
    row.append(item, change, balance);
    return row;
  });
  get('journal').replaceChildren(...rows);
  get('history-table').hidden = !total;
  get('empty').hidden = !!total;
  get('empty').textContent = register.movements.length || get('history-item').value ? 'No saved movements for this item.' : 'Movements appear here once applied.';
  get('history-count').textContent = total ? `Showing ${total - end + 1}–${total - start} of ${total} movements` : '';
  get('history-pages').hidden = lastPage === 0;
  get('history-newer').disabled = historyPage === 0;
  get('history-older').disabled = historyPage === lastPage;
  const exportCount = Math.min(total, MOVEMENT_EXPORT_LIMIT);
  get('export-scope').textContent = total && journalReadable
    ? `CSV includes ${total > exportCount ? 'the latest ' : ''}${exportCount} matching ${exportCount === 1 ? 'movement' : 'movements'}, oldest first.` : '';
  get('history-warning').textContent = journalReadable ? '' : 'Saved history could not be read. CSV download is unavailable.';
  get('export-history').disabled = !total || !journalReadable;
}

function changeHistoryPage(event, step) {
  historyPage += step;
  renderHistory();
  if (event.currentTarget.disabled) get('history-count').focus();
}

function refreshRegister() {
  const storageNotice = get('storage-notice');
  let saved;
  try {
    saved = browserStorage().getItem(storageKey);
  } catch {
    journalReadable = false;
    storageNotice.textContent = 'Browser storage could not be read. Movements cannot be saved until storage is available.';
    renderHistory();
    return false;
  }
  try {
    register = readRegister(saved);
  } catch {
    journalReadable = false;
    const quantities = register.movements.length ? 'the last valid quantities' : 'the opening quantities';
    storageNotice.textContent = `Saved movements could not be read. Showing ${quantities}. Saving is paused to protect the saved data.`;
    renderHistory();
    return false;
  }
  journalReadable = true;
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
get('stock').addEventListener('click', event => {
  const open = event.target.closest('[data-item-detail]');
  if (!open) return;
  detailSku = open.dataset.itemDetail;
  renderDetail();
  detail.showModal();
});
get('detail-close').addEventListener('click', () => closeDetail());
detail.addEventListener('cancel', event => {
  event.preventDefault();
  closeDetail();
});
get('detail-review').addEventListener('click', () => {
  get('history-item').value = detailSku;
  historyPage = 0;
  renderHistory();
  closeDetail(get('journal-title'));
});
get('detail-record').addEventListener('click', () => {
  get('item').value = detailSku;
  renderBalance();
  closeDetail(get('move-title'));
});
get('item').addEventListener('change', renderBalance);
get('history-item').addEventListener('change', () => {
  historyPage = 0;
  renderHistory();
});
get('history-newer').addEventListener('click', event => changeHistoryPage(event, -1));
get('history-older').addEventListener('click', event => changeHistoryPage(event, 1));
get('export-history').addEventListener('click', () => {
  if (!refreshRegister()) return;
  const movements = filteredMovements();
  if (!movements.length) return;
  const url = URL.createObjectURL(new Blob([movementCsv(movements)], { type: 'text/csv;charset=utf-8' }));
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
