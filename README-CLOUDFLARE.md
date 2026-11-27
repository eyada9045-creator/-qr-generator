# QR Generator — Cloudflare Pages migration guide

This repository is a **fully static website**. There is no backend, no database,
no API and no runtime environment variable. Every QR code is generated in the
visitor's browser, the QR reader runs on the visitor's own device, and the
PNG / SVG / PDF files are produced in the browser and downloaded directly.

That is why it can move from Freebuff hosting to Cloudflare Pages' free plan
with no code changes.

---

## 1. What is in this repository

| Path | What it is |
| --- | --- |
| `easyqr/` | **Source.** Every page (English + Arabic), `css/styles.css`, `js/*.js` (app, QR engine, reader, language switcher, cookie banner), `img/`, `sw.js`, `robots.txt`, `sitemap.xml`. |
| `.tools/` | Build tooling. `build_generators.py` + `generator_data/` build the 20 generator pages; `build_guides.py` + `guide_data/` build the 15 bilingual guides and their sample QR images (`make_qr.js`). |
| `build_site.py` | Production build: minifies JS/CSS, hashes filenames, copies everything to `easyqr-dist/`. |
| `pages-config/_headers` | Security + cache headers (ported from the old worker). Copied into the output by the build. |
| `pages-config/_redirects` | 301s for the old guide addresses. |
| `package.json` | Pins `esbuild@0.25.0` and defines the build command. |
| `.nvmrc`, `.python-version` | Pin Node 22 / Python 3.13 for Cloudflare's build image. |
| `tests/` | Optional static and live audits (not part of the build). |

`easyqr-dist/` (the build output) is **not** committed — Cloudflare builds it.

---

## 2. Requirements

* Python 3 (standard library only — no pip packages)
* Node.js 18+ and npm (only for `esbuild`, installed from `package.json`)

Nothing else. No API keys, no `.env` file, no services.

---

## 3. Exact production build command

```bash
npm ci
npm run build
```

`npm run build` expands to exactly:

```bash
python3 .tools/build_guides.py && python3 .tools/build_generators.py && python3 build_site.py
```

If you prefer to skip npm entirely and let the build fetch esbuild itself:

```bash
python3 .tools/build_guides.py && python3 .tools/build_generators.py && python3 build_site.py
```

Expected output: `built 81 pages into easyqr-dist/ (...)`, exit code 0.

## 4. Production output directory

```
easyqr-dist
```

81 `.html` files plus `css/`, `js/`, `img/`, `sw.js`, `robots.txt`,
`sitemap.xml`, `_headers`, `_redirects`.

---

## 5. Environment variables

| Time | Name | Required | Meaning |
| --- | --- | --- | --- |
| Build | `SITE_ORIGIN` | Optional | Absolute origin used in canonical tags, hreflang, `og:url`, `og:image`, structured data, `sitemap.xml` and `robots.txt`. The default lives in **one place**: `DEFAULT_ORIGIN` at the top of `build_site.py` (`https://qr-generator-5ti.pages.dev`). Set the variable only to build for a different origin, e.g. a preview. |
| Runtime | — | None | Nothing is read at runtime. |

So in Cloudflare Pages → Settings → Environment variables you usually add
**nothing**: the site address is defined once, in `build_site.py`:

```python
DEFAULT_ORIGIN = "https://qr-generator-5ti.pages.dev"
```

Every absolute URL in the output (canonical, hreflang, `og:url`, `og:image`,
JSON-LD `url`, `sitemap.xml`, `robots.txt`) is written from that value, and any
`*.pages.dev` or `*.freebuff.site` URL left in the source is treated as an old
address and rewritten. To move to a custom domain, change that one line and
redeploy.

For a one-off build against another origin, without editing the file:

```
SITE_ORIGIN = https://preview.pages.dev
```

---

## 6. Cloudflare-specific / Freebuff-specific dependencies

**None remain at runtime.** The only things that were Freebuff-specific:

| Former dependency | Replaced by |
| --- | --- |
| `easyqr.json` deploy manifest (Freebuff Sites) | Cloudflare Pages project settings |
| `worker/index.js` (security headers, cache headers, 404 fallback, old-URL redirects) | `pages-config/_headers` and `pages-config/_redirects`; `404.html` is served automatically by Pages for unknown paths |
| Public URL `easyqr-73ydnd.freebuff.site` | one constant, `DEFAULT_ORIGIN` in `build_site.py` |
| Freebuff preview/publish pipeline | GitHub → Cloudflare Pages Git integration |

No accounts, logins or cookies are needed: the site never authenticates and
has no private routes.

---

## 7. Push to GitHub

```bash
cd qr-generator-site
git init
git add .
git commit -m "QR Generator site: static build ready for Cloudflare Pages"
git branch -M main
git remote add origin https://github.com/<you>/<repo>.git
git push -u origin main
```

The `.gitignore` already excludes `node_modules/`, `easyqr-dist/` and local
tooling junk, so nothing large or generated is committed.

---

## 8. Create the Cloudflare Pages project (free plan)

1. Cloudflare dashboard → **Workers & Pages** → **Create** → **Pages** →
   **Connect to Git**. (No credit card; the free plan is enough.)
2. Pick the repository you just pushed.
3. Build settings:
   * **Framework preset:** `None`
   * **Build command:** `npm run build`
   * **Build output directory:** `easyqr-dist`
   * **Root directory:** `/` (leave blank)
4. **Environment variables:** none needed. The address comes from
   `DEFAULT_ORIGIN` in `build_site.py`; add `SITE_ORIGIN` only if this project
   must be built for a different origin.
5. **Save and Deploy.** First build takes about a minute.

Alternatively, deploy from your machine without Git:

```bash
npm ci && npm run build
npx wrangler pages deploy easyqr-dist --project-name qr-generator
```

---

## 9. Verify the deployment

```bash
BASE=https://qr-generator-5ti.pages.dev
for p in / /ar/ /wifi-qr-code-generator /ar/wifi-qr-code /guides/ /ar/guides/ /privacy /sitemap.xml /robots.txt; do
  printf "%-28s %s\n" "$p" "$(curl -s -o /dev/null -w '%{http_code}' "$BASE$p")"
done
```

Then in a browser, on the deployed URL:

* **Generators** — type into any of the 20 pages (`/url-qr-code-generator`,
  `/wifi-qr-code-generator`, `/menu-qr-code-generator`, …); the preview code
  appears instantly. Arabic editions live under `/ar/`.
* **Exports** — the PNG / SVG / PDF buttons download real files; no server call.
* **QR reader** — `/#reader`, upload a code image, the text appears. Also works
  from the camera on HTTPS.
* **Offline** — visit a page, go offline, reload: `sw.js` serves it.
* **Old links** — `/guides/wifi-qr-codes` should 301 to the new guide.
* **No login** — every page loads signed-out, with no auth prompt.

---

## 10. Custom domain (optional, still free)

Pages → your project → **Custom domains** → add your domain and follow the DNS
instructions. Then change the one line in `build_site.py`:

```python
DEFAULT_ORIGIN = "https://your-domain.com"
```

commit, and let Pages rebuild, so canonicals, `og:url`, JSON-LD and the sitemap
all follow the new address.

---

## 11. Notes

* The build is deterministic: same sources → same hashed asset names.
* Editing pages: change `easyqr/*.html` (or the data files in `.tools/*_data/`
  for generator/guide copy), then rerun `npm run build`.
* If a build ever fails on Cloudflare, run `npm run build` locally, commit
  `easyqr-dist/`, and set the Pages build command blank with output directory
  `easyqr-dist` — the output is plain static files and needs no builder.
* The address is defined once, in `DEFAULT_ORIGIN` in `build_site.py`. Old
  `*.pages.dev` and `*.freebuff.site` URLs in the source (including the bare
  host printed in the "are QR codes safe" guide) are rewritten at build time,
  so `grep -r freebuff easyqr-dist/` is the quick check that nothing leaked.
* A 301 from the previous Freebuff host to `qr-generator-5ti.pages.dev` cannot
  be created from this repository: `_redirects` in Cloudflare Pages matches
  paths only, not request hosts, and `easyqr-73ydnd.freebuff.site` is not a
  domain in this Cloudflare account. Canonicals and the sitemap now name the
  new address, which is what tells search engines which copy to keep.
