# Stock register verification

## Source and deployment

The local browser run served `docs/index.html` and its three assets directly from checkpoint `a322486b030e348330dc40bf4bc520354776f25e`. The demo uses static HTML, CSS and ES modules with no build step.

GitHub Pages deployment `8252417077` for repository ID `1132065367` reported success at `2026-12-03T09:55:59Z` for public revision `72b84fcec884f04bd651bca4989f3670eabf19c1`. Chrome received HTTP 200 for all four files. The response bytes matched both the local checkpoint and the files at that public revision. [Live register](https://ksatyam04.github.io/Office-and-Inventory-managenent-system/) · [Deployment status](https://api.github.com/repos/Ksatyam04/Office-and-Inventory-managenent-system/deployments/8252417077/statuses) · [Public source revision](https://github.com/Ksatyam04/Office-and-Inventory-managenent-system/tree/72b84fcec884f04bd651bca4989f3670eabf19c1/docs)

| File | SHA-256 |
| --- | --- |
| `desk.mjs` | `edc4f0d0c395ab0badf2c2f116dbf320f4c4d06609ea3dd2cf3a453528e51d92` |
| `index.html` | `0cdad34ee33c304e19c03c557b01f67b6ec2777548db03fbc70059fc66b52619` |
| `inventory.css` | `0eb354760e54a34086255ab20b2147d1875b094208f13d028ff8db880762caec` |
| `inventory.mjs` | `fea2fd5d5b451ea292bf327f01a0349fe305d5cec3ad84d0d0a461357ff01568` |

The manifest SHA-256 is `8f3b637b2b6ee1f5166290127ace9a60d1e7de69dc1e9a2a6b6ec1fd74f04a88`, using the rows above in order as UTF-8 lines containing the hash, two spaces and the filename, with LF separators and a trailing LF.

## Browser results

Chrome ran the same workflow locally and on GitHub Pages at 1440×900, 1920×1080, 768×1024 and 390×844. Each run started in a fresh browser context. The movement form was submitted using Tab and Enter, and the register was reloaded in the same context. Each fresh context began at the opening balance even after the previous context had saved movements.

| Step for fictional item BX-104, Archive boxes | On hand | Saved movements |
| --- | --- | --- |
| Open the register | 18 | 0 |
| Receive 5 units | 23 | 1 |
| Issue 15 units | 8, marked Reorder | 2 |
| Attempt to issue 9 units | 8, with a validation message showing the available stock | 2 |
| Reload in the same context | 8, marked Reorder | 2, the issue and receipt |

The served application uses fictional opening stock and a version 1 movement journal in browser `localStorage`. The four screened files contain the complete application. Its content security policy sets `connect-src 'none'`, and the tested workflow made no API requests. There is no shared MySQL integration. The original Tkinter/MySQL stock and sales workflows are outside this deployment.

## Capture provenance

Playwright drove Chrome `158.0.8127.37` on Windows from `2026-12-03T10:58:48.425Z` to `2026-12-03T10:59:54.972Z`. The localhost run used the four source files listed above and a fresh browser profile. The recording shows the rendered localhost workflow, including both journal entries after reload. Chrome decoded and played the 1440×900 WebM and reported a duration of 34.16 seconds.

The capture folder is `test-results/n02-2026-12-03T10-58-48-425Z/`. It is ignored by Git and outside the Pages deployment directory. It contains opening, saved, overdraw and reloaded screenshots, a caption track, the actual recording and the browser receipt.

| Capture file | SHA-256 |
| --- | --- |
| `receipt.json` | `50bf6e7e76f2ae996256eab809895af9f1ac8946116de0731a584fa55b801402` |
| `local-stock-movement.webm` | `bf7fef99aefb288a1de191dd86a60a1717f30658058dadaac52a0f2321d0939a` |
| `local-stock-movement.vtt` | `2b7bc9202fd9a3e5b4a84c3cbfa6a34dbcd8fc076f000ca5a8b0a963ea59aa61` |
| `local-1440-05-reloaded-full.png` | `50d21c3d63a159367ce19071c56b9dfc34b6f819a5d7e2d0191662eb03d943e0` |
| `pages-390-04-reloaded.png` | `7e7dc7870d2e6d8c3adf8362286058c7ee7b9be17eb46275354b08ab68af7757` |

The capture contains synthetic stock only. Screenshots and video are held locally for the supervisor and owner review. The workflow and playback checks are automated. Owner media review is pending.
