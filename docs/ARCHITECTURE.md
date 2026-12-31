<!-- SPDX-FileCopyrightText: 2026 Bamidele Aly -->
<!-- SPDX-License-Identifier: MIT -->

# Architecture

`bamidelealy.github.io` powers `https://bamidelealy.com/`, a multilingual static web property and accessible long-form report publishing system compiled by Rust `ssg 0.0.77` (`mise.toml`) using the `Counsel` theme (`themes/counsel` from `sebastienrousseau/ssg-themes.github.io`).

## 1. Data Model and Directory Layout

The repository separates Markdown content, `brand.toml` site identity tokens, `Counsel` Tera templates, structured report definitions, verification scripts, compiled `public/` static output, and edge Workers without introducing any client-side JavaScript framework or third-party npm packages:

```text
bamidelealy.github.io/
├── mise.toml, ssg.toml         # Rust ssg 0.0.77 toolchain pin and trilingual config
├── brand.toml                  # Canonical site identity, localized UI copy, Formspree ID
├── content/
│   ├── content.schema.toml     # Frontmatter schema validated during ssg build
│   ├── *.md, notes/*.md        # 22 English pages (20 indexable + thanks + 404)
│   ├── fr/**/*.md              # 22 French pages (20 indexable + merci + 404)
│   └── de/**/*.md              # 22 German pages (20 indexable + danke + 404)
├── _layouts/                   # Counsel theme templates, WCAG 2.2 AAA + Mermaid CSS/JS
├── assets/
│   ├── fonts/                  # Self-hosted Atkinson Hyperlegible WOFF2 subsets
│   ├── icons/                  # PWA and Apple Touch icons
│   ├── diagrams/               # Localized Ile Owo architecture SVGs (EN/FR/DE)
│   ├── pdfs/                   # 36 tagged %PDF-2.0 (PDF/UA-2 + PDF/A-4f) static PDFs
│   ├── qr/                     # 36 canonical /x/ article QR SVGs for print footers
│   ├── reports/                # 96 responsive 300 DPI JPEG + WebP report photos
│   └── social/                 # 13 1200x630 Open Graph / Twitter social cards
├── data/conference-reports/    # Structured JSON sources for conference reports
├── public/                     # Committed ssg 0.0.77 output (66 HTML pages)
├── _redirects                  # 301 map from legacy .html and retired routes to /x/
├── scripts/                    # post_build, check_seo, brand_sync, stage-site, gates
├── tools/                      # HTML/contrast/media quality check, PDF/A-4f audit, server
├── tests/ and fuzz/            # Unit tests and committed parser seed corpus replay
├── workers/                    # First-party KV analytics Worker and localized 404 handler
└── wrangler.jsonc              # Cloudflare Workers static-assets config (./public)
```

## 2. Deterministic Build and SEO Pipeline (`make build`)

`make build` runs an idempotent four-stage compilation and verification pipeline:

1. **Brand token verification (`scripts/brand_sync.py --check`)**: ensures localized navigation, search modal strings, maker attribution, and the Formspree endpoint (`https://formspree.io/f/mvojvaej`) in `_layouts/` match `brand.toml`.
2. **Rust `ssg 0.0.77` compilation (`ssg build -f ssg.toml`)**: validates all 66 `content/**/*.md` pages against `content/content.schema.toml`, renders `Counsel` templates (`_layouts/`), fingerprints CSS and JS bundles with SHA-384 Subresource Integrity (`integrity="sha384-..."`), wraps report images in responsive `<picture>` elements, and emits `sitemap.xml`, `robots.txt`, `rss.xml`, `atom.xml`, `feed.json`, `search-index.json`, `llms.txt`, and `manifest.json` into `public/`.
3. **Post-build normalization (`scripts/post_build.py` + `scripts/mermaid_diagrams.py`)**: transforms Mermaid code fences into accessible `<figure class="mermaid-figure">` containers with localized legend chips, solid-vs-dashed connector semantics, and terms glossaries (`DIAGRAM-STANDARD.md`); rewrites canonical `/x/` directory paths, reciprocal `en-GB`/`fr-FR`/`de-DE`/`x-default` `hreflang` sets, and JSON-LD `@id` graphs across all 60 indexable pages; excludes `noindex` pages (`404` and thank-you routes) from `sitemap.xml`, feeds, and `search-index.json`; generates localized `/fr/rss.xml` and `/de/rss.xml` feeds; stages `_redirects`, `ai.txt`, and RFC 9116 `.well-known/security.txt` + `security.txt`; and prunes redundant `public/optimized/` intermediates.
4. **15-pillar `ssg audit`, Search Console SEO gate, and clean staging**: runs `ssg audit --severity warn --fail-on warn --skip-network` (`0` warnings across all 15 pillars), runs `scripts/check_seo.py public` (Ahrefs, Google Search Console, Bing Webmaster Tools, and post-`2026-12-01` Mermaid diagram bounds), and runs `scripts/stage-site.py --verify-idempotent` to verify byte-identical SHA-256 tree digests in `build/site/` with zero `localhost` or `127.0.0.1` leakage.

## 3. Edge Delivery and First-Party Analytics

- **Static assets (`wrangler.jsonc`)**: deploys `./public` to Cloudflare Workers static assets in Team Bamidele Account (`85025fbd5f99d3e8b5a876155f6d35e7`), with `bamidelealy-preview` on `workers.dev` for `feat/**` branches and `bamidelealy` bound to `bamidelealy.com/*` on `main`.
- **Legacy `.html` and retired path `301` redirects (`_redirects`)**: maps every pre-`v0.0.4` `.html` permalink and retired `/about` route cleanly to its canonical `/x/` directory URL.
- **Hard 404 status (`workers/notFound.js`)**: intercepts direct requests to `/404`, `/fr/404`, and `/de/404` variants so localized not-found pages return HTTP `404` rather than soft `200` responses.
- **Fallback origin (`.github/workflows/deploy-pages.yml`)**: deploys `public/` to GitHub Pages via `actions/deploy-pages`.
- **Aggregate analytics (`workers/analytics-worker.js`)**: receives `POST` beacons at `https://analytics.bamidelealy.com/` from allowlisted origins and increments `YYYY-MM-DD:event:path` counters in Cloudflare KV with a 400-day TTL and zero personal identifiers.

## 4. Verification Architecture (`make check`)

Every commit passes six layered gates via `make check`:

1. **Governance and code hygiene (`make lint`)**: `scripts/check_docs.py` (README template heading order, version parity across 5 carriers, PR template parity, zero em dashes, SHA-pinned Actions), `scripts/check_plan.py`, `scripts/check_names.py`, `scripts/brand_sync.py --check`, `scripts/check_complexity.py` (`complexity-baseline.json` at `{}`), `scripts/check_lock.py` (`dependency-baseline.json`), `ruff`, `codespell`, `reuse lint`, `markdownlint-cli2`, and `node --check`.
2. **Compilation, 15-pillar audit, and SEO gate (`make build`)**: `ssg 0.0.77` build, `scripts/post_build.py`, `ssg audit` (`0` warnings), `scripts/check_seo.py public` (`0` errors across 66 pages), and double-pass SHA-256 tree equivalence.
3. **Unit and compiler verification (`make test`)**: unit tests across `tests/` and schema checks across `data/conference-reports/*.json`.
4. **Adversarial corpus replay (`make fuzz`)**: replays malformed HTML, corrupt JPEG/WebP headers, and XSS/boundary JSON fixtures in `fuzz/corpus/`, backed by ClusterFuzzLite continuous PR fuzzing (`.clusterfuzzlite/`, `fuzz/fuzz_parsers.py`).
5. **Static quality and PDF conformance (`make quality`)**: `tools/quality-check.py` across all 66 compiled HTML pages, `Counsel` WCAG 2.2 AAA token pairs (`>= 7.75:1` light, `>= 7.45:1` dark), 96 responsive report images, 36 canonical `/x/` QR SVGs, and 36 `%PDF-2.0` (`PDF/UA-2` and `PDF/A-4f`) structure trees (`tools/pdf-ua-audit.py`).
6. **Reproducible release packaging (`make reproducible`)**: double-build `SOURCE_DATE_EPOCH`-normalized `.tar.gz` hash comparison and CycloneDX 1.5 SBOM emission.
