<!-- SPDX-FileCopyrightText: 2026 Bamidele Aly -->
<!-- SPDX-License-Identifier: MIT -->

# Changelog

All notable changes to `bamidelealy.github.io` are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions increment strictly by `0.0.1` (`v0.0.1` -> `v0.0.2` -> `v0.0.3` -> `v0.0.4`).

## [0.0.4] - 2026-12-10

### Added

- Migrated the entire 54-page trilingual (`en-GB`, `fr-FR`, `de-DE`) website to Rust `ssg 0.0.77` pinned in `mise.toml` (`cargo:ssg = "0.0.77"`) using the `Counsel` editorial theme (`_layouts/`, sourced from `themes/counsel` in `sebastienrousseau/ssg-themes.github.io`), typed Markdown sources (`content/**/*.md` validated against `content/content.schema.toml`), localized brand synchronization (`brand.toml` + `scripts/brand_sync.py`), and committed static output under `public/` (`243` files with SHA-384 Subresource Integrity hashes and zero `'unsafe-inline'` CSP directives).
- Canonical `/x/` directory URLs across all 48 indexable pages (`/projects/`, `/historian/`, `/studio/`, `/notes/<slug>/`, `/contact/`, `/accessibility/`, `/privacy/`, and French/German equivalents), permanent `301` redirect rules in `_redirects` covering all legacy `.html` and retired routes, idempotent post-build normalizer (`scripts/post_build.py`), and automated Search Console / Bing Webmaster Tools / Ahrefs / WAVE SEO gate (`scripts/check_seo.py`).
- Two trilingual (`en-GB`, `fr-FR`, `de-DE`) research articles authored by Bamidele Aly under `/notes/`, `/fr/notes/`, and `/de/notizen/`: *Beyond Generative AI: Data Protection, Technological Agency and Inclusive Economic Transformation in Africa* (`/notes/africa-ai-digital-sovereignty-economic-transformation/`) and *Governing Autonomous Finance: Data Trust, AI Agent Accountability and Prudential Resilience* (`/notes/governing-autonomous-finance/`), complete with responsive 300-DPI Unsplash photography, `1200x630` social cards, regenerated canonical QR SVGs (`24`), regenerated Apple-editorial A4 full-colour and monochrome-laser-balanced `%PDF-2.0` (`PDF/UA-2` and `PDF/A-4f`) static downloads (`24`, embedding `1800x1200` 300-DPI shadow-lifted sRGB imagery, `SF Pro Display` and `SF Pro Text` typography, asymmetric A4 editorial margins with dynamic `@page` running footers, `#00458f` `9.45:1` colour accents that print crisply on both colour and monochrome laser printers, and passing `veraPDF` `ua2` and `4f` with zero failed rules), and synchronized RSS (`rss.xml`, `fr/rss.xml`, `de/rss.xml`), Atom (`atom.xml`), JSON Feed (`feed.json`), `search-index.json`, `sitemap.xml`, `llms.txt`, and `ai.txt` entries.
- Canonical repository governance and compliance files (`LICENSE`, `LICENSES/MIT.txt`, `REUSE.toml`, `.compliance.yml`, `VERSION`, `AGENTS.md`, `DEVELOPMENT.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `GOVERNANCE.md`, `SUPPORT.md`, `CITATION.cff`, `.editorconfig`, `.markdownlint-cli2.yaml`, `.codespellrc`).
- RFC 9116 vulnerability disclosure metadata at `.well-known/security.txt` and `security.txt`.
- GitHub pull request template (`.github/pull_request_template.md`), structured issue forms (`.github/ISSUE_TEMPLATE/`), and weekly Dependabot configuration (`.github/dependabot.yml`).
- Deterministic release staging (`scripts/stage-site.py`), Cloudflare Workers static-assets configuration (`wrangler.jsonc` serving `./public`), and SHA-pinned GitHub Actions workflows for CI (`ci.yml`), Cloudflare Workers preview/production deploy (`deploy-cloudflare.yml`), GitHub Pages fallback deploy (`deploy-pages.yml`), tag-triggered reproducible release packaging (`release.yml`), and OpenSSF Scorecard (`scorecard.yml`).
- Automated enforcement scripts for README template conformance, version carrier parity, PR template sync, function complexity ceilings (`complexity-baseline.json` at `{}`), and dependency lock baselines (`dependency-baseline.json`).
- Architecture reference (`docs/ARCHITECTURE.md`), toolchain and stability policy (`docs/POLICIES.md`), per-site Cloudflare and SEO runbook (`docs/WEBSITE-RUNBOOK.md`), and scored implementation plan (`docs/IMPLEMENTATION-PLAN.md`).
- Committed SVG project mark (`.github/logo.svg`) and reproducible visual preview recipe (`scripts/render_demo.py`, `make demo`).

### Changed

- Rewrote `README.md` to the canonical 17-section `README-TEMPLATE.md` structure with verified `ssg 0.0.77` + `Counsel` repository metrics and commands.
- Refactored Python quality, PDF audit, inventory, SEO, post-build, and asset-generation scripts under `tools/` and `scripts/` so every file is under 500 lines and every function meets the complexity ceilings (cyclomatic `<= 10`, cognitive `<= 15`, Halstead difficulty `<= 30`, lines `<= 60`).
- Unified developer and CI entry points under `Makefile` (`make check`, `make build`, `make brand`) and `GNUmakefile`.
- Moved structured conference report JSON sources from `content/conference-reports/` to `data/conference-reports/` so `content/` exclusively serves `ssg` Markdown pages.

### Removed

- Superseded hand-authored root/locale `.html`, `styles*.css`, `script*.js`, and `search-data.json` source files (replaced by `content/**/*.md` + `_layouts/` -> `public/`), committed `.lighthouseci/` generated report dump (1.8 MB), and superseded `docs/ROADMAP_V0_0_3.md`.

## [0.0.3] - 2026-07-20

### Added

- Accessibility and privacy pages in English, French, and German (`accessibility.html`, `privacy.html`, `fr/accessibilite.html`, `fr/confidentialite.html`, `de/barrierefreiheit.html`, `de/datenschutz.html`).
- Consistent governance footer links, active navigation indicators, and language switchers on trust pages.
- Reader-mode hooks (`reader-content`) and `<article role="article">` semantics across long-form pages.
- A4 print stylesheet, automatic `<details>` disclosure expansion during printing, print source metadata block, and article toolbar PDF actions.
- Tagged `%PDF-2.0` (`PDF/A-4f`) static article PDFs (`assets/pdfs/`), canonical QR SVGs (`assets/qr/`), 1200x630 social preview cards (`assets/social/`), and QA manifests (`docs/SOCIAL_PREVIEW_QA.json`, `docs/PDF_UA_AUDIT.json`).
- First-party aggregate analytics hooks and privacy-preserving Cloudflare Worker backend (`workers/analytics-worker.js`).
- Weighted conference-session search entries, reusable conference-report template, scaffolding tool, and JSON compiler (`tools/build-conference-report.py`).
- Production-header local server (`tools/serve-with-headers.py`), site inventory generator (`tools/site-inventory.py`), unit tests (`tests/test_quality_check.py`), and CI quality workflow.

## [0.0.2] - 2026-05-18

### Added

- Baseline multilingual (English, French, German) static website with WCAG 2.2 contrast tokens, custom domain `bamidelealy.com`, localized RSS feeds, localized search indexes, `sitemap.xml`, `llms.txt`, and `ai.txt`.
