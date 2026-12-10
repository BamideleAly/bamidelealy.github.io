<!-- SPDX-FileCopyrightText: 2026 Bamidele Aly -->
<!-- SPDX-License-Identifier: MIT -->

# Release Checklist

Run this checklist before opening or tagging every `0.0.x` release on `bamidelealy.github.io`.

## 1. Hygiene and Version Parity

- Confirm zero open GitHub issues (`gh issue list -R BamideleAly/bamidelealy.github.io --state open`) and clean `npm audit` / `pip-audit`.
- Confirm work sits on `feat/v<next-version>`, advancing strictly by `0.0.1`.
- Confirm `VERSION`, `package.json`, `package-lock.json`, `CITATION.cff`, and the top `## [<version>]` section in `CHANGELOG.md` match.

## 2. SSG Build, SEO, and Internationalisation

- Confirm `mise.toml` pins the expected `cargo:ssg` release (`0.0.77`) and `python3 scripts/brand_sync.py --check` exits `0`.
- Confirm every indexable page in `public/` uses a canonical `/x/` directory URL, one `<main id="main-content" class="reader-content">`, one `<h1>`, unique title (`30-60` chars), unique description (`110-160` chars), `1200x630` social card, and Content-Security-Policy + SHA-384 SRI hashes (`python3 scripts/check_seo.py public`).
- Confirm EN (`en-GB`), FR (`fr-FR`), DE (`de-DE`), and `x-default` `hreflang` links are reciprocal across all 48 indexable pages.
- Confirm `404.html`, `fr/404.html`, `de/404.html`, and thank-you pages carry `noindex, follow` and are absent from `sitemap.xml`, feeds, and `search-index.json`.
- Confirm `ssg audit -f ssg.toml -o public --severity warn --fail-on warn --skip-network` passes all 15 pillars with `0` errors and `0` warnings.
- Confirm `_redirects`, `search-index.json`, `rss.xml`, `fr/rss.xml`, `de/rss.xml`, `atom.xml`, `feed.json`, `sitemap.xml`, `llms.txt`, `ai.txt`, `.well-known/security.txt`, and `security.txt` are current in `public/`.

## 3. Single Gate and Reproducibility

Run the full deterministic verification suite:

```bash
make check
```

Confirm:

- `docs: consistent` (`README.md` matches `README-TEMPLATE.md`, zero em dashes, SHA-pinned Actions)
- `brand_sync: templates match brand.toml`
- `complexity: every function within {'cyclomatic': 10, 'cognitive': 15, 'halstead': 30.0, 'lines': 60}`
- `dependencies: within baseline (npm=0, pip=2)`
- `ssg audit` (15/15 pillars `OK`) and `check_seo: audited 54 HTML pages in public (0 error(s))`
- Unit tests and fuzz seed corpus replay pass
- `build/site` stages cleanly and `reproducible: both release archives byte-identical`
- `Static quality checks passed.` and `Audited 24 PDFs`

## 4. Browser, Accessibility, and PDF/A-4f Checks

With `make serve` running on `http://127.0.0.1:8081`:

```bash
npm run pa11y:report
npm run pa11y:trust
npm run lighthouse:report
npm run print:report
npm run pdf:a4f
```

## 5. Tagging and Post-Publish Audit (Maintainer Only)

- Tag format: `v<VERSION>` with signed annotated message `bamidelealy.github.io v<VERSION>`.
- GitHub Release title: `bamidelealy.github.io <VERSION>` (no leading `v`).
- After release publication, inspect `gh release view v<VERSION> --json name,body` and verify live checks in [`docs/WEBSITE-RUNBOOK.md`](WEBSITE-RUNBOOK.md).
