<!-- SPDX-FileCopyrightText: 2026 Bamidele Aly -->
<!-- SPDX-License-Identifier: MIT -->

# Ecosystem Comparison

How `bamidelealy.github.io` compares against common architectures used for multilingual professional portfolios and long-form technical or conference publishing.

| Architecture | Runtime JS Framework | WCAG 2.2 AAA Token Gate | Tagged `PDF/A-4f` per Article | Zero Third-Party Trackers | Reciprocal EN/FR/DE `hreflang` & SEO Gate |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **bamidelealy.github.io (`ssg 0.0.77` + `Counsel`)** | **None (`0` npm runtime deps)** | **Enforced (`>= 7.45:1` min)** | **Yes (24 `%PDF-2.0` files)** | **Yes (first-party KV only)** | **Enforced (`ssg audit` + `check_seo.py`)** |
| Next.js / Astro MDX blog | Hydrated client bundle / Node build | Manual or AA plugin | Manual browser print only | Often ships third-party beacons | Plugin-dependent |
| Hosted CMS (Ghost / Substack / Medium) | Platform bundle | Theme-dependent (typically AA) | None | Platform analytics & cookies | Separate publications or none |
| Raw branch-deployed HTML | None | Unchecked | None | Manual | Manual (prone to drift) |

## Evidence in This Repository

- **Zero runtime dependency lock**: [`package-lock.json`](../package-lock.json) and [`dependency-baseline.json`](../dependency-baseline.json) verify `0` third-party npm packages, while [`mise.toml`](../mise.toml) pins Rust `ssg 0.0.77` and [`_layouts/`](../_layouts/) implements the `Counsel` theme (`62.3 KB` fingerprinted CSS + JS with SHA-384 Subresource Integrity).
- **Mathematical contrast gate**: [`tools/quality_media.py`](../tools/quality_media.py) parses `:root` and `[data-theme="dark"]` in [`_layouts/styles.css`](../_layouts/styles.css) on every `make check`, verifying `>= 7.75:1` in light mode and `>= 7.45:1` in dark mode across all foreground/surface pairs.
- **Archival PDF/A-4f artifacts**: [`tools/pdf-ua-audit.py`](../tools/pdf-ua-audit.py) and [`docs/PDF_UA_AUDIT.json`](PDF_UA_AUDIT.json) verify all 24 localized essays, research papers, and conference reports carry `%PDF-2.0` headers, `/StructTreeRoot` tag trees, sRGB ICC output intents, and `PDF/A-4f` XMP metadata (`24/24` passing `veraPDF` `4f`).
- **Multilingual discovery and Search Console parity**: [`scripts/check_seo.py`](../scripts/check_seo.py), `ssg audit --severity warn --fail-on warn`, and [`tools/quality-check.py`](../tools/quality-check.py) verify unique titles (`30-60` chars) and descriptions (`110-160` chars), canonical `/x/` URLs, reciprocal `en-GB`, `fr-FR`, `de-DE`, and `x-default` `hreflang` alternates, localized RSS/Atom/JSON feeds, and `search-index.json` parity on every run.
