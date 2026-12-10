<!-- SPDX-FileCopyrightText: 2026 Bamidele Aly -->
<!-- SPDX-License-Identifier: MIT -->

# ADR 0001: Rust SSG 0.0.77 and Counsel Theme Static Compilation with Cloudflare Workers and PDF/A-4f Assets

- **Status**: Accepted
- **Date**: 2026-12-10
- **Context**: `bamidelealy.github.io` (`v0.0.4`)

## Context

`https://bamidelealy.com/` publishes 54 multilingual pages across English (`en-GB`), French (`fr-FR`), and German (`de-DE`), including 48 indexable `/x/` pages (long-form research papers, essays, and conference field reports with 300 DPI responsive photography, interactive session rosters, expandable FAQs, canonical QR print footers, and 24 downloadable archival PDFs) plus 6 `noindex` utility pages (`404` and thank-you routes).

Three architectural requirements governed the `v0.0.4` platform upgrade under `sebastienrousseau/standards` and `WEBSITE-STANDARD.md`:

1. **Standardized static compilation**: hand-maintaining 50+ separate root `.html` files created asset-reference drift (`styles.css` vs `styles.min.css`), mixed `.html` and directory URLs, and manual feed/sitemap synchronization across three locales.
2. **Search Console and WCAG 2.2 AAA rigor**: every indexable page must pass all 15 `ssg audit` pillars (`0` warnings) alongside strict Ahrefs, Google Search Console, and Bing Webmaster Tools metadata bounds (`30-60` char unique titles, `110-160` char unique descriptions, exact `og:url` == canonical `/x/`, reciprocal `hreflang` alternates, and `>= 7.0:1` AAA contrast).
3. **Clean edge deployment and archival print fidelity**: deploying raw repository roots exposed repository-only scripts and tests, whereas Cloudflare Workers static assets and GitHub Pages require an isolated `public/` directory with `301` legacy `.html` redirects (`_redirects`) and tagged `%PDF-2.0` (`PDF/A-4f`) static downloads.

## Decision

1. **Compile the site with Rust `ssg 0.0.77` pinned in `mise.toml` (`"cargo:ssg" = "0.0.77"`) and the `Counsel` theme (`_layouts/`, adapted from `themes/counsel` in `sebastienrousseau/ssg-themes.github.io`)**, backed by `brand.toml` (`scripts/brand_sync.py`) and schema-validated Markdown sources (`content/**/*.md` + `content/content.schema.toml`).
2. **Standardize on canonical `/x/` directory URLs in committed `public/` (`243` files)** via `scripts/post_build.py`, shipping 64 `301` legacy `.html` and retired-route rules in `_redirects` and enforcing 100% Search Console parity via `ssg audit --severity warn --fail-on warn` and `scripts/check_seo.py public`.
3. **Target Cloudflare Workers static assets (`wrangler.jsonc` serving `./public` + `workers/notFound.js`) in Team Bamidele Account (`85025fbd5f99d3e8b5a876155f6d35e7`)** alongside an explicit SHA-pinned GitHub Pages Actions workflow (`deploy-pages.yml`) and `SOURCE_DATE_EPOCH`-reproducible release archives (`scripts/stage-site.py`).
4. **Retain headless Chrome tagged-PDF export post-processed with `pikepdf`** against the `Counsel`-styled `public/` output to guarantee `%PDF-2.0` (`PDF/A-4f`) compliance across all 24 localized articles (`24/24` passing `veraPDF` `4f`) without overclaiming `PDF/UA-2` compliance.

## Consequences

- Every HTML page shares fingerprinted SHA-384 SRI CSS and JS bundles (`62.3 KB` uncompressed total) with `7.75:1` light and `7.45:1` dark minimum WCAG 2.2 AAA contrast.
- `dependency-baseline.json` holds runtime/build npm packages at `0` and offline asset-generation Python packages at `2` (`pikepdf`, `qrcode[pil]`).
- All 54 compiled HTML pages, 15 `ssg audit` pillars, Search Console SEO rules, and 24 `PDF/A-4f` documents are verified deterministically by `make check`.
