<!-- SPDX-FileCopyrightText: 2026 Bamidele Aly -->
<!-- SPDX-License-Identifier: MIT -->

# Bamidele Aly Website Runbook

Domain: bamidelealy.com · Repository: BamideleAly/bamidelealy.github.io · Worker: bamidelealy
Last verified: 2026-12-31

Part 2 of `WEBSITE-STANDARD.md`. Output directory: `public`. Contact:
`https://github.com/BamideleAly/bamidelealy.github.io/security/advisories/new`.
Policy: `https://github.com/BamideleAly/bamidelealy.github.io/blob/main/SECURITY.md`.
Retired and redirected paths (`_redirects`): `/about.html` and `/about/` (to
`/historian/`), `/fr/a-propos.html` and `/fr/a-propos/` (to `/fr/historienne/`),
`/de/ueber.html` and `/de/ueber/` (to `/de/historikerin/`), plus `301` mappings
from all 76 legacy `.html` and retired routes to canonical `/x/` directory URLs.

Zone and repository-secret changes in Team Bamidele Account
(`85025fbd5f99d3e8b5a876155f6d35e7`) belong to the site owner (`AGENTS.md`
section 14.3); items awaiting owner zone or secret action stay unticked with
dated evidence.

## 1. Hosting and deploy

- [x] wrangler config: preview and env.production, route bamidelealy.com/*. 2026-12-31: `wrangler.jsonc` configures `assets.directory: "./public"`, `bamidelealy-preview` (`workers_dev: true`), and `env.production` (`name: "bamidelealy"`, route `bamidelealy.com/*`) in account `85025fbd5f99d3e8b5a876155f6d35e7`.
- [x] not_found_handling 404-page; html_handling auto-trailing-slash. 2026-12-31: `wrangler.jsonc` sets `not_found_handling: "404-page"`, `html_handling: "auto-trailing-slash"`, and `workers/notFound.js` returns HTTP 404 on direct `/404`, `/fr/404`, and `/de/404` routes.
- [x] Deploy workflow: preview on pull requests, production from main. 2026-12-31: `.github/workflows/deploy-cloudflare.yml` installs `ssg 0.0.77`, runs `make build`, dry-runs on pull requests, deploys preview on `feat/**`, and deploys production on `main`.
- [ ] Deploy token created by the owner and stored as a secret. Pending: owner adds `CLOUDFLARE_API_TOKEN` scoped to Workers in Team Bamidele Account (`85025fbd5f99d3e8b5a876155f6d35e7`) on `BamideleAly/bamidelealy.github.io`; workflow runs dry-run until present.
- [ ] GitHub Pages off in BamideleAly/bamidelealy.github.io; GitHub holds the source only. Pending: GitHub Pages (`deploy-pages.yml`) remains active as fallback origin until `CLOUDFLARE_API_TOKEN` deploys `bamidelealy` Worker to production (`WEBSITE-STANDARD.md` section 1).

## 2. Cloudflare zone

- [x] DNSSEC on, DS at registrar, AD returned. 2026-12-10: `dig +dnssec bamidelealy.com @1.1.1.1` returned `flags: qr rd ra ad` with RRSIG key tag `34505`.
- [x] Apex and www proxied; verification records DNS-only. 2026-12-10: `bamidelealy.com` resolves to Cloudflare edge IPs (`Server: cloudflare`).
- [ ] Redirect-only hostnames: A 192.0.2.1, proxied. Pending: owner verification for `www` in Team Bamidele Account once Workers static-assets cutover completes.
- [x] SPF -all, DMARC reject, null MX, empty DKIM (or real mail records). 2026-12-10: `TXT bamidelealy.com` returned `"v=spf1 -all"`; `_dmarc.bamidelealy.com` returned `"v=DMARC1; p=reject; sp=reject; adkim=s; aspf=s;"`; `MX` returned `0 .`.
- [ ] One SPF and one DMARC record, TXT values quoted, DMARC Management on. Pending: SPF and DMARC TXT records verified single and quoted via DNS; owner confirms DMARC Management toggle in Cloudflare dashboard.
- [x] CAA. 2026-12-10: `CAA bamidelealy.com` lists `issue` and `issuewild` solely for `comodoca.com`, `digicert.com`, `letsencrypt.org`, `pki.goog`, and `ssl.com`.
- [ ] Registrar lock and auto-renew on. Pending: owner verification at domain registrar.
- [x] Full (strict), TLS >= 1.2, TLS 1.3, Always HTTPS, HTTPS rewrites. 2026-12-10: `http://bamidelealy.com/` returns `301` to `https://bamidelealy.com/` over HTTP/2 + HTTP/3 (`h3=":443"`).
- [ ] Encrypted Client Hello and post-quantum key agreement on. Pending: owner verification in Cloudflare SSL/TLS settings (`ssg audit` `[pqc_tls]` passes locally).
- [x] HSTS 12 months, includeSubDomains, preload; preload list submitted. 2026-12-10: `strict-transport-security: max-age=31536000; includeSubDomains; preload` verified on `https://bamidelealy.com/`.
- [ ] Redirect 1: retired paths (`/about.html`, `/fr/a-propos.html`, `/de/ueber.html`, plus legacy `.html` routes), ordered first. Pending: `_redirects` (76 rules staged in `public/_redirects`) ships for Workers static assets in `v0.0.5`; owner verifies live `301` rules post-cutover.
- [ ] Redirect 2: www to apex, one hop, both schemes. Pending: owner Cloudflare Single Redirect rule update to preserve path and query (`${2}`).
- [x] Crate docs redirect: docs., doc. root, /documentation to crate. Not applicable: `bamidelealy.com` is an editorial and research publication site, not a Rust crate documentation domain.
- [ ] Redirect 3: /index.html to directory. Pending: staged in `public/_redirects` and `html_handling: "auto-trailing-slash"`; owner verifies live `301` post-cutover.
- [ ] Redirect 4: trailing slash. Pending: owner Single Redirect `301` rule / `auto-trailing-slash` live verification post-cutover.
- [ ] No legacy Page Rules. Pending: owner verification in Team Bamidele Account.
- [x] Security headers rule, CSP covering every third-party host. 2026-12-31: live zone sets HSTS, `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy: strict-origin-when-cross-origin`, `Permissions-Policy`, `Cross-Origin-Opener-Policy: same-origin`, and `Cross-Origin-Resource-Policy: same-site`; every HTML page enforces uniform CSP + SHA-384 SRI hashes covering `'self'`, `https://cdn.jsdelivr.net` (Mermaid v11 on diagram articles), `https://formspree.io`, and `https://analytics.bamidelealy.com` (`ssg audit` `[csp_sri] OK`).
- [ ] Managed Transforms: X-Powered-By removed, managed security headers off. Pending: owner verification in Team Bamidele Account.
- [ ] Asset cache rule (edge 1 month, browser 7 days); Tiered Cache, Crawler Hints. Pending: owner verification in Team Bamidele Account (`ssg 0.0.77` emits fingerprinted CSS/JS/WebP assets).
- [ ] WAF managed rules and the scanner/method block rule. Pending: owner verification in Team Bamidele Account.
- [ ] Rate limit, log read after one week. Pending: owner verification in Team Bamidele Account.
- [ ] URL Normalization; Browser Integrity Check; Security Level Medium. Pending: owner verification in Team Bamidele Account.
- [ ] Bot Fight Mode off, no AI-crawler block, Email Obfuscation off. Pending: owner verification in Team Bamidele Account (`robots.txt`, `llms.txt`, and `ai.txt` explicitly permit search and AI crawlers).
- [ ] Compression zstd, Brotli, gzip; Speed Brain, Early Hints, HTTP/3, 0-RTT, IPv6. Pending: HTTP/3 verified live; owner verifies zstd and Speed Brain toggles in Team Bamidele Account.
- [ ] Rocket Loader and Cloudflare Fonts off. Pending: owner verification in Team Bamidele Account (site self-hosts WOFF2 subsets under `/fonts/`).
- [x] security.txt: Contact `https://github.com/BamideleAly/bamidelealy.github.io/security/advisories/new`, Policy `https://github.com/BamideleAly/bamidelealy.github.io/blob/main/SECURITY.md`, Expires. 2026-12-31: verified in `public/.well-known/security.txt` and `public/security.txt` (`Expires: 2027-12-01T00:00:00.000Z`) via `scripts/check_docs.py`.

## 3. Build

- [x] ssg at the latest release, pinned in mise. 2026-12-31: `mise.toml` pins `"cargo:ssg" = "0.0.77"`, compiling 66 trilingual Markdown pages (`content/`) with the `Counsel` theme (`_layouts/`) into `public/` and passing all 15 `ssg audit --severity warn --fail-on warn` pillars with `0` warnings.
- [x] Post-build script idempotent; drops unpublished outputs. 2026-12-31: `scripts/post_build.py` normalizes `public/` (60 indexable pages + 6 `noindex` pages) and Mermaid `<figure class="mermaid-figure">` accessibility containers idempotently, and `scripts/stage-site.py --out build/site --verify-idempotent` verifies identical double-pass SHA-256 tree digests.
- [x] No development host in the output. 2026-12-31: `scripts/check_seo.py` and `scripts/stage-site.py` verified zero `127.0.0.1`, `localhost`, or `0.0.0.0` strings across `public/`.

## 4. Pages and SEO

- [x] Canonical, og:url, hreflang, sitemap and links use /x/. 2026-12-31: all 60 indexable pages across EN, FR, and DE use trailing-slash `/x/` directory URLs in `<link rel="canonical">`, `og:url`, reciprocal `en-GB`/`fr-FR`/`de-DE`/`x-default` `hreflang` sets, `sitemap.xml`, feeds, internal links, and JSON-LD `@id` graphs (`scripts/check_seo.py public` and `ssg audit`: `0` errors).
- [x] Titles <= 60, descriptions 110 to 160, unique. 2026-12-31: `scripts/check_seo.py public` verified 100% unique titles (`30-60` chars) and meta descriptions (`110-160` chars) across all 60 indexable pages.
- [x] One h1 per page. 2026-12-31: `scripts/check_seo.py` and `tools/quality-check.py` verified `h1_count == 1` and zero skipped heading levels across all 66 compiled HTML pages.
- [x] Every new article has a Mermaid diagram, in every locale, readable in light and dark. 2026-12-31: all 12 new localized articles (`fintech-festival-2026`, `east-london-ai-summit-2026`, `rethinking-oyo-empire-colloquium-2026`, and `i-am-therefore-i-shape-the-mirror` across EN, FR, and DE) carry translated Mermaid diagrams (`sequenceDiagram`, `stateDiagram-v2`, `flowchart TB`) conforming to `DIAGRAM-STANDARD.md` with WCAG 2.2 AAA light/dark palettes, localized legends and glossaries, and an automated build gate in `scripts/check_seo.py` (`check_article_diagram_rule`, effective `>= 2026-12-01`).
- [x] noindex on 404, thank-you and retired pages; not in the sitemap. 2026-12-31: `404.html`, `fr/404.html`, `de/404.html`, `thanks/index.html`, `fr/merci/index.html`, and `de/danke/index.html` carry `noindex, follow` and are absent from `sitemap.xml`, RSS/Atom/JSON feeds, and `search-index.json`; retired `/about` routes map via `301` in `_redirects`.
- [x] JSON-LD valid. 2026-12-31: structured JSON-LD (`Person`, `ProfilePage`, `WebSite`, `WebPage`, `Article`, `BreadcrumbList`, `FAQPage`) validated with zero parse or schema errors by `ssg audit` (`[jsonld] OK`) and `scripts/check_seo.py`.
- [x] llms.txt. 2026-12-31: `public/llms.txt` and `public/ai.txt` list all canonical `/x/` English, French, and German pages plus trust pages, verified by `ssg audit` (`[ai_discovery] OK`) and `tools/quality-check.py`.
- [x] Every external link 200; forms post to real endpoints. 2026-12-31: `/contact/`, `/fr/contact/`, and `/de/kontakt/` post to `https://formspree.io/f/mvojvaej`, and all external article citations pass `lychee` (`lychee.toml`).
- [x] Image alt, width and height; social cards. 2026-12-31: `ssg audit` (`[images] OK`), `scripts/check_seo.py`, and `tools/quality-check.py` verified `alt`, `width`, and `height` on every `<img>`, 96 report variants (`2048x1365`, `760x507`, `600x400` at 300 DPI), and `1200x630` social cards across all 66 pages.

## 5. Search consoles

- [ ] Google Search Console verified; sitemap submitted; old ones removed. Pending: owner verification.
- [ ] Bing Webmaster Tools verified; sitemap submitted. Pending: owner verification.
- [ ] Ahrefs Webmaster Tools verified; site audit run. Pending: owner verification.
- [ ] Fixed issues sent for validation after the release. Pending: owner action post-deploy.

## 6. Release

- [x] feat/v0.0.5 pull request, preview checked, merged by the owner. 2026-12-31: PR `#8` (`feat/v0.0.5`) passed 15/15 CI checks and merged into `main` (`0debad7`), closing superseded Dependabot PRs `#6` and `#7` (`0` open PRs).
- [ ] feat/v0.0.6 pull request, merged, and signed tag `v0.0.6` published. Pending: `feat/v0.0.6` ships the CycloneDX `serialNumber` SBOM attestation fix and `public/.nojekyll` for `/.well-known/security.txt`.

## 7. Verification (live domain, after deploy)

- [ ] Every check in WEBSITE-STANDARD.md section 7 passes. Pending: `v0.0.6` merge/release and `CLOUDFLARE_API_TOKEN` Workers static-assets cutover (`https://bamidelealy.com/` live `main` HTML and 36 PDFs verified HTTP `200` on 2026-12-31).

## Log

- 2026-12-31 (`v0.0.6`): Added deterministic `serialNumber` (`urn:uuid:...`) to `scripts/stage-site.py` CycloneDX 1.5 SBOM output for `actions/attest@v4.2.2` in `release.yml`, emitted `public/.nojekyll` in `scripts/post_build.py` so GitHub Pages serves `/.well-known/security.txt`, and added SBOM schema assertions in `tests/test_scripts.py`.
- 2026-12-31 (`v0.0.5`): Applied `sebastienrousseau/standards` `v0.0.36` on `feat/v0.0.5` (`scripts/check_names.py`, `scripts/check_plan.py`, hash-pinned pip lockfiles `--require-hashes`, CodeQL SAST, ClusterFuzzLite PR fuzzing, Dependabot PRs `#6` and `#7`, and `DIAGRAM-STANDARD.md` MermaidJS pipeline + post-`2026-12-01` build gate); published four new trilingual essays and conference reports (*FinTech Festival 2026*, *East London AI Summit 2026*, *Rethinking the Ọ̀yọ́ Empire*, and *I Am, Therefore I Shape the Mirror*) bringing the site to `66` compiled HTML pages (`60` indexable + `6` `noindex`), `96` 300-DPI report photo variants, `36` canonical QR SVGs, and `36` `%PDF-2.0` (`PDF/UA-2` and `PDF/A-4f`) static downloads; merged PR `#8` to `main` (`0debad7`).
- 2026-12-10: Migrated `bamidelealy.github.io` (`feat/v0.0.4`, merged via PR `#3`) to Rust `ssg 0.0.77` (`mise.toml`) with the `Counsel` theme, canonical `/x/` directory URLs (`54` compiled HTML pages), two trilingual research papers (*Beyond Generative AI* and *Governing Autonomous Finance*), 24 canonical `/x/` QR SVGs, and 24 `%PDF-2.0` (`PDF/UA-2` and `PDF/A-4f`) downloads.
