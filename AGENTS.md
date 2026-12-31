<!-- SPDX-FileCopyrightText: 2026 Bamidele Aly -->
<!-- SPDX-License-Identifier: MIT -->

# AGENTS.md: Repository Instructions for AI Coding Agents

Mandatory instructions for every automated agent and contributor working in `bamidelealy.github.io` (`https://bamidelealy.com/`). Read `~/Code/AGENTS.md` and `~/Code/WEBSITE-STANDARD.md` in full before changing any file; where a rule below is more specific to this site, it wins.

## 1. What This Repository Is

`bamidelealy.github.io` is the multilingual (English, French, German) static web property and long-form accessible report publishing system for Bamidele Aly (`https://bamidelealy.com/`).

Its core value rests on four invariants:

1. **Rust `ssg 0.0.77` + `Counsel` theme static compilation**: the 66 pages (`content/**/*.md` validated against `content/content.schema.toml` with localized tokens synced from `brand.toml`) compile deterministically via `ssg 0.0.77` (`mise.toml`) and the `Counsel` theme (`_layouts/`, sourced from `themes/counsel` in `sebastienrousseau/ssg-themes.github.io`) into `public/` (`60` indexable canonical `/x/` directory pages + `6` `noindex` pages, with `301` legacy `.html` redirects in `_redirects`) for Cloudflare Workers static assets and GitHub Pages.
2. **Verified factual fidelity**: every biographical detail, institutional role, historical reference, and conference session citation comes strictly from verified source material. Never invent roles, dates, speakers, affiliations, awards, or contact details.
3. **WCAG 2.2 AAA, MermaidJS diagram, and print/PDF-A parity**: normal-text contrast tokens in `_layouts/styles.css` stay at `>= 7.0:1` across light (`>= 7.75:1`) and dark (`>= 7.45:1`) themes, every article exposes reader-mode semantics (`reader-content`, `<article role="article">`), every article dated `>= 2026-12-01` renders at least one accessible MermaidJS diagram (`DIAGRAM-STANDARD.md` and `WEBSITE-STANDARD.md` section 4), and every long-form note ships a tagged `%PDF-2.0` (`PDF/UA-2` and `PDF/A-4f`) asset under `assets/pdfs/` (`36` total) plus a canonical QR SVG under `assets/qr/` (`36` total).
4. **Strict multilingual and Search Console SEO parity**: every indexable page maintains unique titles (`30-60` chars) and descriptions (`110-160` chars), exact `og:url` == canonical `/x/` URL, `1200x630` social cards, reciprocal `en-GB`, `fr-FR`, `de-DE`, and `x-default` `hreflang` links, synchronized `search-index.json`, localized RSS feeds (`rss.xml`, `fr/rss.xml`, `de/rss.xml`), `atom.xml`, `feed.json`, and `sitemap.xml` alternates, enforced by `scripts/check_seo.py` and `ssg audit`.

## 2. Rules in Working Order

1. **Branch and version discipline**: start every iteration on `feat/v<next-version>`, advancing strictly by `0.0.1` (`0.0.4` -> `0.0.5`). Keep `VERSION`, `package.json`, `package-lock.json`, `CITATION.cff`, and the top `## [<version>]` heading in `CHANGELOG.md` identical.
2. **No new dependencies**: `dependency-baseline.json` caps npm packages at `0` and Python asset-generation packages at `2` (`pikepdf`, `qrcode[pil]`). Never add a runtime, build, test, or CI dependency without explicit human approval by name.
3. **Complexity and lint ceilings**: every Python file in `tools/`, `scripts/`, and `tests/` must stay at or under 500 lines and every function within cyclomatic `10`, cognitive `15`, Halstead difficulty `30`, and `60` lines (`complexity-baseline.json` is `{}` and may never grow).
4. **Cloudflare Account boundary**: analytics (`workers/analytics-wrangler.jsonc`) and site Workers (`wrangler.jsonc`) belong strictly to Team Bamidele Account (`85025fbd5f99d3e8b5a876155f6d35e7`), never to another Cloudflare account.
5. **Tone and character rules**: write direct, concrete, human prose. Never use em dashes (`U+2014`) in `README.md`, `CHANGELOG.md`, pull requests, release notes, or governance documentation.
6. **Commit and handover rules**: sign and sign off every commit (`git commit -s` with `Assisted-by:` trailer), follow `.github/pull_request_template.md`, never merge or tag without explicit human instruction for that exact PR/tag, and write any user-run commands to `/tmp/bamidelealy.github.io/<script>.sh` invoked via `zsh /tmp/bamidelealy.github.io/<script>.sh`.

## 3. Single Validation Gate

Run the repository's single gate before claiming any task is complete:

```bash
make check
```

`make check` runs `make lint` (README template conformance, version parity, `brand.toml` sync check, PR template parity, implementation plan structure check `scripts/check_plan.py`, identifier naming check `scripts/check_names.py`, SPDX/REUSE lint, Python ruff lint and format check, function complexity ceilings, dependency baseline lock check, codespell, markdownlint, JS syntax check, em-dash check), `make build` (`ssg 0.0.77` compilation into `public/`, `scripts/post_build.py` normalization and MermaidJS figure transformation, 15-pillar `ssg audit --severity warn --fail-on warn`, `scripts/check_seo.py` Ahrefs/GSC/Bing/diagram SEO gate, and idempotent staging into `build/site/`), `make test` (unit tests and conference compiler checks), `make fuzz` (seed corpus replay), `make quality` (full HTML, contrast, image dimension, social preview, QR, and PDF structure audit), and `make reproducible` (byte-identical double archive verification).

For browser-rendered accessibility, Lighthouse, or PDF regeneration checks against the local header server (`make serve`), also run `npm run pa11y:report`, `npm run pa11y:trust`, `npm run lighthouse:report`, and `npm run pdf:ua2-a4f` (requires Chrome and `verapdf`).

## 4. What to Leave Alone

- **`LICENSE` and page copyright lines**: the site belongs to Bamidele Aly (`© <YEAR> Bamidele Aly. All rights reserved.`), with the footer maker credit linking to `https://sebastienrousseau.com/` (`AGENTS.md` section 7.1.2 client-site rule). Do not alter the licence or copyright holder.
- **Generated binary and audit outputs**: do not hand-edit `public/**`, `assets/pdfs/*.pdf`, `assets/qr/*.svg`, `docs/PDF_UA_AUDIT.json`, or `docs/SOCIAL_PREVIEW_QA.json`; regenerate them through `make build`, `npm run assets:articles`, and `npm run pdf:audit`.
- **Baselines and gates**: never weaken a threshold in `scripts/check_seo.py`, `tools/quality-check.py`, `complexity-baseline.json`, or `dependency-baseline.json` to make a failing check pass.
