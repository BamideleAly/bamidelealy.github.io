<!-- SPDX-FileCopyrightText: 2026 Bamidele Aly -->
<!-- SPDX-License-Identifier: MIT -->

# Contributing

This repository publishes `https://bamidelealy.com/`, compiled by Rust `ssg 0.0.77` (`mise.toml`) using the `Counsel` theme (`_layouts/`, sourced from `themes/counsel` in `sebastienrousseau/ssg-themes.github.io`). Contributions must preserve factual accuracy, WCAG 2.2 AAA contrast and semantics, EN/FR/DE translation parity, Ahrefs / Google Search Console / Bing Webmaster Tools SEO compliance, reader-mode structure, and print/PDF-A quality.

## Before Opening a Pull Request

1. Work on the active `feat/v<next-version>` release branch (never directly on `main`, and keep at most one open PR targeting `main`).
2. Sign off every commit (`git commit -s`) using Conventional Commits (`<type>: <subject>`, maximum 50 characters, imperative mood, body wrapped at 72 characters).
3. Install the pinned `ssg 0.0.77` toolchain (`mise install`) and run the single verification gate:

   ```bash
   make check
   ```

4. When modifying `_layouts/`, CSS tokens, or long-form articles in `content/`, also run the browser and PDF checks against `make serve`:

   ```bash
   npm run pa11y:report
   npm run pa11y:trust
   npm run lighthouse:report
   npm run print:report
   npm run pdf:a4f
   ```

## Page, SEO, and Editorial Invariants

- Edit source pages in `content/**/*.md` (validated against `content/content.schema.toml`) and shared site tokens in `brand.toml` (`python3 scripts/brand_sync.py`); never hand-edit generated files inside `public/`.
- Every indexable page must use a trailing-slash `/x/` canonical URL, unique title (`30-60` chars), unique meta description (`110-160` chars), exact `og:url` == canonical URL, `1200x630` social card, single `<main id="main-content" class="reader-content">`, single `<h1>` with zero skipped heading levels, and reciprocal `en-GB`, `fr-FR`, `de-DE`, and `x-default` `hreflang` links (`scripts/check_seo.py public`).
- Long-form notes, reports, and governance notices use `<article role="article">`.
- Keep `404.html`, `fr/404.html`, `de/404.html`, `thanks/index.html`, `fr/merci/index.html`, and `de/danke/index.html` marked `noindex, follow` and excluded from `sitemap.xml`, feeds, and `search-index.json`.
- Map any retired or renamed route via a `301` entry in `_redirects`.

## Image and Asset Invariants

- Every `<img>` requires descriptive `alt` text and explicit `width` and `height` attributes, using `< 256 KB` WebP sources for inline web delivery (`ssg audit` `[images]`).
- Commercialising Quantum report sets maintain `2048x1365` masters, `760x507` medium variants, `600x400` small variants, and 300 DPI metadata under `assets/reports/`.
- Social preview cards under `assets/social/` must be `1200x630` JPEGs matching `og:image:width` and `og:image:height`.

## Documentation and Hygiene Rules

- Follow `.github/pull_request_template.md` without em dashes (`U+2014`) or AI filler.
- Update `README.md` (preserving the exact heading order of `~/Code/README-TEMPLATE.md`), `CHANGELOG.md`, and `docs/RELEASE_CHECKLIST.md` when gates, page counts, or workflows change.
- Add no third-party dependencies without explicit maintainer approval (`dependency-baseline.json`).
