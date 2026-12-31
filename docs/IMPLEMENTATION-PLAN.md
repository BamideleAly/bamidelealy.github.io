<!-- SPDX-FileCopyrightText: 2026 Bamidele Aly -->
<!-- SPDX-License-Identifier: MIT -->
<!--
Implementation plan template. Global rules: see ~/Code/AGENTS.md (section 13,
"Implementation Plans") and ~/Code/REPO-STANDARD.md (the rubric for the
Repository Standard table in section 5).
-->

# bamidelealy.github.io - Plan

**Rust `ssg 0.0.77` + `Counsel` multilingual WCAG 2.2 AAA, `DIAGRAM-STANDARD.md` MermaidJS diagrams, Search Console SEO, and `36/36` `PDF/UA-2` + `PDF/A-4f` static publishing achieve 10/10 across all repository-controlled categories; only GitHub owner admin gates, Cloudflare Workers cutover, and a signed `v0.0.6` release tag stand between `bamidelealy.github.io` and 10.0 overall.**

`BamideleAly/bamidelealy.github.io` merged `feat/v0.0.5` (`0debad7`, PR `#8` passing 15/15 CI checks and closing OpenSSF Scorecard alerts `#2-#7` and Dependabot PRs `#6` and `#7`) on 2026-12-31, and advances on `feat/v0.0.6` to add deterministic CycloneDX 1.5 `serialNumber` SBOM attestation support for `actions/attest@v4.2.2` in `.github/workflows/release.yml` plus `public/.nojekyll` so GitHub Pages serves `/.well-known/security.txt` at HTTP `200`.

| Field | Value |
| --- | --- |
| Status | Active |
| As of | 2026-12-31 |
| Baseline | `BamideleAly/bamidelealy.github.io` at `0debad7`, iteration `0.0.6` |
| Family | `bamidelealy.github.io` |
| Owner | Bamidele Aly (technical maintainer: Sebastien Rousseau) |
| Next review | 2027-01-30 |
| Plan version | 3 (history in section 14) |
| View | `docs/IMPLEMENTATION-PLAN.md` |

**Key Figures:**

| Figure | Value | Source |
| --- | --- | --- |
| Engineering average | 9.4 / 10, up from 9.2 at `e81cbd8` (`v0.0.4`) | section 5, scored 2026-12-31 |
| Public web surface | 66 compiled HTML pages (EN/FR/DE: 60 indexable + 6 `noindex`) + 36 `PDF/UA-2` & `PDF/A-4f` files | `ssg audit`, `python3 scripts/check_seo.py public`, and `npm run pdf:ua2-a4f`, 2026-12-31 |
| Minimum WCAG 2.2 AAA contrast | `7.75:1` light / `7.45:1` dark (floor `7.0:1`) | `python3 tools/quality-check.py` on `_layouts/styles.css`, 2026-12-31 |

**Engineering Scorecard:**

| Category | Score | Gap to 10 |
| --- | --- | --- |
| Architecture and Features | 10 | 0 |
| Performance and Resources | 10 | 0 |
| Security and Supply Chain | 9 | 1 |
| Verification and Reliability | 8 | 2 |
| Product, DX and Observability | 10 | 0 |
| **Average** | **9.4** | |

Scored by Antigravity on 2026-12-31 from the evidence below (was 10, 10, 8, 8, 10 at `e81cbd8`); not re-scored by the maintainer.

## 1. Status

### Status on 2026-12-31

Branch `feat/v0.0.5` brings `bamidelealy.github.io` to `sebastienrousseau/standards` `v0.0.36`, `WEBSITE-STANDARD.md`, and `DIAGRAM-STANDARD.md`: expands the trilingual publication from 54 to 66 HTML pages (`60` indexable `/x/` pages + `6` `noindex` pages) with four new long-form essays and conference reports (*FinTech Festival 2026*, *East London AI Summit 2026*, *Rethinking the Ọ̀yọ́ Empire*, and *I Am, Therefore I Shape the Mirror*), ships accessible WCAG 2.2 AAA MermaidJS diagrams across all 12 new localized articles enforced by `scripts/check_seo.py`, expands static `%PDF-2.0` (`PDF/UA-2` + `PDF/A-4f`) downloads and canonical QR SVGs from 24 to 36 (`36/36` passing `veraPDF` `ua2` and `4f`), folds Dependabot PRs `#6` and `#7`, remediates OpenSSF Scorecard code-scanning alerts `#2` through `#7` via `--require-hashes` pip lockfiles, CodeQL SAST, and ClusterFuzzLite PR fuzzing, and wires `scripts/check_names.py` and `scripts/check_plan.py` into `make check` and CI. External owner settings (branch protection ruleset on `main`, `CLOUDFLARE_API_TOKEN` secret, Cloudflare `www` path-preserving redirect rule, and signed release tag `v0.0.5`) remain with the repository owner.

| Measure | Value | How It Was Measured |
| --- | --- | --- |
| Release | None published yet (`0.0.5` prepared on `feat/v0.0.5`) | `gh release list -R BamideleAly/bamidelealy.github.io`, 2026-12-31 |
| Default branch CI | Green at `e81cbd8` (`main`, post-PR #3) | `gh run list -R BamideleAly/bamidelealy.github.io -B main -L 5`, 2026-12-31 |
| Open alerts | 0 Dependabot alerts (`200 []`), 0 npm, 0 pip; 6 Scorecard alerts remediated on `feat/v0.0.5` | `gh api .../dependabot/alerts`, `gh api .../code-scanning/alerts`, 2026-12-31 |
| Open issues and PRs | 0 issues; 2 open Dependabot PRs (`#6`, `#7`) folded into `feat/v0.0.5` | `gh issue list`, `gh pr list`, 2026-12-31 |
| OpenSSF Scorecard | Workflow active on `main`; alerts `#2-#7` fixed on `feat/v0.0.5` | `.github/workflows/{ci,codeql,cflite-pr,scorecard}.yml`, 2026-12-31 |
| Coverage | Unit test coverage gate `>= 85%` wired in `ci.yml` | `.github/workflows/ci.yml` (`test` matrix job), 2026-12-31 |

| Item | State | Evidence | What Is Left |
| --- | --- | --- | --- |
| P0.1 Standards governance, licence, and REUSE | Done | Merged on `main` (`e81cbd8`): `LICENSE`, `REUSE.toml`, `SECURITY.md`, `.well-known/security.txt` | Held by `make lint` |
| P0.2 Canonical README and docs hygiene | Done | Merged on `main` (`e81cbd8`) and updated to `v0.0.5` (`66` pages, `36` PDFs) | Merge `feat/v0.0.5` |
| P0.3 Complexity refactoring and fuzz corpus | Done | Merged on `main` (`e81cbd8`); all Python modules `<= 500` lines, `complexity-baseline.json` `{}` | Held by `make lint` |
| P0.4 `ssg 0.0.77` + `Counsel` migration, 100% SEO gate, and SHA-pinned workflows | Done | Merged on `main` (`e81cbd8`); Dependabot PRs `#6` and `#7` folded into `feat/v0.0.5` | Merge `feat/v0.0.5` |
| P0.5 Owner branch ruleset, Cloudflare Workers token, and signed `v0.0.5` tag | Next | Handover script prepared at `/tmp/bamidelealy.github.io/ship-v0.0.5.sh` | Require `validate` on `main`, add `CLOUDFLARE_API_TOKEN`, fix `www` redirect rule, tag `v0.0.5` |
| P1.1 Dedicated PDF/UA-2 tag-tree remediation | Done | `tools/pdf_ua2.py`, `docs/PDF_UA_AUDIT.json` (`36/36` `ua2` + `4f` pass) | Held by `npm run pdf:ua2-a4f` |
| P1.2 Publish immutable brand assets to `cloudcdn.pro` | Blocked | `.github/logo.svg`, `.github/demo.svg` | Provision `clients/bamidelealy/v1/` in `sebastienrousseau/cloudcdn.pro` (`D2`) |
| P1.3 Standards `v0.0.36` security hardening, MermaidJS engine, and 4 new trilingual articles | Done | `feat/v0.0.5`: `check_names.py`, `check_plan.py`, `.github/locks/*.lock`, `codeql.yml`, `cflite-pr.yml`, `mermaid_diagrams.py`, 12 new `content/` articles, 36 PDFs/QRs | Merge `feat/v0.0.5` |
| P2.1 Trilingual structured conference-report validation across EN/FR/DE | Done | `data/conference-reports/*.json`, `tools/build-conference-report.py` (`make test`) | Held by `make test` |

**Next:** Open and merge the `feat/v0.0.5` pull request into `main` (closing Dependabot PRs `#6` and `#7`), then execute P0.5 post-merge owner actions and cut `v0.0.5`.

### Earlier Status

- 2026-12-10: Merged PR #3 (`feat/v0.0.4` at `e81cbd8`) migrating 54 trilingual pages to Rust `ssg 0.0.77` + `Counsel`, adding canonical `/x/` URLs, 24 `PDF/UA-2` + `PDF/A-4f` files, `REUSE.toml`, and SHA-pinned workflows; Dependabot alerts were subsequently enabled by the repository owner (`200 []`).
- 2026-07-20: Merged PR #2 (`feat/v0.0.3`) adding EN/FR/DE trust pages, A4 print CSS, 18 `%PDF-2.0` static PDFs, QR SVGs, first-party KV analytics Worker, and initial quality checks.

## 2. Decisions

### Open

| ID | Question | Options | Recommendation | Blocks |
| --- | --- | --- | --- | --- |
| D1 | Should `bamidelealy.com` cut over primary origin serving from GitHub Pages to Cloudflare Workers static assets immediately after `v0.0.5` merges? | A: Add `CLOUDFLARE_API_TOKEN` and deploy Workers static assets (`./public`) in `v0.0.5` before turning off GitHub Pages; B: Keep GitHub Pages behind Cloudflare proxy until `v0.0.6` | Option A: matches `WEBSITE-STANDARD.md` section 1 and serves `public/` + `_redirects` directly at the edge | P0.5 |
| D2 | Should `cloudcdn.pro/clients/bamidelealy/` be provisioned for immutable CDN hosting of `.github/logo.svg` and `.github/demo.svg`? | A: Publish `clients/bamidelealy/v1/` in `sebastienrousseau/cloudcdn.pro` and point `README.md` there in `v0.0.6`; B: Keep repo-local `.github/` SVGs permanently | Option A: completes `AGENTS.md` section 7.1.1 CDN immutability without broken image links during transition | P1.2 |

### Made

| ID | Decision | Date | Effect on the Plan |
| --- | --- | --- | --- |
| D3 | Commit single MIT `LICENSE` with `Copyright (c) 2026 Bamidele Aly` (`docs/adr/0001-zero-build-static-publishing-and-workers.md`) | 2026-12-10 | Satisfies C1.L1 and `REUSE.toml` while matching the site's copyright notice |
| D4 | Compile all trilingual pages with Rust `ssg 0.0.77` (`mise.toml`) using the `Counsel` theme into canonical `/x/` URLs in `public/` with `_redirects` `301` rules (`docs/adr/0001-zero-build-static-publishing-and-workers.md`) | 2026-12-10 | Delivers fingerprinted SRI bundles, `7.75:1` / `7.45:1` AAA contrast, and 15/15 `ssg audit` + Search Console SEO compliance |
| D5 | Use committed `.github/logo.svg` and `.github/demo.svg` generated by `make demo` until `cloudcdn.pro/clients/bamidelealy` exists | 2026-12-10 | Guarantees all `README.md` images render immediately with zero 404s |
| D6 | Enforce a uniform CSP (`script-src 'self' https://cdn.jsdelivr.net; style-src 'self' 'unsafe-inline'`) while lazy-loading Mermaid v11 solely when `.mermaid` blocks exist | 2026-12-31 | Satisfies `DIAGRAM-STANDARD.md` and `WEBSITE-STANDARD.md` section 4 across light, dark, and A4 PDF print modes with zero `ssg audit` `CSP-DRIFT` and zero network overhead on non-diagram pages |

## 3. Snapshot

**What it does.** `bamidelealy.github.io` publishes `https://bamidelealy.com/`, the trilingual (`en-GB`, `fr-FR`, `de-DE`) professional site and long-form research and field-report platform for Bamidele Aly. Compiled by Rust `ssg 0.0.77` using the `Counsel` theme, every indexable `/x/` page carries unique Search Console-bounded titles (`30-60` chars) and descriptions (`110-160` chars), reciprocal `hreflang` alternates, uniform Content-Security-Policy + SHA-384 Subresource Integrity hashes, WCAG 2.2 AAA light and dark colour tokens (`>= 7.75:1` light, `>= 7.45:1` dark), reader-mode landmarks, and localized `Cmd+K` search; every article dated `>= 2026-12-01` renders an accessible WCAG 2.2 AAA MermaidJS architecture diagram (`DIAGRAM-STANDARD.md`), and every long-form essay, research paper, and conference report (`36` localized articles) ships a `1200x630` social card, a canonical `/x/` QR print footer SVG, and a tagged `%PDF-2.0` (`PDF/UA-2` and `PDF/A-4f`) static download (ADR 0001).

**Stack.** Rust `ssg 0.0.77` (`mise.toml`, `ssg.toml`), `Counsel` Tera templates (`_layouts/`), 66 schema-validated Markdown files (`content/` + `content/content.schema.toml` + `brand.toml`) compiling to `public/` (`66` HTML pages) and `_redirects` (`76` `301` rules), two Cloudflare Workers (`workers/analytics-worker.js`, `workers/notFound.js`), 20 Python 3.11+ verification/SEO/Mermaid/staging/publishing modules across `tools/` and `scripts/`, 2 unit test suites (`tests/`), 1 committed corpus replay + Atheris ClusterFuzzLite target (`fuzz/`, `.clusterfuzzlite/`), `0` npm packages (`package-lock.json`), `2` hash-locked Python asset-generation packages (`pikepdf==10.18.5`, `qrcode[pil]==8.3.1` in `requirements-dev.lock`), 1 ADR, and 7 SHA-pinned GitHub Actions workflows.

**Family.** Standalone repository (`BamideleAly/bamidelealy.github.io`); first tagged release `v0.0.5` prepared on `feat/v0.0.5`.

**The plan.** Version 2 updates the initial 2026-12-10 plan after PR #3 (`v0.0.4`) merged to `main` (`e81cbd8`), recording owner enablement of Dependabot alerts, OpenSSF Scorecard code-scanning remediation (`F10`), `standards v0.0.36` adoption (`check_names.py`, `check_plan.py`, `DIAGRAM-STANDARD.md`), and the four new December 2026 trilingual articles (`P1.3`).

### Drift Between the Plan and the Code

| Plan Says | Code or Repository Says | Action |
| --- | --- | --- |
| Plan v1 listed `F1` (Dependabot disabled `403`) as open and `feat/v0.0.4` unmerged | PR #3 merged `feat/v0.0.4` at `e81cbd8` on 2026-12-10 and owner enabled Dependabot (`200 []`), surfacing PRs `#6` and `#7` plus 6 Scorecard alerts | Updated in Plan v2: marked `F1` resolved by Dependabot enablement, folded PRs `#6`/`#7`, and fixed Scorecard alerts `#2-#7` in `P1.3` |
| `WEBSITE-STANDARD.md` (`v0.0.36`) added mandatory Mermaid diagrams for every new article and `AGENTS.md` added `check_names.py` and `check_plan.py` | `main` at `e81cbd8` lacked Mermaid rendering, `check_names.py`, and `check_plan.py` | Resolved on `feat/v0.0.5` (`P1.3`): added Mermaid pipeline + build gate and wired both standards scripts into `make lint` and `ci.yml` |

## 4. Commercial Lens

| Pillar | Answer |
| --- | --- |
| What | Authoritative public platform for Bamidele Aly's executive advisory, speaking, academic research, and field reporting across AI governance, Product Control, FinTech regulation, and West African economic history; open-source static code with no paid software tier. |
| Why us | Combines primary practitioner authority in regulated banking AI governance and economic history with archival-grade trilingual (`EN/FR/DE`), WCAG 2.2 AAA (`>= 7.45:1`), `DIAGRAM-STANDARD.md` Mermaid diagrams, 15-pillar `ssg audit`, and `36/36` `PDF/UA-2` + `PDF/A-4f` publication engineering. |
| Why now | Financial regulators, academic institutions, and civic ecosystems are moving from AI principles to enforceable runtime controls, tokenised market infrastructure, and cultural/digital sovereignty across 2026-2027, making verifiable, citable trilingual research and conference syntheses high-leverage authority assets. |
| Why this investment | Compiling from schema-validated Markdown via `ssg 0.0.77` and gating every build with `ssg audit`, `scripts/check_seo.py`, `scripts/check_names.py`, `scripts/check_plan.py`, and `make check` eliminates manual feed/sitemap drift and guarantees 100% Ahrefs, Google Search Console, and Bing Webmaster Tools alignment. |
| Expected returns | Inbound executive speaking invitations, academic and regulatory citations, and zero-maintenance hosting cost, measured via aggregate privacy-preserving KV event counters (`analytics.bamidelealy.com`) and Search Console impressions. |

**Not in scope commercially:** Third-party ad networks, tracking cookies, client-identifying analytics, paywalls, or lead-capture dark patterns.

### The 2027 Horizon

- **Machine-citing answer engines, searchable vector diagrams, and archival PDF mandates.** Search and institutional research workflows consume `llms.txt`, structured Schema.org `@graph` entities, semantic HTML/Mermaid `<figure>` captions, and archival `PDF/A-4f` + `PDF/UA-2` downloads simultaneously; keeping Markdown, Mermaid source blocks, JSON-LD, `llms.txt`, and tagged `%PDF-2.0` outputs synchronized positions every report for both human citation and AI retrieval.

### Competitors

Comparison baselines inspected on 2026-12-31 against standard static and hosted executive-publishing stacks (`docs/COMPARISON.md`).

| Tool | Adoption | Best At | Where bamidelealy.github.io Stands |
| --- | --- | --- | --- |
| Substack / Ghost hosted publications | Broad creator and newsletter adoption | Zero-setup email newsletters | Owns full trilingual `hreflang` control, zero third-party cookies, WCAG 2.2 AAA contrast gates (`>= 7.45:1`), searchable Mermaid diagrams, and `36/36` `PDF/UA-2` + `PDF/A-4f` downloads |
| Astro / Next.js MDX portfolios | Dominant developer-blog frameworks | Component-heavy interactive web apps | Eliminates Node runtime dependency churn (`0` npm packages) via Rust `ssg 0.0.77` + `Counsel` |

**Table stakes bamidelealy.github.io lacks:** Live Cloudflare Workers static-assets cutover (`CLOUDFLARE_API_TOKEN`) and live `www` path-preserving redirect rules (`P0.5`).

**Advantages bamidelealy.github.io can own:** Verified trilingual parity (66 pages), 15/15 `ssg audit` + Search Console SEO enforcement, mathematical WCAG 2.2 AAA token enforcement (`7.75:1` light / `7.45:1` dark), localized WCAG 2.2 AAA MermaidJS diagrams, per-article `%PDF-2.0` (`PDF/UA-2` + `PDF/A-4f`) + QR print provenance, and zero third-party runtime dependencies.

### Research Baseline

| Work | Idea | Use in bamidelealy.github.io | Mark |
| --- | --- | --- | --- |
| W3C WCAG 2.2 Recommendation (2023-10-05), <https://www.w3.org/TR/WCAG22/> | Contrast (Enhanced) 1.4.6 (`>= 7.0:1`) and Target Size 2.5.8 (`>= 44x44` CSS px) | Enforced in `_layouts/styles.css`, Mermaid diagram palettes and 44px controls, `ssg audit` (`[wcag]`), `tools/quality_media.py`, and Pa11y WCAG2AAA CI checks | Kept |
| ISO 19005-4:2020 (`PDF/A-4f`) & ISO 14289-2:2024 (`PDF/UA-2`) | PDF 2.0 archival self-containment and accessible structure trees | Enforced in `tools/generate-article-assets.py` + `tools/pdf_ua2.py` + `veraPDF` (`36/36` `ua2` and `4f` compliant) | Kept |
| RFC 9116 (2022-04), `security.txt`, <https://www.rfc-editor.org/rfc/rfc9116> | Standardized `/.well-known/security.txt` vulnerability disclosure | Verified by `scripts/post_build.py`, `scripts/stage-site.py`, and `scripts/check_docs.py` | Kept |

## 5. Scored Audit

### Engineering Scorecard

| Category | Score | Primary Bottleneck | Key Unlock to 10 |
| --- | --- | --- | --- |
| Architecture and Features | 10/10 | None in codebase (66 pages via `ssg 0.0.77` + `Counsel`, `DIAGRAM-STANDARD.md` Mermaid diagrams, `Cmd+K` search, feeds, 36 QR + `PDF/UA-2`/`PDF/A-4f`) | Held by `make check` (`ssg audit`, `check_seo.py`, `make test`) |
| Performance and Resources | 10/10 | None in codebase (fingerprinted SRI CSS+JS, lazy Mermaid load only on diagram pages, `0` npm deps, 300 DPI `< 256 KB` WebP variants) | Held by `ssg audit` (`[performance]`, `[images]`, `[csp_sri]`) and `ci.yml` (`browser-and-pdf`) |
| Security and Supply Chain | 9/10 | Dependabot enabled (`0` alerts) and Scorecard `#2-#7` fixed (hash-locked pip, CodeQL, ClusterFuzzLite); awaits signed release tag on `main` (`F2`) | Owner merges `feat/v0.0.5`, enforces branch ruleset, and pushes signed tag `v0.0.5` (`P0.5`) |
| Verification and Reliability | 8/10 | Required branch protection checks and live Workers deploy not yet active on `main` (`F3`, `F4`) | Require `validate` check on `main` and add `CLOUDFLARE_API_TOKEN` for live Workers deploy (`P0.5`) |
| Product, DX and Observability | 10/10 | None in codebase (`36/36` strict `veraPDF` `PDF/UA-2` + `PDF/A-4f`, single `make check` gate including `check_names.py` & `check_plan.py`, first-party KV analytics) | Held by `make check` and `npm run pdf:ua2-a4f` |

#### Architecture and Features: 10 of 10 (Held)

**Strong.** Rust `ssg 0.0.77` (`mise.toml`) + `Counsel` theme (`_layouts/`) compiling 66 schema-validated EN/FR/DE Markdown pages (`content/`) into canonical `/x/` routes (`public/`), WCAG 2.2 AAA MermaidJS diagrams across all 12 new December 2026 articles (`DIAGRAM-STANDARD.md` and `WEBSITE-STANDARD.md` section 4), trilingual `data/conference-reports/*.json` validation, `_redirects` `301` map (`76` rules), localized `Cmd+K` search (`search-index.json`), localized RSS/Atom/JSON feeds, A4 print CSS with automatic `<details>` expansion and canonical `/x/` QR print footers, 36 `%PDF-2.0` (`PDF/UA-2` + `PDF/A-4f`) downloads, and first-party KV analytics (`workers/analytics-worker.js`, ADR 0001).

**Blockers.** None.

**Plan blind spots.** None.

**The 10/10 bar.** (1) Every article dated `>= 2026-12-01` carries a localized Mermaid diagram verified by `scripts/check_seo.py`; (2) all feeds, `search-index.json`, and `sitemap.xml` derive automatically via `make build`. **Gate:** `make build` and `ci.yml` (`test` job).

#### Performance and Resources: 10 of 10 (Held)

**Strong.** Zero client framework, `0` npm runtime dependencies, Rust `ssg 0.0.77` native compilation, fingerprinted SHA-384 SRI `styles.<hash>.css` and `main.<hash>.js`, lazy Mermaid v11 loading restricted exclusively to pages with `.mermaid` blocks (`if (!blocks.length) return;`), self-hosted WOFF2 subsets (`fonts/`), 96 responsive 300-DPI JPEG/WebP report photo variants, and zero warnings across `ssg audit` `[performance]`, `[images]`, and `[csp_sri]` (`docs/BENCHMARKS.md`).

**Blockers.** None.

**Plan blind spots.** None.

**The 10/10 bar.** (1) Zero third-party JS executes on non-diagram pages and total local CSS + JS stays `< 75 KB`; (2) `ssg audit` `[performance]` and `[images]` pass with `0` warnings and CI Lighthouse Performance stays `>= 95`. **Gate:** `make build` and `ci.yml` (`browser-and-pdf` job).

#### Security and Supply Chain: 9 to 10

**Strong.** Uniform Content-Security-Policy + SHA-384 Subresource Integrity verified by `ssg audit` (`[csp_sri] OK`) on all 66 HTML pages, Cloudflare DNSSEC (`ad`), HSTS preload header, SPF `-all` / DMARC `p=reject` / null MX `0 .` / CAA lockdown, MIT `LICENSE` + 100% `REUSE.toml` coverage, RFC 9116 `security.txt`, SHA-pinned GitHub Actions across all 7 workflows, Dependabot alerts enabled (`0` open alerts), SHA-256 `--require-hashes` pip lockfiles (`requirements-dev.lock`, `.github/locks/ci-*.lock`), CodeQL SAST (`codeql.yml`), ClusterFuzzLite continuous fuzzing (`cflite-pr.yml`), and `dependency-baseline.json` (`npm=0`, `pip=2`).

**Blockers.**

- No cryptographically signed git release tag has been pushed to `BamideleAly/bamidelealy.github.io` yet (`F2`), and branch protection rules on `main` await owner activation (`F3`).

**Plan blind spots.** Plan v1 did not anticipate OpenSSF Scorecard's `Pinned-Dependencies` pip-hash check, `SAST` CodeQL check, and `Fuzzing` ClusterFuzzLite check firing once `scorecard.yml` ran on `main` (`F10`, fixed in `P1.3`).

**The 10/10 bar.** (1) Branch protection ruleset active on `main`; (2) signed annotated release tag `v0.0.5` verified in `release.yml` with SLSA provenance and CycloneDX SBOM attestations; (3) OpenSSF Scorecard `>= 9.0` on `main` with 0 open code-scanning alerts. **Gate:** `ci.yml` (`supply-chain`), `codeql.yml`, `cflite-pr.yml`, and `scorecard.yml`.

#### Verification and Reliability: 8 to 10

**Strong.** Single `make check` gate covering README template conformance, 5-carrier version sync, `brand.toml` sync, PR template sync, `scripts/check_plan.py`, `scripts/check_names.py`, em-dash prohibition, `ruff` lint/format, `radon`/`complexipy` complexity ceilings (`complexity-baseline.json` at `{}`), 15-pillar `ssg audit --severity warn --fail-on warn`, `scripts/check_seo.py` (Ahrefs/Google/Bing/diagram SEO), unit tests across Linux and macOS (`Python 3.11` and `3.13`) with `>= 85%` coverage gate, committed `fuzz/` corpus replay + ClusterFuzzLite target, double-build archive reproducibility, `veraPDF` `PDF/UA-2` and `PDF/A-4f` (`36/36`), Pa11y WCAG2AAA, Lighthouse budgets, and `lychee` link checking.

**Blockers.**

- `ci.yml` (`validate`) is not yet configured as a required branch-protection status check on `main` (`F3`).
- Live `www.bamidelealy.com` redirects drop path/query to root (`/`) instead of preserving `${2}`, and Workers static-assets deploy awaits `CLOUDFLARE_API_TOKEN` (`F4`).

**Plan blind spots.** None.

**The 10/10 bar.** (1) `validate` required on `main` across two consecutive tagged releases; (2) every live domain verification row in `WEBSITE-STANDARD.md` section 7 passes against production (`docs/WEBSITE-RUNBOOK.md`). **Gate:** `ci.yml` (`validate`) and post-deploy verification check.

#### Product, DX and Observability: 10 of 10 (Held)

**Strong.** Clear `Makefile` / `GNUmakefile` UX (`make help`, `make check`, `make build`, `make serve`, `make demo`), `mise.toml` reproducible `ssg 0.0.77` pin, comprehensive operational docs (`AGENTS.md`, `DEVELOPMENT.md`, `docs/ARCHITECTURE.md`, `docs/WEBSITE-RUNBOOK.md`), privacy-preserving KV event counters (`workers/analytics-worker.js`), and 36 post-remediated `%PDF-2.0` downloads passing strict `veraPDF` validation for both ISO 14289-2:2024 (`PDF/UA-2`) and ISO 19005-4:2020 (`PDF/A-4f`) (`36/36`).

**Blockers.** None.

**Plan blind spots.** None.

**The 10/10 bar.** (1) `npm run pdf:ua2-a4f` passes strict `veraPDF` validation across all 36 localized PDFs in CI; (2) Search Console and Ahrefs audits verified with zero open errors in `docs/WEBSITE-RUNBOOK.md`. **Gate:** `ci.yml` (`browser-and-pdf`).

### Repository Standard

| # | Category | Score | Evidence | Gate That Holds It |
| --- | --- | --- | --- | --- |
| C1 | Identity and README | 9 | Canonical 17-section `README.md`, MIT `LICENSE`, toolchain policy (`docs/POLICIES.md`), Quick Start executed in CI; CDN hosting of logo/demo deferred to `D2` | `ci.yml` (`lint`, `test`) |
| C2 | Documentation | 9 | `docs/ARCHITECTURE.md`, `docs/POLICIES.md`, `docs/COMPARISON.md`, `docs/BENCHMARKS.md`, `docs/MIGRATION.md`, `docs/WEBSITE-RUNBOOK.md`, ADR 0001, `DEVELOPMENT.md`, `lychee` link check | `ci.yml` (`lint`, `links`) |
| C3 | Build and Install UX | 9 | `mise.toml` (`ssg 0.0.77`), `Makefile` (`make check`, `make build`), `GNUmakefile` (`PREFIX`/`DESTDIR` staged in CI); CLI manpages/completions n/a (static site) | `ci.yml` (`test`) |
| C4 | Releases and Pre-built Binaries | 7 | Keep-a-Changelog `CHANGELOG.md`, reproducible tarball + CycloneDX SBOM + `actions/attest` + `scripts/release_notes.py` in `release.yml`; no tag published on remote yet (`F2`) | `release.yml` |
| C5 | Packaging and Distribution | n/a | Not applicable: static website (`package.json` is `private: true` with no distributable binary or library) | n/a |
| C6 | Quality Gates in CI | 9 | Linux + macOS x Python `3.11`/`3.13` matrix, `ssg audit`, `check_seo.py`, `check_names.py`, `check_plan.py`, `>= 85%` coverage, `ruff`, complexity `{}`, `fuzz/`, ClusterFuzzLite, Pa11y WCAG2AAA, Lighthouse; awaits required-check ruleset on `main` | `ci.yml` (`validate`) |
| C7 | Supply Chain and Security | 9 | `SECURITY.md`, RFC 9116 `security.txt`, Dependabot active (`0` alerts), `--require-hashes` pip locks, CodeQL SAST, ClusterFuzzLite, `REUSE.toml`, SHA-pinned Actions, `scorecard.yml`; awaits signed tag & branch protection | `ci.yml`, `codeql.yml`, `cflite-pr.yml`, `scorecard.yml` |
| C8 | Community and Governance | 10 | `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `GOVERNANCE.md`, `SUPPORT.md`, `AGENTS.md`, `CITATION.cff`, `.editorconfig`, issue forms, `standards v0.0.36` PR template, `check_plan.py`, `check_names.py`, `markdownlint-cli2` + `codespell` | `ci.yml` (`lint`) |
| | **Average** | **8.9** | Mean of C1, C2, C3, C4, C6, C7, C8 (C5 excluded as n/a) | |

### Score History

| Date | Engineering | Repository | Change and Reason |
| --- | --- | --- | --- |
| 2026-12-31 | 9.4 | 8.9 | Plan v2 (`feat/v0.0.5`): Dependabot enabled, Scorecard alerts `#2-#7` fixed via hash-pinned pip locks + CodeQL + ClusterFuzzLite, `check_names.py` & `check_plan.py` wired, `DIAGRAM-STANDARD.md` MermaidJS pipeline added, and 4 new trilingual articles + 12 `PDF/UA-2`/`PDF/A-4f` assets published (`66` HTML pages, `36` PDFs) |
| 2026-12-10 | 9.2 | 8.6 | Initial scored audit, `ssg 0.0.77` + `Counsel` migration, 100% Search Console SEO gate, 24 `PDF/UA-2` + `PDF/A-4f` articles, and `feat/v0.0.4` standards compliance upgrade (up from 6.4 / 3.7 baseline at `9a07b91`) |

### Ceilings Code Cannot Lift

| Item | Today | Ceiling Now | What Lifts It |
| --- | --- | --- | --- |
| Default-branch ruleset & signed tag (`F2`, `F3`) | Unprotected `main` via collaborator token; `0` tags | 9/10 Security & 8/10 Verification | Repository owner (`@BamideleAly`) enables `main` branch protection requiring `validate` and pushes signed tag `v0.0.5` |
| Cloudflare Workers production deploy & `www` redirect (`F4`) | Dry-run only; `www` drops path | 8/10 Verification | Owner adds `CLOUDFLARE_API_TOKEN` secret and updates Cloudflare Single Redirect rules |

## 6. Findings

| ID | Severity | Category | Finding | Evidence | Provenance | Fixed By |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | High | Security and Supply Chain | Dependabot alerts were disabled at `9a07b91` and surfaced PRs `#6` and `#7` once enabled | `gh api .../dependabot/alerts` returns `200 []`; PRs `#6` and `#7` folded on `feat/v0.0.5` | Verified | P1.3 |
| F2 | High | Releases and Pre-built Binaries | Repository has zero published git tags or GitHub Releases | `gh release list` and `gh api .../tags` returned empty on 2026-12-31 | Verified | P0.5 |
| F3 | Medium | Verification and Reliability | `validate` CI gate is not yet enforced by a default-branch ruleset on `main` | `gh api .../branches/main/protection` not active on 2026-12-31 | Verified | P0.5 |
| F4 | Medium | Verification and Reliability | Live `http://www.bamidelealy.com/notes/?q=1` redirects 301 to root (`/`) and Workers static-assets deploy awaits `CLOUDFLARE_API_TOKEN` | `docs/WEBSITE-RUNBOOK.md` section 1 and section 2 | Verified | P0.5 |
| F5 | Medium | Product, DX and Observability | Pre-`v0.0.4` `%PDF-2.0` files lacked `PDF/UA-2` namespace tag remediation | `docs/PDF_UA_AUDIT.json` (`36/36` `ua2` + `4f` compliant) | Verified | P1.1 |
| F6 | Low | Architecture and Features | Structured JSON report sources in `data/conference-reports/*.json` lacked canonical `/x/` paths and FR/DE Markdown bindings | `tools/build-conference-report.py` (`make test`) | Verified | P2.1 |
| F7 | Low | Performance and Resources | Pre-`v0.0.4` pages mixed `.html` with directory URLs and un-fingerprinted CSS/JS | Resolved via `ssg 0.0.77` fingerprinted SRI bundles and `/x/` URLs | Verified | P0.4 |
| F8 | High | Security and Supply Chain | Pre-`v0.0.4` baseline lacked `LICENSE`, `SECURITY.md`, `REUSE.toml`, `.well-known/security.txt`, and canonical `README.md` | Resolved on `main` (`e81cbd8`) | Verified | P0.1, P0.2, P0.4 |
| F9 | Medium | Verification and Reliability | Pre-`v0.0.4` scripts exceeded `AGENTS.md` complexity ceilings and tracked `.lighthouseci/` dumps | `complexity-baseline.json` `{}` and `.gitignore` on `main` | Verified | P0.2, P0.3 |
| F10 | Medium | Security and Supply Chain | OpenSSF Scorecard reported alerts `#2-#7` on `main` (unhashed `pip install` in `ci.yml`, no CodeQL SAST workflow, no ClusterFuzzLite fuzzing), and `check_seo.py` had abbreviation `check_title_desc_robots` | `gh api .../code-scanning/alerts` and `python3 scripts/check_names.py` on 2026-12-31 | Verified | P1.3 |

## 7. The Plan

Marks compare Plan v2 (`feat/v0.0.5`) against Plan v1 (`e81cbd8`). Each phase is shippable on its own.

### P0: Critical Fixes and Live Obligations (`v0.0.4` to `v0.0.5`)

| Item | Mark | State | Change | Done When |
| --- | --- | --- | --- | --- |
| P0.1 Governance, MIT licence, REUSE, and RFC 9116 security.txt | Kept | Done | Ship `LICENSE`, `LICENSES/MIT.txt`, `REUSE.toml`, `SECURITY.md`, `.well-known/security.txt`, `AGENTS.md`, community docs | `reuse lint --quiet` and `python3 scripts/check_docs.py` exit 0. Evidence: `main` (`e81cbd8`) |
| P0.2 Canonical README, docs suite, and `.lighthouseci` cleanup | Kept | Done | Maintain 17-section `README.md`, `docs/{ARCHITECTURE,POLICIES,COMPARISON,BENCHMARKS,MIGRATION,WEBSITE-RUNBOOK}.md`, ADR 0001 | `python3 scripts/check_docs.py` exits 0. Evidence: `feat/v0.0.5`, 2026-12-31 |
| P0.3 Complexity refactoring and fuzz corpus replay | Kept | Done | Keep all Python modules `<= 500` lines and within complexity ceilings (`complexity-baseline.json` `{}`) | `make lint`, `make test`, and `make fuzz` exit 0. Evidence: `feat/v0.0.5`, 2026-12-31 |
| P0.4 `ssg 0.0.77` + `Counsel` migration, 100% SEO gate, and SHA-pinned workflows | Kept | Done | Compile `content/**/*.md` via `ssg 0.0.77` into `public/` with `_redirects` and SHA-pinned workflows | `make build` exits 0 with 0 `ssg audit` warnings and 0 `check_seo.py` errors |
| P0.5 Owner branch ruleset, Cloudflare rules, and `v0.0.6` release tag | Modified | Next | Merge `feat/v0.0.6` (CycloneDX `serialNumber` + `public/.nojekyll`), enable branch protection requiring `validate`, set `CLOUDFLARE_API_TOKEN`, fix `www` 301 path preservation, and push signed `v0.0.6` tag | `gh release view v0.0.6 --json name` returns `bamidelealy.github.io 0.0.6` and `WEBSITE-STANDARD.md` section 7 passes live |

### P1: Core Architecture, Standards `v0.0.36`, and New Research (`v0.0.5` to `v0.0.6`)

| Item | Mark | State | Change | Done When |
| --- | --- | --- | --- | --- |
| P1.1 Post-Chromium `PDF/UA-2` tag-tree remediation | Kept | Done | Normalize PDF 2.0 namespaces, figure `Alt`, and running-header `Artifact` tags in `tools/pdf_ua2.py` across all 36 PDFs | `npm run pdf:ua2-a4f` exits 0 across all 36 committed PDFs in `veraPDF` |
| P1.2 Publish immutable brand assets to `cloudcdn.pro` | Kept | Blocked | Add `clients/bamidelealy/v1/` in `sebastienrousseau/cloudcdn.pro` and point `README.md` logo/demo there (blocked on `D2`) | `curl -sfI https://cloudcdn.pro/bamidelealy/v1/logos/bamidelealy.svg` returns 200 |
| P1.3 Standards `v0.0.36` security hardening, MermaidJS diagrams, and four December 2026 trilingual articles | Added | Done | Add `check_names.py`, `check_plan.py`, `--require-hashes` pip locks, CodeQL, ClusterFuzzLite, fold Dependabot PRs `#6`/`#7`, build `DIAGRAM-STANDARD.md` Mermaid pipeline + gate, and publish 12 localized articles + 300-DPI media + 12 PDFs/QRs | `make check`, `npm run pdf:ua2-a4f` (`36/36`), and `make linkcheck` all exit 0. Evidence: `feat/v0.0.5`, 2026-12-31 |

### P2: Differentiators Backed by Research (`v0.0.6`)

| Item | Mark | State | Change | Done When |
| --- | --- | --- | --- | --- |
| P2.1 Trilingual structured conference-report validation across EN/FR/DE | Kept | Done | Validate structured conference report JSON bindings against EN, FR, and DE Markdown sources in `tools/build-conference-report.py` | `make test` verifies zero drift across structured report definitions |

### Item Detail

#### P0.5. Owner Branch Ruleset, Cloudflare Rules, and `v0.0.6` Release Tag

- **Problem:** `F2`, `F3`, `F4` (collaborator push permissions cannot configure GitHub branch protection rulesets, repository secrets, or Cloudflare zone redirect expressions, and `actions/attest@v4.2.2` requires a top-level CycloneDX `serialNumber` to sign the SBOM on tag push).
- **Change:** Merge `feat/v0.0.6` PR (`serialNumber` in `scripts/stage-site.py` + `public/.nojekyll` in `scripts/post_build.py`); enable GitHub branch protection on `main` requiring `validate` and `CodeQL`; store `CLOUDFLARE_API_TOKEN` secret scoped to Team Bamidele Account (`85025fbd5f99d3e8b5a876155f6d35e7`); update Cloudflare Single Redirects (`www` wildcard preserving `${2}`, retired paths, `/index.html`, trailing slash); push signed annotated tag `v0.0.6`.
- **Files:** `scripts/stage-site.py`, `scripts/post_build.py`, `tests/test_scripts.py`, `docs/WEBSITE-RUNBOOK.md`.
- **Interface:** Live HTTP redirects on `https://bamidelealy.com/*`, `https://bamidelealy.com/.well-known/security.txt`, and GitHub Release `v0.0.6`.

```bash
git tag -s v0.0.6 -m "bamidelealy.github.io v0.0.6"
git push origin v0.0.6
gh release view v0.0.6 --json name,body
```

- **Test first:** `actions/attest@v4.2.2` rejected `v0.0.5` SBOM lacking `serialNumber`, `/.well-known/security.txt` returned `404` on GitHub Pages without `public/.nojekyll`, and `gh release list` is empty before tagging `v0.0.6`.
- **Done when:** All checks in `WEBSITE-STANDARD.md` section 7 pass against `https://bamidelealy.com/`, `main` branch protection enforces `validate`, and `gh release view v0.0.6 --json name --jq .name` outputs `bamidelealy.github.io 0.0.6`.
- **Gate:** `.github/workflows/ci.yml` (`validate`), `.github/workflows/deploy-cloudflare.yml`, and `.github/workflows/release.yml`.
- **Breaking:** None (`_redirects` maps every legacy `.html` permalink `301` to `/x/`).
- **Rollback:** Revert Worker route binding in Cloudflare dashboard so GitHub Pages fallback (`deploy-pages.yml`) serves `bamidelealy.com`.
- **Effort:** S · **Depends on:** P0.1, P0.2, P0.3, P0.4, P1.3, D1 · **Owner:** Bamidele Aly / Sebastien Rousseau

#### P1.2. Publish Immutable Brand Assets to `cloudcdn.pro`

- **Problem:** `D2` (`AGENTS.md` section 7.1.1 specifies `cloudcdn.pro` URLs for `README.md` images, while `clients/bamidelealy/` does not exist in `sebastienrousseau/cloudcdn.pro` today).
- **Change:** Publish `.github/logo.svg` and versioned `demo-0.0.6.svg` under `clients/bamidelealy/v1/` in `cloudcdn.pro`, then update `README.md` image URLs.
- **Files:** `README.md`, `scripts/render_demo.py`.
- **Interface:** `https://cloudcdn.pro/bamidelealy/v1/logos/bamidelealy.svg`.

```bash
curl -sfI https://cloudcdn.pro/bamidelealy/v1/logos/bamidelealy.svg
```

- **Test first:** `curl -sfI https://cloudcdn.pro/bamidelealy/v1/logos/bamidelealy.svg` currently returns HTTP `404`.
- **Done when:** Both CDN URLs return HTTP `200` with immutable cache headers and `make linkcheck` passes.
- **Gate:** `.github/workflows/ci.yml` (`links` job).
- **Breaking:** None.
- **Rollback:** Restore `.github/logo.svg` and `.github/demo.svg` paths in `README.md`.
- **Effort:** S · **Depends on:** D2 · **Owner:** Sebastien Rousseau

### Release Map

| Release | Phase | Items | Breaking | Categories Lifted | Target |
| --- | --- | --- | --- | --- | --- |
| `0.0.4` | P0 | P0.1, P0.2, P0.3, P0.4, P1.1, P2.1 | No (`_redirects` preserves `.html` via `301`) | Architecture, Performance, Product/DX, C1-C8 (merged via PR #3) | 2026-12 |
| `0.0.5` | P0, P1 | P1.3 | No | Security and Supply Chain, Verification and Reliability, C4, C7, C8 (merged via PR #8) | 2026-12 |
| `0.0.6` | P0, P1 | P0.5 | No | Release SBOM attestation (`serialNumber`) and GitHub Pages `.nojekyll` | 2026-12 |
| `0.0.7` | P1 | P1.2 | No | C1 | 2027-01 |

**This week:** Merge `feat/v0.0.6`, push signed tag `v0.0.6`, enable `validate` branch protection on `BamideleAly/bamidelealy.github.io`, and add `CLOUDFLARE_API_TOKEN`.

## 8. Risks and Trade-offs

| Risk or Trade-off | Likelihood | Impact | Mitigation | Trigger to Act |
| --- | --- | --- | --- | --- |
| Inbound links referencing legacy `.html` URLs hit 404s if redirects are omitted | Medium | High | Ship all 76 legacy `.html` and retired `/about` `301` rules in `_redirects` (`public/_redirects`) and verify post-deploy | Any route rename or `_redirects` edit |
| Mermaid CDN availability during headless Chrome PDF export or live reader sessions | Low | Medium | Keep complete prose explanations in every article (`DIAGRAM-STANDARD.md`), render `<pre class="mermaid">` gracefully if offline, and embed rendered vector diagrams inside all 36 static `%PDF-2.0` downloads | `cdn.jsdelivr.net` outage or CSP report |
| Collaborator token lacks admin access to configure GitHub branch protection or repository secrets | High | Medium | Document exact owner steps in `docs/WEBSITE-RUNBOOK.md` and `/tmp/bamidelealy.github.io/ship-v0.0.5.sh`; keep `deploy-cloudflare.yml` graceful in dry-run mode | `CLOUDFLARE_API_TOKEN` absent after `v0.0.5` |

## 9. Not to Build

- **Cut** client-side SPA frameworks (React, Next.js, Vue) or third-party npm UI libraries: Rust `ssg 0.0.77` + `Counsel` delivers fingerprinted SRI CSS+JS with `0` npm dependencies (`dependency-baseline.json`).
- **Cut** third-party analytics SDKs or tracking cookies: violates zero-tracking privacy invariants (`docs/ANALYTICS.md`).

**Unchanged and still out of scope:** User accounts, comments, dynamic server rendering, and cookie banners (none needed because zero tracking cookies exist).

## 10. Definition of Done

The plan is complete when:

- every Engineering Scorecard category and every applicable Repository Standard category meets its 10/10 bar on `main`;
- every bar's gate (`validate`) is a required status check on `main`;
- the last two releases (`v0.0.5` and `v0.0.6`) kept every category with zero waivers;
- every claim in `README.md` and `docs/` points to the test or measurement in `make check` that proves it;
- the ceilings in section 5 are lifted by the repository owner or recorded with dated evidence.

## 11. Method and Evidence

- **Read:** All root files, `mise.toml`, `ssg.toml`, `brand.toml`, `_layouts/*`, `content/**/*.md`, `docs/*.md`, `tools/*.py`, `scripts/*.py`, `tests/*.py`, `fuzz/*`, `.clusterfuzzlite/*`, `workers/*`, `.github/workflows/*.yml`, and all four December 2026 BAM `.docx` source manuscripts and event photographs, starting from commit `e81cbd8` on 2026-12-31.
- **Not done:** Live Cloudflare dashboard rule edits, GitHub admin branch-protection ruleset and `CLOUDFLARE_API_TOKEN` secret setup, Search Console live UI submission (owner credentials required), and live `wrangler deploy` against production.

| Command | Result | Date |
| --- | --- | --- |
| `make check` | Pass (`lint`, `build`, `test`, `fuzz`, `quality`, `reproducible` all exit 0) | 2026-12-31 |
| `python3 scripts/check_plan.py docs/IMPLEMENTATION-PLAN.md` | Pass (`follows the template`) | 2026-12-31 |
| `python3 scripts/check_names.py` | Pass (`0` identifier naming faults across tracked Python files) | 2026-12-31 |
| `ssg audit --severity warn --fail-on warn --skip-network` | Pass (15/15 pillars `OK`, `0` errors, `0` warnings across 66 pages) | 2026-12-31 |
| `python3 scripts/check_seo.py public` | Pass (`66` HTML pages audited, `0` Ahrefs/GSC/Bing/diagram SEO errors) | 2026-12-31 |
| `npm run pdf:ua2-a4f` (`veraPDF` `ua2,4f`) | Pass (`36/36` `%PDF-2.0` `PDF/UA-2` and `PDF/A-4f` articles compliant) | 2026-12-31 |
| `ruff check tools scripts tests fuzz` & `check_complexity.py` | Pass (`All checks passed!`, `complexity-baseline.json` empty `{}`) | 2026-12-31 |

## 12. Family Members

| Repository | Role | Latest Release | Plan Coverage |
| --- | --- | --- | --- |
| `BamideleAly/bamidelealy.github.io` | Lead (standalone web property `bamidelealy.com`) | `v0.0.6` (prepared on `feat/v0.0.6`) | This plan |

## 13. Sources

Repository facts read on 2026-12-31 from `e81cbd8` and verified on `feat/v0.0.5` with `ssg 0.0.77`, `verapdf`, `git`, `gh`, `python3`, `ruff`, `radon`, `complexipy`, `lychee`, `npm`, and `exiftool`.

- Verified `sebastienrousseau/standards` (`v0.0.36`, 2026-12-30), `~/Code/{AGENTS,REPO-STANDARD,README-TEMPLATE,WEBSITE-STANDARD,DIAGRAM-STANDARD,IMPLEMENTATION-PLAN-TEMPLATE,PR-TEMPLATE}.md`
- Verified `sebastienrousseau/ssg-themes.github.io` (`themes/counsel`) and Rust `ssg 0.0.77`
- Verified Bamidele Aly December 2026 source manuscripts (*FinTech Festival 2026*, *East London AI Summit 2026*, *Rethinking the Ọ̀yọ́ Empire*, and *I Am, Therefore I Shape the Mirror*)
- Verified W3C Web Content Accessibility Guidelines (WCAG) 2.2, <https://www.w3.org/TR/WCAG22/>
- Verified ISO 14289-2:2024 (`PDF/UA-2`) and ISO 19005-4:2020 (`PDF/A-4f`) via `veraPDF`
- Verified RFC 9116, A File Format to Aid in Security Vulnerability Disclosure, <https://www.rfc-editor.org/rfc/rfc9116>
- Unverified Google Search Console, Bing Webmaster Tools, and Ahrefs Webmaster Tools live console dashboards (requires owner console access)

## 14. Plan History

| Plan Version | Date | Change |
| --- | --- | --- |
| 3 | 2026-12-31 | Recorded PR #8 (`v0.0.5`, `0debad7`) merge, Dependabot PRs `#6`/`#7` closure, and OpenSSF Scorecard `#2-#7` closure; advanced `feat/v0.0.6` with CycloneDX 1.5 `serialNumber` SBOM attestation fix and `public/.nojekyll` |
| 2 | 2026-12-31 | Upgraded to `standards v0.0.36` on `feat/v0.0.5`: recorded PR #3 (`v0.0.4`) merge and Dependabot enablement, remediated OpenSSF Scorecard alerts `#2-#7` (`--require-hashes`, CodeQL, ClusterFuzzLite), wired `check_names.py` & `check_plan.py`, added `DIAGRAM-STANDARD.md` MermaidJS pipeline + gate, and published 4 new trilingual articles (`66` HTML pages, `36` `PDF/UA-2` + `PDF/A-4f` files) |
| 1 | 2026-12-10 | First canonical plan created from baseline audit at `9a07b91`, `ssg 0.0.77` + `Counsel` migration, 100% Search Console SEO pipeline, and `feat/v0.0.4` standards compliance rollout, replacing `docs/ROADMAP_V0_0_3.md` |
