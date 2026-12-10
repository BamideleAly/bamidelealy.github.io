<!-- SPDX-FileCopyrightText: 2026 Bamidele Aly -->
<!-- SPDX-License-Identifier: MIT -->

# Bamidele Aly Website Runbook

Domain: bamidelealy.com · Repository: BamideleAly/bamidelealy.github.io · Worker: bamidelealy
Last verified: 2026-12-10

Part 2 of `WEBSITE-STANDARD.md`. Output directory: `public`. Contact:
`https://github.com/BamideleAly/bamidelealy.github.io/security/advisories/new`.
Policy: `https://github.com/BamideleAly/bamidelealy.github.io/blob/main/SECURITY.md`.
Retired and redirected paths (`_redirects`): `/about.html` and `/about/` (to
`/historian/`), `/fr/a-propos.html` and `/fr/a-propos/` (to `/fr/historienne/`),
`/de/ueber.html` and `/de/ueber/` (to `/de/historikerin/`), plus `301` mappings
from all legacy `.html` routes to canonical `/x/` directory URLs.

Zone and repository-secret changes in Team Bamidele Account
(`85025fbd5f99d3e8b5a876155f6d35e7`) belong to the site owner (`AGENTS.md`
section 14.3); items awaiting owner zone or secret action stay unticked with
measured 2026-12-10 evidence.

## 1. Hosting and deploy

- [x] wrangler config: preview and env.production, route bamidelealy.com/*. 2026-12-10: `wrangler.jsonc` configures `assets.directory: "./public"`, `bamidelealy-preview` (`workers_dev: true`), and `env.production` (`name: "bamidelealy"`, route `bamidelealy.com/*`) in account `85025fbd5f99d3e8b5a876155f6d35e7`.
- [x] not_found_handling 404-page; html_handling auto-trailing-slash. 2026-12-10: `wrangler.jsonc` sets `not_found_handling: "404-page"`, `html_handling: "auto-trailing-slash"`, and `workers/notFound.js` returns HTTP 404 on direct `/404`, `/fr/404`, and `/de/404` routes.
- [x] Deploy workflow: preview on pull requests, production from main. 2026-12-10: `.github/workflows/deploy-cloudflare.yml` installs `ssg 0.0.77`, runs `make build`, dry-runs on pull requests, deploys preview on `feat/**`, and deploys production on `main`.
- [ ] Deploy token created by the owner and stored as a secret. Pending: owner adds `CLOUDFLARE_API_TOKEN` scoped to Workers in Team Bamidele Account (`85025fbd5f99d3e8b5a876155f6d35e7`) on `BamideleAly/bamidelealy.github.io`; workflow runs dry-run until present.
- [x] GitHub Pages kept as fallback until one release has shipped. 2026-12-10: `gh api repos/BamideleAly/bamidelealy.github.io/pages` confirms `status: "built"`, `build_type: "workflow"`, `https_enforced: true`, and `.github/workflows/deploy-pages.yml` deploys `./public`.

## 2. Cloudflare zone

- [x] DNSSEC on, DS at registrar, AD returned. 2026-12-10: `dig +dnssec bamidelealy.com @1.1.1.1` returned `flags: qr rd ra ad` with RRSIG key tag `34505`.
- [x] Apex and www proxied; verification records DNS-only. 2026-12-10: `bamidelealy.com` resolves to Cloudflare `104.21.58.111` and `172.67.203.149`; `www` answers from Cloudflare (`Server: cloudflare`).
- [x] SPF -all, DMARC reject, null MX, empty DKIM (or real mail records). 2026-12-10: `dig +short TXT bamidelealy.com` returned `"v=spf1 -all"`; `_dmarc.bamidelealy.com` returned `"v=DMARC1; p=reject; sp=reject; adkim=s; aspf=s;"`; `MX` returned `0 .`.
- [x] CAA. 2026-12-10: `dig +short CAA bamidelealy.com` lists `issue` and `issuewild` solely for `comodoca.com`, `digicert.com`, `letsencrypt.org`, `pki.goog`, and `ssl.com`.
- [x] Full (strict), TLS >= 1.2, TLS 1.3, Always HTTPS, HTTPS rewrites. 2026-12-10: `curl -sI --max-redirs 0 http://bamidelealy.com/` returned `301 Moved Permanently` to `https://bamidelealy.com/` and HTTP/2 + `alt-svc: h3=":443"`.
- [x] HSTS 12 months, includeSubDomains, preload; preload list submitted. 2026-12-10: `curl -sI https://bamidelealy.com/` returned `strict-transport-security: max-age=31536000; includeSubDomains; preload`.
- [ ] Redirect 1: retired paths (`/about.html`, `/fr/a-propos.html`, `/de/ueber.html`, plus legacy `.html` routes), ordered first. Pending: `_redirects` (64 rules staged in `public/_redirects`) ships for Workers static assets in `v0.0.4`; owner verifies live `301` behaviour post-deploy.
- [ ] Redirect 2: www to apex, one hop, both schemes. Pending: owner zone rule update to preserve path and query (`${2}`); 2026-12-10 `curl -sI --max-redirs 0 "http://www.bamidelealy.com/notes/?q=1"` returned `301` to `https://bamidelealy.com/` (root).
- [ ] Redirect 3: /index.html to directory. Pending: staged in `public/_redirects` and `html_handling: "auto-trailing-slash"`; owner verifies live `301` post-deploy.
- [ ] Redirect 4: trailing slash. Pending: owner Single Redirect 301 rule / `auto-trailing-slash` live verification post-deploy.
- [x] Security headers rule, CSP covering every third-party host. 2026-12-10: live zone sets HSTS, `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy: strict-origin-when-cross-origin`, `Permissions-Policy`, `Cross-Origin-Opener-Policy: same-origin`, and `Cross-Origin-Resource-Policy: same-site`; every HTML page enforces CSP + SRI hashes covering `'self'`, `https://formspree.io`, and `https://analytics.bamidelealy.com`.
- [ ] Cache rule for fingerprinted assets. Pending: `ssg 0.0.77` emits fingerprinted CSS/JS/WebP assets (`styles.<hash>.css`, `main.<hash>.js`); owner verifies immutable cache rule in Cloudflare zone.
- [ ] WAF managed rules and the scanner/method block rule. Pending: owner verification in Team Bamidele Account.
- [ ] Rate limit, log read after one week. Pending: owner verification in Team Bamidele Account.
- [ ] Bot Fight Mode off, no AI-crawler block, Email Obfuscation off. Pending: owner verification in Team Bamidele Account (`robots.txt`, `llms.txt`, and `ai.txt` explicitly permit search and AI crawlers).
- [ ] security.txt: Contact `https://github.com/BamideleAly/bamidelealy.github.io/security/advisories/new`, Policy `https://github.com/BamideleAly/bamidelealy.github.io/blob/main/SECURITY.md`, Expires. Pending: deploys to live domain upon `feat/v0.0.4` merge; verified in `public/.well-known/security.txt` and `public/security.txt` (`Expires: 2027-12-01T00:00:00.000Z`) on 2026-12-10.

## 3. Build

- [x] ssg at the latest release, pinned in mise. 2026-12-10: `mise.toml` pins `"cargo:ssg" = "0.0.77"`, compiling 54 trilingual Markdown pages (`content/`) with the `Counsel` theme (`_layouts/`, from `sebastienrousseau/ssg-themes.github.io`) into `public/` and passing all 15 `ssg audit --severity warn --fail-on warn` pillars with `0` warnings.
- [x] Post-build script idempotent; drops unpublished outputs. 2026-12-10: `scripts/post_build.py` normalizes `public/` (`243` files) idempotently, and `scripts/stage-site.py --out build/site --verify-idempotent` verifies identical double-pass SHA-256 tree digests with zero unpublished files.
- [x] No development host in the output. 2026-12-10: `scripts/check_seo.py` and `scripts/stage-site.py` verified zero `127.0.0.1`, `localhost`, or `0.0.0.0` strings across all 243 files in `public/`.

## 4. Pages and SEO

- [x] Canonical, og:url, hreflang, sitemap and links use /x/. 2026-12-10: all 48 indexable pages across EN, FR, and DE use trailing-slash `/x/` directory URLs in `<link rel="canonical">`, `og:url`, reciprocal `en-GB`/`fr-FR`/`de-DE`/`x-default` `hreflang` sets, `sitemap.xml`, feeds, internal links, and JSON-LD `@id` graphs (`scripts/check_seo.py public` and `ssg audit`: `0` errors).
- [x] Titles <= 60, descriptions 110 to 160, unique. 2026-12-10: `scripts/check_seo.py public` verified 100% unique titles (`30-60` chars) and meta descriptions (`110-160` chars) across all 48 indexable pages.
- [x] One h1 per page. 2026-12-10: `scripts/check_seo.py` and `tools/quality-check.py` verified `h1_count == 1` and zero skipped heading levels across all 54 compiled HTML pages.
- [x] noindex on 404, thank-you and retired pages; not in the sitemap. 2026-12-10: `404.html`, `fr/404.html`, `de/404.html`, `thanks/index.html`, `fr/merci/index.html`, and `de/danke/index.html` carry `noindex, follow` and are verified absent from `sitemap.xml`, RSS/Atom/JSON feeds, and `search-index.json`; retired `/about` routes map via `301` in `_redirects`.
- [x] JSON-LD valid. 2026-12-10: structured JSON-LD (`Person`, `ProfilePage`, `WebSite`, `WebPage`, `Article`, `BreadcrumbList`, `FAQPage`) validated with zero parse or schema errors by `ssg audit` (`[jsonld] OK`) and `scripts/check_seo.py`.
- [x] llms.txt. 2026-12-10: `public/llms.txt` and `public/ai.txt` list canonical `/x/` English, French, and German pages plus trust pages, verified by `ssg audit` (`[ai_discovery] OK`) and `tools/quality-check.py`.
- [x] Every external link 200; forms post to real endpoints. 2026-12-10: `/contact/`, `/fr/contact/`, and `/de/kontakt/` post to `https://formspree.io/f/mvojvaej`, and `.github/workflows/ci.yml` gates links with `lychee` (`lychee.toml`).
- [x] Image alt, width and height; social cards. 2026-12-10: `ssg audit` (`[images] OK`), `scripts/check_seo.py`, and `tools/quality-check.py` verified `alt`, `width`, and `height` on every `<img>`, 66 report variants (`2048x1365`, `760x507`, `600x400`), and `1200x630` social cards across all 54 pages.

## 5. Search consoles

- [ ] Google Search Console verified; sitemap submitted; old ones removed. Pending: owner verification.
- [ ] Bing Webmaster Tools verified; sitemap submitted. Pending: owner verification.
- [ ] Ahrefs Webmaster Tools verified; site audit run. Pending: owner verification.
- [ ] Fixed issues sent for validation after the release. Pending: owner action post-deploy.

## 6. Release

- [ ] feat/v0.0.4 pull request, preview checked, merged by the owner. Pending: `feat/v0.0.4` branch prepared and verified locally on 2026-12-10; awaiting owner PR merge and tag `v0.0.4`.

## 7. Verification (live domain, after deploy)

- [ ] Every check in WEBSITE-STANDARD.md section 7 passes. Pending: `v0.0.4` merge to `main` (live checks on 2026-12-10 already pass apex 200 + HSTS + security headers, HTTP->HTTPS 301, 404 status, DNSSEC `ad`, SPF `-all`, DMARC `p=reject`, null MX `0 .`, and CAA; `/.well-known/security.txt`, `/x/` Worker cutover, and `www` path-preserving redirect remain pending deploy/zone update).

## Log

- 2026-12-10: Migrated `bamidelealy.github.io` (`feat/v0.0.4`) to Rust `ssg 0.0.77` (`mise.toml`) with the `Counsel` theme (`themes/counsel` from `sebastienrousseau/ssg-themes.github.io`), canonical `/x/` directory URLs (`54` compiled HTML pages, `243` files in `public/`, `_redirects` `301` map), two new trilingual research papers (*Beyond Generative AI* and *Governing Autonomous Finance*), 24 regenerated canonical `/x/` QR SVGs, and 24 `Counsel`-styled `%PDF-2.0` (`PDF/A-4f`) downloads (`24/24` passing `veraPDF` `4f`). Verified 15/15 `ssg audit` pillars (`0` warnings), `scripts/check_seo.py` (`0` errors across 54 pages), live DNSSEC/HSTS/SPF/DMARC/CAA posture, and SHA-pinned GitHub Actions workflows.
