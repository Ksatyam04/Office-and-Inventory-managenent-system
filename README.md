# Office & Inventory Management demo

The stock register shows an interactive inventory workflow in the browser. Filter fictional items, make a stock-in or stock-out movement, and follow quantities and reorder status in the journal. The simulation prevents stock from falling below zero.

The register starts with five fictional items. Receipts and issues persist through reloads in the same browser profile and site origin. The movement history lets you filter by item, review the latest 20 matching movements and download up to 200 as CSV. The movement form shows the selected item's current quantity and reorder point. Use the register with synthetic data only.

Try the [GitHub Pages stock register](https://ksatyam04.github.io/Office-and-Inventory-managenent-system/). The [deployment verification](DEPLOYMENT_VERIFICATION.md) records the tested revision and the receipt, issue, overdraw and reload sequence.

## Storage and stock rules

GitHub Pages serves the HTML, CSS and JavaScript from `docs/` without a build step. The form calls the movement rules in `inventory.mjs` through `desk.mjs`, which stores a versioned journal in `localStorage` under `office-inventory.register.v1`. Each saved entry contains a fixture SKU, movement direction and unit count. On load the demo replays the journal from the opening quantities through the same validation used for new entries. A movement accepts 1 to 999 whole units and keeps the resulting quantity between zero and 9,999. Browser Web Locks serialize saves across tabs for the same origin.

If the browser blocks or runs out of storage, the register reports the failure and keeps its last valid quantities and journal. If saved data is malformed or has an unsupported version, the register shows a warning, retains the saved value and pauses saves. A fresh load in that state displays the opening quantities. Restore a valid journal or clear this site's data to start again with the fictional stock. Clearing site data discards saved movements.

The original Tkinter desktop app saves product quantities and sales records in MySQL. The browser demo has no API, account synchronization or shared MySQL integration. Each browser profile and origin has its own register, so colleagues using separate devices see independent quantities and movement histories.

## Development

Run `python -m scripts.project verify` with Node 24 for the stock-rule, replay and static demo checks. Run `python -m http.server 5183 --bind 127.0.0.1 --directory docs` and open `http://127.0.0.1:5183/` to exercise the demo locally. Saving requires Web Locks in a modern browser on localhost or HTTPS.
