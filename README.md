# Office & Inventory Management demo

The stock register shows an interactive inventory workflow in the browser. Filter fictional items, make a stock-in or stock-out movement, and follow quantities and reorder status in the journal. The simulation prevents stock from falling below zero.

The current session uses fictional items and resets on reload. The original Tkinter and MySQL desktop app remains on the default branch. The Pages demo isolates the selected stock workflow without importing historical databases or bundled assets.

## Development

Run `node --test` on Node 24. Serve the `docs` directory over HTTP to run the browser demo.
