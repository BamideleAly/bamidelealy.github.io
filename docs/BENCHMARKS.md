<!-- SPDX-FileCopyrightText: 2026 Bamidele Aly -->
<!-- SPDX-License-Identifier: MIT -->

# Benchmarks

All measurements below are reproducible locally from the repository root using `make check` and the commands cited in Methodology.

## Headline Measurements (`v0.0.4`, measured 2026-12-10)

| Scenario | Result | Environment / Threshold |
| :--- | ---: | :--- |
| Full `ssg 0.0.77` build + post-build + 15-pillar `ssg audit` + SEO gate (`54` pages -> `public/`) | `< 1.50 s` | Rust `ssg 0.0.77` + Python 3.12 on macOS Apple Silicon (`make build`) |
| Full static quality + PDF structure gate (`54` HTML pages, `24` PDFs, `66` photos) | `< 0.50 s` | `make quality` (`tools/quality-check.py` + `tools/pdf-ua-audit.py`) |
| Minimum light-theme text contrast (`Counsel` `_layouts/styles.css`) | `7.75:1` | WCAG 2.2 Level AAA threshold `>= 7.0:1` |
| Minimum dark-theme text contrast (`Counsel` `_layouts/styles.css`) | `7.45:1` | WCAG 2.2 Level AAA threshold `>= 7.0:1` |
| Fingerprinted SRI CSS + JS payload (`styles.<hash>.css` + `main.<hash>.js`) | `62.3 KB` | `42,721 B` CSS + `19,546 B` deferred JS (`0` third-party runtime packages) |
| Lighthouse representative report audit (Performance / A11y / Best Practices / SEO) | `>= 95 / 100 / 100 / 100` | Enforced in `.github/workflows/ci.yml` (`browser-and-pdf` job) |

## Methodology

Re-run the deterministic local measurements:

```bash
# Measure full ssg 0.0.77 compilation, 15-pillar audit, SEO gate, and clean staging
/usr/bin/time -p make build

# Measure static HTML, contrast, image, QR, and PDF structure checks
/usr/bin/time -p make quality

# Inspect fingerprinted CSS and JS byte sizes in public/
wc -c public/styles.*.css public/main.*.js
```

Run the browser Lighthouse and WCAG2AAA Pa11y checks against the local production-header server (`make serve`):

```bash
npm run pa11y:report
npm run pa11y:trust
npm run lighthouse:report
```
