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
| Build | `SITE_ORIGIN` | Recommended | Absolute origin used in canonical tags, `og:url`, structured data, `sitemap.xml` and `robots.txt`. Example: `https://qr-generator.pages.dev`. Omit it and the pages keep the old Freebuff origin. |
| Runtime | — | None | Nothing is read at runtime. |

So in Cloudflare Pages → Settings → Environment variables, add **one** variable
for Production (and Preview, using the preview URL):

```
SITE_ORIGIN = https://<your-project>.pages.dev
```

(Once you attach a custom domain, change it to `https://your-domain.com` and
redeploy so canonicals match the live address.)

---

## 6. Cloudflare-specific / Freebuff-specific dependencies

**None remain at runtime.** The only things that were Freebuff-specific:

| Former dependency | Replaced by |
| --- | --- |
| `easyqr.json` deploy manifest (Freebuff Sites) | Cloudflare Pages project settings |
| `worker/index.js` (security headers, cache headers, 404 fallback, old-URL redirects) | `pages-config/_headers` and `pages-config/_redirects`; `404.html` is served automatically by Pages for unknown paths |
| Public URL `easyqr-73ydnd.freebuff.site` | `SITE_ORIGIN` build variable |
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
4. **Environment variables:** `SITE_ORIGIN` = `https://<project>.pages.dev`
   (add for both Production and Preview).
5. **Save and Deploy.** First build takes about a minute.

Alternatively, deploy from your machine without Git:

```bash
npm ci && npm run build
npx wrangler pages deploy easyqr-dist --project-name qr-generator
```

---

## 9. Verify the deployment

```bash
BASE=https://<project>.pages.dev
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
instructions. Then update `SITE_ORIGIN` to the custom domain and redeploy.

---

## 11. Notes

* The build is deterministic: same sources → same hashed asset names.
* Editing pages: change `easyqr/*.html` (or the data files in `.tools/*_data/`
  for generator/guide copy), then rerun `npm run build`.
* If a build ever fails on Cloudflare, run `npm run build` locally, commit
  `easyqr-dist/`, and set the Pages build command blank with output directory
  `easyqr-dist` — the output is plain static files and needs no builder.
