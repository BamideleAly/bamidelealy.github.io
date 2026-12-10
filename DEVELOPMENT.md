<!-- SPDX-FileCopyrightText: 2026 Bamidele Aly -->
<!-- SPDX-License-Identifier: MIT -->

# Development

Local toolchain setup, `ssg 0.0.77` + `Counsel` build pipeline, single-gate verification, and release workflow for `bamidelealy.github.io` (`https://bamidelealy.com/`).

## Toolchain Setup

Required tools for running `make check`:

| Tool | Minimum Version | Purpose |
| :--- | :--- | :--- |
| Rust `ssg` (via `mise`) | `0.0.77` | Compiles `content/**/*.md` + `_layouts/` (`Counsel` theme) into `public/` and runs 15-pillar `ssg audit` (`mise.toml`) |
| Python | `3.11+` | Brand sync, post-build normalization, Ahrefs/GSC/Bing SEO gate, WCAG 2.2 AAA quality gate, unit tests, and complexity checks |
| Node.js | `20+` | `_layouts/*.js` and `workers/*.js` syntax checks and `npx` audit runners |
| GNU Make | `3.81+` | Single-command task orchestration (`make check`, `make build`, `make brand`) |

Install `ssg 0.0.77` locally with `mise`:

```bash
mise install
```

Optional tools for browser audits, link checking, and PDF regeneration:

- `ruff`, `codespell`, `reuse` (run automatically by `make lint` when installed, and enforced in CI)
- `markdownlint-cli2` via `npx --yes markdownlint-cli2@0.24.1`
- Google Chrome or Chromium + `pikepdf==10.7.2` and `qrcode[pil]==8.2` (`requirements-dev.txt`) for `npm run assets:articles` and `npm run print:report`
- `verapdf` for strict `PDF/A-4f` conformance verification (`npm run pdf:a4f`)
- `exiftool` for 300 DPI report-photography metadata checks
- `lychee` for external link checking (`make linkcheck`)

Install the optional Python PDF/QR packages when regenerating article assets:

```bash
python3 -m pip install -r requirements-dev.txt
```

## Single Verification Gate

`make check` is the single source of truth for local and CI verification:

```bash
make check
```

| Target | What It Runs |
| :--- | :--- |
| `make lint` | `scripts/check_docs.py` (README template headings, version sync, PR template sync, em-dash check, RFC 9116 `security.txt`), `scripts/brand_sync.py --check`, `scripts/check_complexity.py`, `scripts/check_lock.py`, `node --check`, plus `ruff`, `codespell`, `reuse lint`, and `markdownlint-cli2` |
| `make build` | `ssg build -f ssg.toml -q` into `public/`, `scripts/post_build.py` (canonical `/x/` normalization, Open Graph/Twitter/`hreflang`, localized RSS/Atom/JSON feeds, deterministic SBOM), `ssg audit --severity warn --fail-on warn --skip-network` (15 pillars), `scripts/check_seo.py public` (Ahrefs/GSC/Bing/WAVE gate), and `scripts/stage-site.py --verify-idempotent` |
| `make test` | `unittest` suite under `tests/` and structured conference-report compiler validation (`data/conference-reports/*.json`) |
| `make fuzz` | Replays adversarial HTML, JPEG/WebP, and JSON corpus fixtures under `fuzz/` |
| `make quality` | `scripts/check_seo.py public`, `tools/quality-check.py` (HTML landmarks, `>= 7.0:1` WCAG 2.2 AAA contrast tokens, `hreflang` sets, responsive/print image dimensions, 1200x630 social cards, QR SVGs, `%PDF-2.0` structure trees), and `tools/pdf-ua-audit.py --check` |
| `make reproducible` | Packages the compiled site twice under `SOURCE_DATE_EPOCH`, asserting byte-identical SHA-256 digests |

## Browser and PDF Audits

Start the production-header local server serving `public/` on `http://127.0.0.1:8081`:

```bash
make serve
```

In a second terminal, run the browser and PDF conformance checks:

```bash
npm run pa11y:report
npm run pa11y:trust
npm run lighthouse:report
npm run print:report
npm run pdf:a4f
```

## Complexity and Dependency Baselines

- **Complexity (`complexity-baseline.json`)**: every Python function in `tools/`, `scripts/`, and `tests/` stays within cyclomatic `10`, cognitive `15`, Halstead difficulty `30.0`, and `60` lines (`500` lines per file). The baseline is `{}` and may never gain entries.
- **Dependencies (`dependency-baseline.json`)**: `package-lock.json` carries `0` third-party packages; `requirements-dev.txt` carries `2` pinned asset-generation packages (`pikepdf`, `qrcode[pil]`). `scripts/check_lock.py` fails CI if either count rises.

## Branching and Release Model

1. Create `feat/v<next-version>` from `main` (incrementing by `0.0.1`).
2. Bump `VERSION`, `package.json`, `package-lock.json`, `CITATION.cff`, and `CHANGELOG.md` (`## [<next-version>] - YYYY-MM-DD`) together.
3. Run `make check` and confirm zero warnings or failures (and `git status --porcelain -- public` clean after `make build`).
4. Open a single pull request against `main` formatted with `.github/pull_request_template.md`.
5. Leave merging and signed annotated release tagging (`git tag -s v<version> -m "bamidelealy.github.io v<version>"`) to the human maintainer.
