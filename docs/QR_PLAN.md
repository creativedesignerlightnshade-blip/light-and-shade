# Branches, Pages deployment and QR code plan

## 1. How the repo is organised
| Branch | Contents | Live URL |
|---|---|---|
| `main` | Home screen with a tile per product | `https://<user>.github.io/<repo>/` |
| `roller-blinds` | Roller Blinds | `.../roller-blinds/` |
| `roman-blinds` | Roman Blinds | `.../roman-blinds/` |
| `zebra-blinds` | Zebra Blinds | `.../zebra-blinds/` |
| `wooden-venetian-blinds` | Wooden Venetian Blinds | `.../wooden-venetian-blinds/` |
| `monsoon-blinds` | Monsoon Blinds | `.../monsoon-blinds/` |
| `awnings` | Awnings | `.../awnings/` |
| `canopies` | Canopies | `.../canopies/` |
| `fly-screens` | Fly Screens | `.../fly-screens/` |
| `car-park-shades` | Car Park Shades | `.../car-park-shades/` |
| `sky-shades` | Sky Shades | `.../sky-shades/` |
| `curtains` | Curtains | `.../curtains/` |
| `after-sales-service` | After Sales Service | `.../after-sales-service/` |

Every product page links back to the home screen with a relative `../` link.

## 2. Why the QR codes do NOT point at github.com branch URLs
`github.com/<user>/<repo>/tree/<branch>` shows source code, not the rendered page, and GitHub Pages
can only publish one branch directly. The included workflow (`.github/workflows/deploy.yml`) solves this:
on every push it assembles `main` into the site root and each product branch into `/<branch>/`.
The QR code therefore points at a stable Pages URL, and that URL is served from the matching branch.

## 3. One-time setup
1. Create an empty repo on GitHub (e.g. `light-and-shade`).
2. `git remote add origin git@github.com:<user>/<repo>.git`
3. `git push --all origin` (pushes main plus all 12 product branches).
4. Repo Settings > Pages > Source: **GitHub Actions**.
5. Wait for the "Deploy site" action to finish, then open the Pages URL and tap through every product.

## 4. QR code plan
1. **Fix the base URL first.** Decide the final address (Pages URL or a custom domain such as `shade.example.com`)
   before printing anything. A custom domain keeps printed QR codes valid if the repo is ever renamed or moved.
2. **Generate:** `pip install segno`, then `python tools/make_qr.py https://<user>.github.io/<repo>`.
   Output in `qr/`: `<slug>.svg` (print, vector), `<slug>.png` (digital), and `manifest.csv` (slug, product, URL).
3. **Distinct and trackable:** each URL ends `?utm_source=qr&utm_medium=print&utm_campaign=<slug>`, so each
   product's scans can be told apart in whatever analytics you add (e.g. Plausible or GA).
4. **Print spec:** error correction level Q, quiet zone of 4 modules, minimum 2 cm square for samples/brochures,
   3 cm+ for posters, dark olive on light background (keep contrast high, never invert). Add a short label
   under each code ("Scan: Roman Blinds").
5. **Test:** scan every printed proof with an iPhone and an Android phone, in normal and dark mode, and check that
   the Home button returns to the main screen.
6. **Placement ideas:** swatch cards and sample boards (the matching product), showroom displays, quotes and
   invoices, vehicle or site signage for the outdoor products, and one "all products" code pointing at the home page.
7. **Maintenance:** edit a product's page by committing to its branch; the QR code never changes. Adding a product
   means a new branch, a new tile on main, and one more QR code.
