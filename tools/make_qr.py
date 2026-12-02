"""Generate one QR code per product. Usage:
  pip install segno
  python tools/make_qr.py https://<user>.github.io/<repo>
Outputs qr/<slug>.png (digital) and qr/<slug>.svg (print) plus qr/manifest.csv.
"""
import csv, json, os, sys
import segno

base = sys.argv[1].rstrip("/") if len(sys.argv) > 1 else sys.exit(__doc__)
products = json.load(open("products.json"))
os.makedirs("qr", exist_ok=True)
rows = []
for p in products:
    # Trailing slash matters on GitHub Pages. utm params give per-product scan analytics.
    url = f"{base}/{p['slug']}/?utm_source=qr&utm_medium=print&utm_campaign={p['slug']}"
    qr = segno.make(url, error="q")          # 25% error correction, safe for print wear
    qr.save(f"qr/{p['slug']}.svg", scale=10, border=4, dark="#233818")
    qr.save(f"qr/{p['slug']}.png", scale=12, border=4, dark="#233818")
    rows.append([p["slug"], p["name"], url])
with open("qr/manifest.csv", "w", newline="") as f:
    csv.writer(f).writerows([["slug", "product", "url"], *rows])
print(f"Wrote {len(rows)} QR codes to ./qr")
