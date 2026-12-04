# Office & Inventory Management demo

The stock register shows quantities and reorder status for fictional supplies. Filter by name, SKU or category and open an item by selecting its name. The item detail shows its current and opening balances, reorder point, status and saved movement count. From there, you can open the movement form with that item selected or go straight to its history.

The register starts with five fictional items. Receipts and issues persist through reloads in the same browser profile and site origin. Use the register with synthetic data only.

The audit workflow described here was checked locally. The [GitHub Pages stock register](https://ksatyam04.github.io/Office-and-Inventory-managenent-system/) and [deployment verification](DEPLOYMENT_VERIFICATION.md) show the previously tested public release.

## Review and export

Movement history opens on the newest page and shows up to 20 matching entries per page. Use **Older** and **Newer** to inspect the journal or filter it by item. Each row shows the item and SKU, its sequence in the full saved journal, the units received or issued, and the balance before and after. The sequence reflects the order in which the browser saved the movements.

**Download CSV** includes up to the latest 200 saved movements matching the selected item filter across all pages, in chronological order. The CSV fields are `sku`, `direction` (`in` or `out`), `units` and `quantity_after`. The download is available when the saved journal can be read and the filter has matches.

## Storage and stock rules

GitHub Pages serves the HTML, CSS and JavaScript from `docs/` without a build step. The form calls the movement rules in `inventory.mjs` through `desk.mjs`, which stores a versioned journal in `localStorage` under `office-inventory.register.v1`. Each saved entry contains a fixture SKU, movement direction and unit count. On load the demo replays the journal from the opening quantities through the same validation used for new entries. A movement accepts 1 to 999 whole units and keeps the resulting quantity between zero and 9,999. Browser Web Locks serialize saves across tabs for the same origin.

If the browser blocks or runs out of storage, the register reports the failure and keeps its last valid quantities and journal. If saved data is malformed or has an unsupported version, the register shows a warning, retains the saved value and pauses saves. A fresh load in that state displays the opening quantities. Restore a valid journal or clear this site's data to start again with the fictional stock. Clearing site data discards saved movements.

The original Tkinter desktop app saves product quantities and sales records in MySQL. The reviewed browser demo runs without an API, shared database or accounts. Each browser profile and origin has its own register, so colleagues using separate devices see independent quantities and movement histories.

## Development

Run `python -m scripts.project verify` with Node 24 for the stock-rule, replay and static demo checks. Run `python -m http.server 5183 --bind 127.0.0.1 --directory docs` and open `http://127.0.0.1:5183/` to exercise the demo locally. Saving requires Web Locks in a modern browser on localhost or HTTPS.

For a browser check, use a fresh profile, receive 5 Archive boxes, issue 15, then reload. Open Archive boxes and confirm 8 on hand with 2 saved movements. Choose **Review item movements** and check that the table shows `23 → 8` above `18 → 23`. Download the filtered CSV and confirm that the receipt comes before the issue. Try the same workflow at 390 CSS pixels and select Packing cards to check the empty state.
