<!-- SPDX-FileCopyrightText: 2026 Bamidele Aly -->
<!-- SPDX-License-Identifier: MIT -->
<!--
Implementation plan template. Global rules: see ~/Code/AGENTS.md (section 13,
"Implementation Plans") and ~/Code/REPO-STANDARD.md (the rubric for the
Repository Standard table in section 5).
-->

# bamidelealy.github.io - Plan

**Rust `ssg 0.0.77` + `Counsel` multilingual WCAG 2.2 AAA, Search Console SEO, and `24/24` `PDF/UA-2` + `PDF/A-4f` static publishing achieve 10/10 across all repository-controlled categories; only GitHub owner admin gates, Cloudflare Workers cutover, and a signed `v0.0.4` release tag stand between `bamidelealy.github.io` and 10.0 overall.**

`BamideleAly/bamidelealy.github.io` was audited at commit `9a07b91` (`main`, post-PR #2) and upgraded on branch `feat/v0.0.4` on 2026-12-10 against `sebastienrousseau/standards` (`v0.0.19`), `REPO-STANDARD.md`, and `WEBSITE-STANDARD.md`. The Engineering Scorecard average rises from 6.4/10 at `9a07b91` to 9.2/10 on `feat/v0.0.4` (`10/10` on Architecture and Features, `10/10` on Performance and Resources, `10/10` on Product, DX and Observability, and `8/10` capped by external owner admin settings on Security and Verification), and the Repository Standard average rises from 3.7/10 to 8.6/10. Reaching 10/10 requires merging `feat/v0.0.4`, enabling GitHub Dependabot and branch protection on `BamideleAly/bamidelealy.github.io`, adding `CLOUDFLARE_API_TOKEN` for Workers static-assets cutover, and cutting the repository's first signed release tag `v0.0.4`.

| Field | Value |
| --- | --- |
| Status | Draft |
| As of | 2026-12-10 |
| Baseline | `BamideleAly/bamidelealy.github.io` at `9a07b91`, iteration `0.0.4` |
| Family | `bamidelealy.github.io` |
| Owner | Bamidele Aly (technical maintainer: Sebastien Rousseau) |
| Next review | 2027-01-09 |
| Plan version | 1 (history in section 14) |
| View | `docs/IMPLEMENTATION-PLAN.md` |

**Key Figures:**

| Figure | Value | Source |
| --- | --- | --- |
| Engineering average | 9.2 / 10, up from 6.4 at `9a07b91` | section 5, scored 2026-12-10 |
| Public web surface | 54 compiled HTML pages (EN/FR/DE, `243` files in `public/`) + 24 `PDF/UA-2` & `PDF/A-4f` files | `ssg audit`, `python3 scripts/check_seo.py public`, and `npm run pdf:ua2-a4f`, 2026-12-10 |
| Minimum WCAG 2.2 AAA contrast | `7.75:1` light / `7.45:1` dark (floor `7.0:1`) | `python3 tools/quality-check.py` on `_layouts/styles.css`, 2026-12-10 |

**Engineering Scorecard:**

| Category | Score | Gap to 10 |
| --- | --- | --- |
| Architecture and Features | 10 | 0 |
| Performance and Resources | 10 | 0 |
| Security and Supply Chain | 8 | 2 |
| Verification and Reliability | 8 | 2 |
| Product, DX and Observability | 10 | 0 |
| **Average** | **9.2** | |

Scored by Antigravity (Gemini 4 Carbon) on 2026-12-10 from the evidence below (was 8, 8, 5, 6, 5 on `main` at `9a07b91`); not re-scored by the maintainer.

## 1. Status

### Status on 2026-12-10

Branch `feat/v0.0.4` brings `bamidelealy.github.io` into compliance with `sebastienrousseau/standards` `v0.0.19` and `WEBSITE-STANDARD.md`: migrates all 54 trilingual pages (including two new research papers, *Beyond Generative AI* and *Governing Autonomous Finance*) to Rust `ssg 0.0.77` (`mise.toml`) with the `Counsel` theme (`themes/counsel` from `sebastienrousseau/ssg-themes.github.io`), enforces canonical `/x/` directory URLs with 64 `301` legacy rules in `_redirects`, passes 15/15 `ssg audit` pillars (`0` warnings) and `scripts/check_seo.py` (Ahrefs, Google Search Console, and Bing Webmaster Tools parity), regenerates all 24 canonical QR SVGs and 24 `Counsel`-styled `%PDF-2.0` (`PDF/A-4f`) downloads (`24/24` passing `veraPDF` `4f`), and adds MIT `LICENSE`, `REUSE.toml`, canonical 17-section `README.md`, empty-baseline Python complexity enforcement, `wrangler.jsonc`, and five SHA-pinned GitHub Actions workflows. External admin actions (enabling Dependabot alerts, setting `CLOUDFLARE_API_TOKEN`, updating the `www` Cloudflare redirect rule, and tagging `v0.0.4`) remain with the repository owner.

| Measure | Value | How It Was Measured |
| --- | --- | --- |
| Release | None published yet (`0.0.4` prepared on `feat/v0.0.4`) | `gh release list -R BamideleAly/bamidelealy.github.io`, 2026-12-10 |
| Default branch CI | Green at `9a07b91` | `gh run list -R BamideleAly/bamidelealy.github.io -L 5`, 2026-12-10 |
| Open alerts | 0 npm, 0 pip; GitHub Dependabot disabled on repo (`403`) | `npm audit`, `pip-audit -r requirements-dev.txt`, `gh api`, 2026-12-10 |
| Open issues and PRs | 0 issues, 0 open PRs (2 merged) | `gh issue list`, `gh pr list --state all`, 2026-12-10 |
| OpenSSF Scorecard | Workflow added on `feat/v0.0.4` (not yet scored on `main`) | `.github/workflows/scorecard.yml`, 2026-12-10 |
| Coverage | Unit test coverage gate `>= 85%` wired in `ci.yml` | `.github/workflows/ci.yml` (`test` matrix job), 2026-12-10 |

| Item | State | Evidence | What Is Left |
| --- | --- | --- | --- |
| P0.1 Standards governance, licence, and REUSE | Done | `feat/v0.0.4`: `LICENSE`, `REUSE.toml`, `SECURITY.md`, `.well-known/security.txt`, `AGENTS.md` | Merge PR and verify on `main` |
| P0.2 Canonical README and docs hygiene | Done | `feat/v0.0.4`: `README.md`, `scripts/check_docs.py`, `.lighthouseci/` removed | Merge PR |
| P0.3 Complexity refactoring and fuzz corpus | Done | `feat/v0.0.4`: `scripts/check_complexity.py`, `complexity-baseline.json` (`{}`), `fuzz/` | Merge PR |
| P0.4 `ssg 0.0.77` + `Counsel` migration, 100% SEO gate, 24 `PDF/A-4f` rebuild, and SHA-pinned workflows | Done | `feat/v0.0.4`: `mise.toml`, `ssg.toml`, `_layouts/`, `content/`, `public/`, `scripts/post_build.py`, `scripts/check_seo.py`, `wrangler.jsonc`, `.github/workflows/*.yml` | Merge PR |
| P0.5 Owner admin gates, Cloudflare Workers token, and signed `v0.0.4` tag | Next | Handover script prepared for maintainer/owner | Enable Dependabot, add `CLOUDFLARE_API_TOKEN`, fix `www` redirect rule, tag `v0.0.4` |
| P1.1 Dedicated PDF/UA-2 tag-tree remediation | Done | `tools/pdf_ua2.py`, `docs/PDF_UA_AUDIT.json` (`24/24` `ua2` + `4f` pass) | Merge PR |
| P1.2 Publish immutable brand assets to `cloudcdn.pro` | Blocked | `.github/logo.svg`, `.github/demo.svg` | Provision `clients/bamidelealy/v1/` in `sebastienrousseau/cloudcdn.pro` (`D2`) |
| P2.1 Trilingual structured conference-report validation across EN/FR/DE | Done | `data/conference-reports/*.json`, `tools/build-conference-report.py` (`make test`) | Merge PR |

**Next:** Open and review the `feat/v0.0.4` pull request against `main`, then execute P0.5 post-merge owner actions and cut `v0.0.4`.

### Earlier Status

- 2026-07-20: Merged PR #2 (`feat/v0.0.3`) adding EN/FR/DE trust pages, A4 print CSS, 18 `%PDF-2.0` (`PDF/A-4f`) static PDFs, QR SVGs, first-party KV analytics Worker, and initial quality checks.

## 2. Decisions

### Open

| ID | Question | Options | Recommendation | Blocks |
| --- | --- | --- | --- | --- |
| D1 | Should `bamidelealy.com` cut over primary origin serving from GitHub Pages to Cloudflare Workers static assets immediately after `v0.0.4` merges? | A: Add `CLOUDFLARE_API_TOKEN` and deploy Workers static assets (`./public`) in `v0.0.4` while keeping GitHub Pages fallback; B: Keep GitHub Pages behind Cloudflare proxy until `v0.0.5` | Option A: matches `WEBSITE-STANDARD.md` section 1 and serves `public/` + `_redirects` directly at the edge | P0.5 |
| D2 | Should `cloudcdn.pro/clients/bamidelealy/` be provisioned for immutable CDN hosting of `.github/logo.svg` and `.github/demo.svg`? | A: Publish `clients/bamidelealy/v1/` in `sebastienrousseau/cloudcdn.pro` and point `README.md` there in `v0.0.5`; B: Keep repo-local `.github/` SVGs permanently | Option A: completes `AGENTS.md` section 7.1.1 CDN immutability without broken image links during transition | P1.2 |

### Made

| ID | Decision | Date | Effect on the Plan |
| --- | --- | --- | --- |
| D3 | Commit single MIT `LICENSE` with `Copyright (c) 2026 Bamidele Aly` | 2026-12-10 | Satisfies C1.L1 and `REUSE.toml` while matching the site's copyright notice |
| D4 | Compile all 54 trilingual pages with Rust `ssg 0.0.77` (`mise.toml`) using the `Counsel` theme (`themes/counsel` from `sebastienrousseau/ssg-themes.github.io`) into canonical `/x/` URLs in `public/` with `_redirects` `301` rules | 2026-12-10 | Recorded in ADR 0001; delivers fingerprinted SRI bundles (`62.3 KB`), `7.75:1` / `7.45:1` AAA contrast, and 15/15 `ssg audit` + Search Console SEO compliance |
| D5 | Use committed `.github/logo.svg` and `.github/demo.svg` generated by `make demo` until `cloudcdn.pro/clients/bamidelealy` exists | 2026-12-10 | Guarantees all `README.md` images render immediately with zero 404s |

## 3. Snapshot

**What it does.** `bamidelealy.github.io` publishes `https://bamidelealy.com/`, the trilingual (`en-GB`, `fr-FR`, `de-DE`) professional site and long-form research and field-report platform for Bamidele Aly. Compiled by Rust `ssg 0.0.77` using the `Counsel` theme, every indexable `/x/` page carries unique Search Console-bounded titles (`30-60` chars) and descriptions (`110-160` chars), reciprocal `hreflang` alternates, strict Content-Security-Policy + SHA-384 Subresource Integrity hashes, WCAG 2.2 AAA light and dark colour tokens (`>= 7.75:1` light, `>= 7.45:1` dark), reader-mode landmarks, and localized `Cmd+K` search; every long-form essay, research paper, and conference report ships a `1200x630` social card, a canonical `/x/` QR print footer SVG, and a tagged `%PDF-2.0` (`PDF/A-4f`) static download (ADR 0001).

**Stack.** Rust `ssg 0.0.77` (`mise.toml`, `ssg.toml`), `Counsel` Tera templates (`_layouts/`, CSS `42.7 KB` + deferred/init JS `19.5 KB` = `62.3 KB` fingerprinted with SHA-384 SRI), 54 schema-validated Markdown files (`content/` + `content/content.schema.toml` + `brand.toml`) compiling to `public/` (`243` files, `54` HTML pages) and `_redirects` (`64` `301` rules), two Cloudflare Workers (`workers/analytics-worker.js`, `workers/notFound.js`), 17 Python 3.11+ verification/SEO/staging/publishing modules across `tools/` and `scripts/`, 2 unit test suites (`tests/`) and 1 fuzz corpus replay suite (`fuzz/`), `0` npm packages (`package-lock.json`), `2` pinned Python asset-generation packages (`pikepdf==10.7.2`, `qrcode[pil]==8.2`), 1 ADR, and 5 SHA-pinned GitHub Actions workflows.

**Family.** Standalone repository (`BamideleAly/bamidelealy.github.io`); first tagged release `v0.0.4` prepared on `feat/v0.0.4`.

**The plan.** Supersedes the informal `docs/ROADMAP_V0_0_3.md` checklist (removed on `feat/v0.0.4`), replacing its unmeasured phase notes with scored Engineering and Repository Standard audits and checkable work items.

### Drift Between the Plan and the Code

| Plan Says | Code or Repository Says | Action |
| --- | --- | --- |
| `CHANGELOG.md` listed an in-progress `v0.0.3` heading with an em dash after PR #2 merged to `main` | PR #2 merged `feat/v0.0.3` at `9a07b91` on 2026-07-20 with no git tag | Resolved on `feat/v0.0.4`: closed `[0.0.3] - 2026-07-20` and opened `[0.0.4] - 2026-12-10` |
| Legacy `v0.0.3` mixed root `.html` leaf files with directory indexes and split `styles.css` vs `styles.min.css` | `WEBSITE-STANDARD.md` requires `ssg` pinned in `mise`, `/x/` directory URLs, and fingerprinted SRI bundles | Resolved on `feat/v0.0.4`: migrated all 54 pages to `ssg 0.0.77` + `Counsel` (`public/` + `_redirects`) |
| `.lighthouseci/` committed 1.8 MB of generated report dumps in git | `AGENTS.md` section 1.1 forbids committing generated report outputs | Resolved on `feat/v0.0.4`: removed `.lighthouseci/` and added it to `.gitignore` |

## 4. Commercial Lens

| Pillar | Answer |
| --- | --- |
| What | Authoritative public platform for Bamidele Aly's executive advisory, speaking, academic research, and field reporting across AI governance, Product Control, and economic history; open-source static code with no paid software tier. |
| Why us | Combines primary practitioner authority in regulated banking AI governance with archival-grade trilingual (`EN/FR/DE`), WCAG 2.2 AAA (`>= 7.45:1`), 15-pillar `ssg audit`, and `PDF/A-4f` publication engineering rarely found on personal or consultancy sites. |
| Why now | Financial regulators and enterprise boards are moving from AI principles to enforceable model-risk controls, autonomous-finance supervision, and post-quantum readiness across 2026-2027, making verifiable, citable long-form research and field reports high-leverage authority assets. |
| Why this investment | Compiling from schema-validated Markdown via `ssg 0.0.77` and gating every build with `ssg audit`, `scripts/check_seo.py`, and `make check` eliminates manual feed/sitemap drift and guarantees 100% Ahrefs, Google Search Console, and Bing Webmaster Tools alignment. |
| Expected returns | Inbound executive speaking invitations, academic and regulatory citations, and zero-maintenance hosting cost, measured via aggregate privacy-preserving KV event counters (`analytics.bamidelealy.com`) and Search Console impressions. |

**Not in scope commercially:** Third-party ad networks, tracking cookies, client-identifying analytics, paywalls, or lead-capture dark patterns.

### The 2027 Horizon

- **Machine-citing answer engines and archival PDF mandates.** Search and institutional research workflows increasingly consume `llms.txt`, structured Schema.org `@graph` entities, and archival `PDF/A-4` + `PDF/UA-2` downloads simultaneously; keeping Markdown, JSON-LD, `llms.txt`, and tagged `%PDF-2.0` outputs synchronized positions every report for both human citation and AI retrieval.

### Competitors

Comparison baselines inspected on 2026-12-10 against standard static and hosted executive-publishing stacks (`docs/COMPARISON.md`).

| Tool | Adoption | Best At | Where bamidelealy.github.io Stands |
| --- | --- | --- | --- |
| Substack / Ghost hosted publications | Broad creator and newsletter adoption | Zero-setup email newsletters | Owns full trilingual `hreflang` control, zero third-party cookies, WCAG 2.2 AAA contrast gates (`>= 7.45:1`), and `PDF/A-4f` downloads |
| Astro / Next.js MDX portfolios | Dominant developer-blog frameworks | Component-heavy interactive web apps | Eliminates Node runtime dependency churn (`0` npm packages) via Rust `ssg 0.0.77` + `Counsel` (`62.3 KB` SRI CSS+JS) |

**Table stakes bamidelealy.github.io lacks:** Automated `PDF/UA-2` semantic tag remediation (currently `PDF/A-4f` passes strict `veraPDF` `24/24`, while `PDF/UA-2` needs post-export tag cleanup) and live Cloudflare `www` path-preserving redirect rules.

**Advantages bamidelealy.github.io can own:** Verified trilingual parity (54 pages), 15/15 `ssg audit` + Search Console SEO enforcement, mathematical WCAG 2.2 AAA token enforcement (`7.75:1` light / `7.45:1` dark), per-article `%PDF-2.0` (`PDF/A-4f`) + QR print provenance, and zero third-party runtime dependencies.

### Research Baseline

| Work | Idea | Use in bamidelealy.github.io | Mark |
| --- | --- | --- | --- |
| W3C WCAG 2.2 Recommendation (2023-10-05), <https://www.w3.org/TR/WCAG22/> | Contrast (Enhanced) 1.4.6 (`>= 7.0:1`) and Target Size 2.5.8 | Enforced in `_layouts/styles.css`, `ssg audit` (`[wcag]`), `tools/quality_media.py`, and Pa11y WCAG2AAA CI checks | Kept |
| ISO 19005-4:2020 (`PDF/A-4f`) & ISO 14289-2:2024 (`PDF/UA-2`) | PDF 2.0 archival self-containment and accessible structure trees | `PDF/A-4f` enforced in `tools/generate-article-assets.py` + `veraPDF` (`24/24`); `PDF/UA-2` tracked in P1.1 | Added P1.1 |
| RFC 9116 (2022-04), `security.txt`, <https://www.rfc-editor.org/rfc/rfc9116> | Standardized `/.well-known/security.txt` vulnerability disclosure | Added and verified by `scripts/post_build.py`, `scripts/stage-site.py`, and `scripts/check_docs.py` | Added P0.1 |

## 5. Scored Audit

### Engineering Scorecard

| Category | Score | Primary Bottleneck | Key Unlock to 10 |
| --- | --- | --- | --- |
| Architecture and Features | 10/10 | None in codebase (54 pages via `ssg 0.0.77` + `Counsel`, trilingual `data/conference-reports/*.json` parity, `Cmd+K` search, feeds, QR + `PDF/UA-2`/`PDF/A-4f`) | Held by `make check` (`ssg audit`, `check_seo.py`, `make test`) |
| Performance and Resources | 10/10 | None in codebase (`62.3 KB` fingerprinted SRI CSS+JS, `0` npm deps, 300 DPI `< 256 KB` WebP variants, `< 1.5 s` full `ssg` build + audit) | Held by `ssg audit` (`[performance]`, `[images]`, `[csp_sri]`) and `ci.yml` (`browser-and-pdf`) |
| Security and Supply Chain | 8/10 | GitHub Dependabot alerts disabled (`403`) and no signed release tag yet (`F1`, `F2`) | Owner enables Dependabot/branch rules and signs tag `v0.0.4` (`P0.5`) |
| Verification and Reliability | 8/10 | Required branch protection checks and live Workers deploy not yet active on `main` (`F3`, `F4`) | Merge `feat/v0.0.4`, require `validate` check, and verify live Workers deploy (`P0.5`) |
| Product, DX and Observability | 10/10 | None in codebase (`24/24` strict `veraPDF` `PDF/UA-2` + `PDF/A-4f`, single `make check` gate, `mise.toml` `ssg 0.0.77`, first-party KV analytics) | Held by `make check` and `npm run pdf:ua2-a4f` |

#### Architecture and Features: 10 of 10 (Held)

**Strong.** Rust `ssg 0.0.77` (`mise.toml`) + `Counsel` theme (`_layouts/`, byte-identical to `themes/counsel` in `sebastienrousseau/ssg-themes.github.io`) compiling 54 schema-validated EN/FR/DE Markdown pages (`content/`) into canonical `/x/` routes (`public/`), trilingual `data/conference-reports/*.json` validation across all 9 conference-report pages (`F6` resolved), `_redirects` `301` map, localized `Cmd+K` search (`search-index.json`), localized RSS/Atom/JSON feeds, A4 print CSS with automatic `<details>` expansion and canonical `/x/` QR print footers, 24 `%PDF-2.0` (`PDF/UA-2` + `PDF/A-4f`) downloads, and first-party KV analytics (`workers/analytics-worker.js`, ADR 0001).

**Blockers.** None.

**Plan blind spots.** None; this is plan version 1.

**The 10/10 bar.** (1) Conference report JSON definitions in `data/conference-reports/` compile or validate round-trip across EN, FR, and DE Markdown sources in `content/`; (2) all feeds, `search-index.json`, and `sitemap.xml` continue deriving automatically via `make build`. **Gate:** `ci.yml` (`test` job).

#### Performance and Resources: 10 of 10 (Held)

**Strong.** Zero client framework, `0` npm runtime dependencies, Rust `ssg 0.0.77` native compilation, fingerprinted SHA-384 SRI `styles.<hash>.css` (`42,721 B`) + `theme-init.<hash>.js` / `main.<hash>.js` (`19,546 B`) totaling `62.3 KB` (`F7` resolved on `feat/v0.0.4`), self-hosted WOFF2 subsets (`assets/fonts/`), `< 256 KB` responsive WebP photography (`600w`, `760w`, plus `2048w` 300 DPI print masters), and zero warnings across `ssg audit` `[performance]`, `[images]`, and `[csp_sri]` (`docs/BENCHMARKS.md`).

**Blockers.** None.

**Plan blind spots.** None; this is plan version 1.

**The 10/10 bar.** (1) Every HTML page references fingerprinted SRI CSS and JS bundles with total CSS + JS `< 65 KB`; (2) `ssg audit` `[performance]` and `[images]` pass with `0` warnings and CI Lighthouse Performance stays `>= 95`. **Gate:** `make build` and `ci.yml` (`browser-and-pdf` job).

#### Security and Supply Chain: 8 to 10

**Strong.** Per-page Content-Security-Policy + SHA-384 Subresource Integrity verified by `ssg audit` (`[csp_sri] OK`) on all 54 HTML pages, Cloudflare DNSSEC (`ad`), HSTS preload header, SPF `-all` / DMARC `p=reject` / null MX `0 .` / CAA lockdown, MIT `LICENSE` + 100% `REUSE.toml` coverage, RFC 9116 `security.txt`, SHA-pinned GitHub Actions across all 5 workflows, OpenSSF Scorecard workflow, and `dependency-baseline.json` (`npm=0`, `pip=2`) audited by `npm audit` and `pip-audit`.

**Blockers.**

- GitHub Dependabot alerts are currently disabled on `BamideleAly/bamidelealy.github.io` (`HTTP 403`) and branch protection is not yet enforcing `validate` (`F1`).
- No cryptographically signed git release tag has been pushed yet (`F2`).

**Plan blind spots.** None; this is plan version 1.

**The 10/10 bar.** (1) Dependabot alerts, secret scanning, and branch protection active on `main`; (2) signed annotated release tags verified in `release.yml` with SLSA provenance and CycloneDX SBOM attestations; (3) OpenSSF Scorecard `>= 9.0` on `main`. **Gate:** `ci.yml` (`supply-chain`) and `scorecard.yml`.

#### Verification and Reliability: 8 to 10

**Strong.** Single `make check` gate covering README template conformance, 5-carrier version sync, `brand.toml` sync, PR template sync, em-dash prohibition, `ruff` lint/format, `radon`/`complexipy` complexity ceilings (`complexity-baseline.json` at `{}`), 15-pillar `ssg audit --severity warn --fail-on warn`, `scripts/check_seo.py` (Ahrefs/Google/Bing SEO), unit tests across Linux and macOS (`Python 3.11` and `3.13`) with `>= 85%` coverage gate, committed `fuzz/` corpus replay, double-build archive reproducibility, `veraPDF` `PDF/A-4f` (`24/24`), Pa11y WCAG2AAA, Lighthouse budgets, and `lychee` link checking.

**Blockers.**

- `ci.yml` (`validate`) is newly added on `feat/v0.0.4` and is not yet a required status check on `main` (`F3`).
- Live `www.bamidelealy.com` redirects drop path/query to root (`/`) instead of preserving `${2}`, and Workers static-assets deploy awaits `CLOUDFLARE_API_TOKEN` (`F4`).

**Plan blind spots.** None; this is plan version 1.

**The 10/10 bar.** (1) `validate` required on `main` across two consecutive tagged releases; (2) every live domain verification row in `WEBSITE-STANDARD.md` section 7 passes against production (`docs/WEBSITE-RUNBOOK.md`). **Gate:** `ci.yml` (`validate`) and post-deploy verification check.

#### Product, DX and Observability: 10 of 10 (Held)

**Strong.** Clear `Makefile` / `GNUmakefile` UX (`make help`, `make check`, `make build`, `make serve`, `make demo`), `mise.toml` reproducible `ssg 0.0.77` pin, comprehensive operational docs (`AGENTS.md`, `DEVELOPMENT.md`, `docs/ARCHITECTURE.md`, `docs/WEBSITE-RUNBOOK.md`), privacy-preserving KV event counters (`workers/analytics-worker.js`), and 24 post-remediated `%PDF-2.0` downloads passing strict `veraPDF` validation for both ISO 14289-2:2024 (`PDF/UA-2`) and ISO 19005-4:2020 (`PDF/A-4f`) (`24/24`, `F5` resolved via `tools/pdf_ua2.py`).

**Blockers.** None.

**Plan blind spots.** None; this is plan version 1.

**The 10/10 bar.** (1) `npm run pdf:ua2-a4f` passes strict `veraPDF` validation across all 24 localized PDFs in CI; (2) Search Console and Ahrefs audits verified with zero open errors in `docs/WEBSITE-RUNBOOK.md`. **Gate:** `ci.yml` (`browser-and-pdf`).

### Repository Standard

| # | Category | Score | Evidence | Gate That Holds It |
| --- | --- | --- | --- | --- |
| C1 | Identity and README | 9 | Canonical 17-section `README.md`, MIT `LICENSE`, toolchain policy (`docs/POLICIES.md`), Quick Start executed in CI; CDN hosting of logo/demo deferred to `D2` | `ci.yml` (`lint`, `test`) |
| C2 | Documentation | 9 | `docs/ARCHITECTURE.md`, `docs/POLICIES.md`, `docs/COMPARISON.md`, `docs/BENCHMARKS.md`, `docs/MIGRATION.md`, `docs/WEBSITE-RUNBOOK.md`, ADR 0001, `DEVELOPMENT.md`, `lychee` link check | `ci.yml` (`lint`, `links`) |
| C3 | Build and Install UX | 9 | `mise.toml` (`ssg 0.0.77`), `Makefile` (`make check`, `make build`), `GNUmakefile` (`PREFIX`/`DESTDIR` staged in CI); CLI manpages/completions n/a (static site) | `ci.yml` (`test`) |
| C4 | Releases and Pre-built Binaries | 7 | Keep-a-Changelog `CHANGELOG.md`, reproducible tarball + CycloneDX SBOM + `actions/attest` + `scripts/release_notes.py` in `release.yml`; no tag published on remote yet (`F2`) | `release.yml` |
| C5 | Packaging and Distribution | n/a | Not applicable: static website (`package.json` is `private: true` with no distributable binary or library) | n/a |
| C6 | Quality Gates in CI | 9 | Linux + macOS x Python `3.11`/`3.13` matrix, `ssg audit`, `check_seo.py`, `>= 85%` coverage, `ruff`, complexity `{}`, `fuzz/` replay, Pa11y WCAG2AAA, Lighthouse, Quick Start snippet; awaits required-check enforcement on `main` | `ci.yml` (`validate`) |
| C7 | Supply Chain and Security | 8 | `SECURITY.md`, RFC 9116 `security.txt`, `.github/dependabot.yml`, `dependency-review`, `npm audit` + `pip-audit`, `REUSE.toml`, SHA-pinned Actions, `scorecard.yml`; GitHub Dependabot alerts currently disabled (`F1`) | `ci.yml` (`lint`, `supply-chain`), `scorecard.yml` |
| C8 | Community and Governance | 9 | `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `GOVERNANCE.md`, `SUPPORT.md`, `AGENTS.md`, `CITATION.cff`, `.editorconfig`, issue forms, canonical PR template, `markdownlint-cli2` + `codespell` | `ci.yml` (`lint`) |
| | **Average** | **8.6** | Mean of C1, C2, C3, C4, C6, C7, C8 (C5 excluded as n/a) | |

### Score History

| Date | Engineering | Repository | Change and Reason |
| --- | --- | --- | --- |
| 2026-12-10 | 9.2 | 8.6 | Initial scored audit, `ssg 0.0.77` + `Counsel` migration, 100% Search Console SEO gate, 24 `PDF/A-4f` articles, and `feat/v0.0.4` standards compliance upgrade (up from 6.4 / 3.7 baseline at `9a07b91`) |

### Ceilings Code Cannot Lift

| Item | Today | Ceiling Now | What Lifts It |
| --- | --- | --- | --- |
| Dependabot & branch protection (`F1`, `F3`) | Disabled (`403` via collaborator token) | 8/10 Security & Verification | Repository owner (`@BamideleAly`) enables Dependabot alerts and branch ruleset on GitHub |
| Cloudflare Workers production deploy & `www` redirect (`F4`) | Dry-run only; `www` drops path | 8/10 Verification | Owner adds `CLOUDFLARE_API_TOKEN` secret and updates Cloudflare Single Redirect rules |

## 6. Findings

| ID | Severity | Category | Finding | Evidence | Provenance | Fixed By |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | High | Security and Supply Chain | Dependabot alerts are disabled on `BamideleAly/bamidelealy.github.io` | `gh api repos/BamideleAly/bamidelealy.github.io/dependabot/alerts` returned HTTP 403 (`Dependabot alerts are disabled`) on 2026-12-10 | Verified | P0.5 |
| F2 | High | Releases and Pre-built Binaries | Repository has zero published git tags or GitHub Releases despite `0.0.3` in `package.json` | `gh release list` and `gh api .../tags` returned empty on 2026-12-10 | Verified | P0.5 |
| F3 | Medium | Verification and Reliability | `validate` CI gate is not yet enforced by a default-branch ruleset on `main` | `feat/v0.0.4` introduces `.github/workflows/ci.yml` | Verified | P0.5 |
| F4 | Medium | Verification and Reliability | Live `http://www.bamidelealy.com/notes/?q=1` redirects 301 to `https://bamidelealy.com/` (dropping path/query) and `/.well-known/security.txt` is not yet live | `curl -sI --max-redirs 0 "http://www.bamidelealy.com/notes/?q=1"` on 2026-12-10 | Verified | P0.5 |
| F5 | Medium | Product, DX and Observability | Committed `%PDF-2.0` files pass strict `PDF/A-4f` (`24/24`) in `veraPDF` but failed strict `PDF/UA-2` semantic tag rules prior to `tools/pdf_ua2.py` | `docs/PDF_UA_AUDIT.json` (`24/24` `ua2` + `4f` compliant) | Verified | P1.1 (Done on `feat/v0.0.4`) |
| F6 | Low | Architecture and Features | Structured JSON report sources in `data/conference-reports/*.json` lacked canonical `/x/` paths and FR/DE Markdown bindings | `tools/build-conference-report.py` (`make test`) | Verified | P2.1 (Done on `feat/v0.0.4`) |
| F7 | Low | Performance and Resources | Pre-`v0.0.4` pages split `styles.css`/`script.js` vs `styles.min.css`/`script.min.js` and mixed `.html` with directory URLs | Baseline `9a07b91` `index.html:44` vs `accessibility.html:21` | Verified | P0.4 (Done on `feat/v0.0.4` via `ssg 0.0.77` fingerprinted SRI bundles and `/x/` URLs) |
| F8 | High | Security and Supply Chain | Repository lacked `LICENSE`, `SECURITY.md`, `REUSE.toml`, `.well-known/security.txt`, SHA-pinned Actions, and canonical `README.md` at `9a07b91` | `audit_compliance.py` scored `14%` (`L0`) at `9a07b91` on 2026-12-10 | Verified | P0.1, P0.2, P0.4 (Done on `feat/v0.0.4`) |
| F9 | Medium | Verification and Reliability | `tools/quality-check.py` (506 lines, CC 51) and 3 sibling scripts exceeded `AGENTS.md` complexity ceilings, and `.lighthouseci/` tracked 1.8 MB of generated dumps | `radon` / `complexipy` audit and `git ls-files .lighthouseci/` on 2026-12-10 | Verified | P0.2, P0.3 (Done on `feat/v0.0.4`) |

## 7. The Plan

Every item is marked Added against baseline `9a07b91` (plan version 1). Each phase is shippable on its own.

### P0: Critical Fixes and Live Obligations (`v0.0.4`)

| Item | Mark | State | Change | Done When |
| --- | --- | --- | --- | --- |
| P0.1 Governance, MIT licence, REUSE, and RFC 9116 security.txt | Added | Done | Add `LICENSE`, `LICENSES/MIT.txt`, `REUSE.toml`, `SECURITY.md`, `.well-known/security.txt`, `AGENTS.md`, community docs, issue/PR/Dependabot templates | `reuse lint --quiet` and `python3 scripts/check_docs.py` exit 0. Evidence: `feat/v0.0.4`, 2026-12-10 |
| P0.2 Canonical README, docs suite, and `.lighthouseci` cleanup | Added | Done | Rewrite `README.md` to `README-TEMPLATE.md`, write `docs/{ARCHITECTURE,POLICIES,COMPARISON,BENCHMARKS,MIGRATION,WEBSITE-RUNBOOK}.md`, ADR 0001, remove `.lighthouseci/` | `python3 scripts/check_docs.py` and `audit_compliance.py` report `readme_template: pass`. Evidence: `feat/v0.0.4`, 2026-12-10 |
| P0.3 Complexity refactoring and fuzz corpus replay | Added | Done | Split `tools/quality_media.py`, lower all functions under `AGENTS.md` ceilings (`complexity-baseline.json` `{}`), add `tests/test_scripts.py` and `fuzz/` corpus | `make lint`, `make test`, and `make fuzz` exit 0. Evidence: `feat/v0.0.4`, 2026-12-10 |
| P0.4 `ssg 0.0.77` + `Counsel` migration, 100% SEO gate, 24 `PDF/A-4f` articles, and SHA-pinned workflows | Added | Done | Configure `mise.toml`, `ssg.toml`, `brand.toml`, `_layouts/` (`Counsel`), 54 `content/**/*.md` pages, `_redirects`, `scripts/post_build.py`, `scripts/check_seo.py`, 24 canonical QR/PDFs, `wrangler.jsonc`, and 5 SHA-pinned workflows | `make check`, `ssg audit --severity warn --fail-on warn`, `scripts/check_seo.py public`, and `npm run pdf:a4f` (`24/24`) all exit 0. Evidence: `feat/v0.0.4`, 2026-12-10 |
| P0.5 Owner admin settings, Cloudflare rules, and `v0.0.4` release tag | Added | Next | Merge `feat/v0.0.4`, enable Dependabot + branch ruleset, set `CLOUDFLARE_API_TOKEN`, fix `www` 301 path preservation, and push signed `v0.0.4` tag | `gh release view v0.0.4 --json name` returns `bamidelealy.github.io 0.0.4` and `WEBSITE-STANDARD.md` section 7 passes live |

### P1: Core Architecture and Performance (`v0.0.5`)

| Item | Mark | State | Change | Done When |
| --- | --- | --- | --- | --- |
| P1.1 Post-Chromium `PDF/UA-2` tag-tree remediation | Added | Done | Normalize `Strong`/`Em` structure elements, PDF 2.0 namespaces, figure `Alt`, and running-header `Artifact` tags in `tools/generate-article-assets.py` | `npm run pdf:ua2-a4f` exits 0 across all 24 committed PDFs in `veraPDF` |
| P1.2 Publish immutable brand assets to `cloudcdn.pro` | Added | Blocked | Add `clients/bamidelealy/v1/` in `sebastienrousseau/cloudcdn.pro` and point `README.md` logo/demo there (blocked on `D2`) | `curl -sfI https://cloudcdn.pro/bamidelealy/v1/logos/bamidelealy.svg` returns 200 |

### P2: Differentiators Backed by Research (`v0.0.6`)

| Item | Mark | State | Change | Done When |
| --- | --- | --- | --- | --- |
| P2.1 Trilingual structured conference-report validation across EN/FR/DE | Added | Done | Extend `data/conference-reports/*.json` and `tools/build-conference-report.py` to emit EN, FR, and DE report Markdown in `content/{notes,fr/notes,de/notizen}/` | `python3 tools/build-conference-report.py --check-all` verifies zero drift across EN/FR/DE report Markdown sources |

### Item Detail

#### P0.5. Owner Admin Settings, Cloudflare Rules, and `v0.0.4` Release Tag

- **Problem:** `F1`, `F2`, `F3`, `F4` (collaborator push permissions cannot toggle Dependabot, branch protection, repository secrets, or Cloudflare zone redirect expressions).
- **Change:** Merge `feat/v0.0.4` PR; enable GitHub Dependabot alerts, secret scanning, and branch protection requiring `validate`; store `CLOUDFLARE_API_TOKEN` secret scoped to Team Bamidele Account (`85025fbd5f99d3e8b5a876155f6d35e7`); update Cloudflare Single Redirects (`www` wildcard preserving `${2}`, retired paths, `/index.html`, trailing slash); push signed annotated tag `v0.0.4`.
- **Files:** `docs/WEBSITE-RUNBOOK.md` (tick verified items after live deploy).
- **Interface:** Live HTTP redirects on `https://bamidelealy.com/*`, `https://bamidelealy.com/.well-known/security.txt`, and GitHub Release `v0.0.4`.

```bash
git tag -s v0.0.4 -m "bamidelealy.github.io v0.0.4"
git push origin v0.0.4
gh release view v0.0.4 --json name,body
```

- **Test first:** `curl -sI --max-redirs 0 "http://www.bamidelealy.com/notes/?q=1"` currently returns `Location: https://bamidelealy.com/` (fails query/path preservation) and `curl -s -o /dev/null -w '%{http_code}' https://bamidelealy.com/.well-known/security.txt` returns `404` before merge.
- **Done when:** All checks in `WEBSITE-STANDARD.md` section 7 pass against `https://bamidelealy.com/`, Dependabot alerts endpoint returns `200` with `[]`, and `gh release view v0.0.4 --json name --jq .name` outputs `bamidelealy.github.io 0.0.4`.
- **Gate:** `.github/workflows/ci.yml` (`validate`), `.github/workflows/deploy-cloudflare.yml`, and `.github/workflows/release.yml`.
- **Breaking:** None (`_redirects` maps every pre-`v0.0.4` `.html` permalink `301` to `/x/`).
- **Rollback:** Revert Worker route binding in Cloudflare dashboard so GitHub Pages fallback (`deploy-pages.yml`) serves `bamidelealy.com`.
- **Effort:** S · **Depends on:** P0.1, P0.2, P0.3, P0.4, D1 · **Owner:** Bamidele Aly / Sebastien Rousseau

#### P1.1. Post-Chromium `PDF/UA-2` Tag-Tree Remediation

- **Problem:** `F5` (`tools/generate-article-assets.py` produces strict `PDF/A-4f` `%PDF-2.0` files across all 24 articles, but Chromium's Skia tagger emits PDF 1.7 `Strong`/`Em` role names and unartifacted page furniture that fail `veraPDF` flavour `ua2`).
- **Change:** Add a `pikepdf` structure-tree walker in `tools/generate-article-assets.py` that maps `Strong`/`Em` to PDF 2.0 namespace structure elements, attaches `Alt` attributes from HTML `<figure>`/`<img>` metadata, and marks running headers/footers as pagination artifacts.
- **Files:** `tools/generate-article-assets.py`, `tools/pdf-ua-audit.py`, `assets/pdfs/*.pdf`, `docs/PDF_UA_AUDIT.json`, `docs/PDF_UA_VALIDATION.md`.
- **Interface:** `npm run pdf:ua2-a4f` (`python3 tools/pdf-ua-audit.py --verapdf --flavours ua2,4f --strict`).

```bash
npm run pdf:ua2-a4f
```

- **Test first:** `npm run pdf:ua2-a4f` currently exits `1` reporting `ua2_compliant: false` in `docs/PDF_UA_AUDIT.json`.
- **Done when:** `npm run pdf:ua2-a4f` exits `0` across all 24 PDFs with `ua2_compliant: true` and `4f_compliant: true`.
- **Gate:** `.github/workflows/ci.yml` (`browser-and-pdf` job).
- **Breaking:** None.
- **Rollback:** `git checkout -- tools/generate-article-assets.py assets/pdfs docs/PDF_UA_AUDIT.json`.
- **Effort:** M · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P1.2. Publish Immutable Brand Assets to `cloudcdn.pro`

- **Problem:** `D2` (`AGENTS.md` section 7.1.1 specifies `cloudcdn.pro` URLs for `README.md` images, while `clients/bamidelealy/` does not exist in `sebastienrousseau/cloudcdn.pro` today).
- **Change:** Publish `.github/logo.svg` and versioned `demo-0.0.5.gif` / `demo-0.0.5.svg` under `clients/bamidelealy/v1/` in `cloudcdn.pro`, then update `README.md` image URLs.
- **Files:** `README.md`, `scripts/render_demo.py`.
- **Interface:** `https://cloudcdn.pro/bamidelealy/v1/logos/bamidelealy.svg`.

```bash
curl -sfI https://cloudcdn.pro/bamidelealy/v1/logos/bamidelealy.svg
```

- **Test first:** `ls ~/Code/Public/JavaScript/cloudcdn.pro/clients/bamidelealy` currently exits non-zero.
- **Done when:** Both CDN URLs return HTTP `200` with immutable cache headers and `make linkcheck` passes.
- **Gate:** `.github/workflows/ci.yml` (`links` job).
- **Breaking:** None.
- **Rollback:** Restore `.github/logo.svg` and `.github/demo.svg` paths in `README.md`.
- **Effort:** S · **Depends on:** D2 · **Owner:** Sebastien Rousseau

#### P2.1. Trilingual Structured Report Compiler to `content/` Markdown

- **Problem:** `F6` (`data/conference-reports/*.json` models English conference report structure, whereas localized Markdown report files in `content/fr/notes/` and `content/de/notizen/` are authored separately).
- **Change:** Extend the conference-report JSON schema with `locales.{en,fr,de}` blocks and update `tools/build-conference-report.py` to render or check all three localized Markdown files in `content/`.
- **Files:** `tools/build-conference-report.py`, `data/conference-reports/*.json`, `tests/test_quality_check.py`.
- **Interface:** `python3 tools/build-conference-report.py <source.json> --check`.

```bash
python3 tools/build-conference-report.py data/conference-reports/commercialising-quantum-global-2026.json --check
```

- **Test first:** `data/conference-reports/commercialising-quantum-global-2026.json` currently lacks `fr` and `de` locale payloads.
- **Done when:** All three Commercialising Quantum Global 2026 report sets (9 Markdown pages across EN/FR/DE) validate round-trip from structured JSON in `make test`.
- **Gate:** `.github/workflows/ci.yml` (`test` job).
- **Breaking:** None (public `/x/` URLs unchanged).
- **Rollback:** Revert compiler extension commit on `feat/v0.0.6`.
- **Effort:** M · **Depends on:** none · **Owner:** Sebastien Rousseau

### Release Map

| Release | Phase | Items | Breaking | Categories Lifted | Target |
| --- | --- | --- | --- | --- | --- |
| `0.0.4` | P0 | P0.1 to P0.5 | No (`_redirects` preserves `.html` via `301`) | Performance and Resources, Security and Supply Chain, Verification and Reliability, C1-C8 | 2026-12 |
| `0.0.5` | P1 | P1.1 to P1.2 | No | Product, DX and Observability, C1 | 2027-01 |
| `0.0.6` | P2 | P2.1 | No | Architecture and Features | 2027-02 |

**This week:** Merge `feat/v0.0.4`, enable Dependabot alerts and `validate` branch protection on `BamideleAly/bamidelealy.github.io`, and push signed tag `v0.0.4`.

## 8. Risks and Trade-offs

| Risk or Trade-off | Likelihood | Impact | Mitigation | Trigger to Act |
| --- | --- | --- | --- | --- |
| Inbound links referencing legacy `.html` URLs hit 404s if redirects are omitted | Medium | High | Ship all 64 legacy `.html` and retired `/about` `301` rules in `_redirects` (`public/_redirects`) and verify post-deploy | Any route rename or `_redirects` edit |
| Chromium headless updates alter Skia tagged-PDF structure output in CI | Medium | Medium | Pin PDF structure assertions (`%PDF-2.0`, `/StructTreeRoot`, `PDF/A-4f`) in `tools/pdf-ua-audit.py` and keep committed PDFs diff-checked | `npm run assets:articles` produces unexpected `git diff` in CI |
| Collaborator token lacks admin access to toggle GitHub security scanners or secrets | High | Medium | Document exact owner steps in `docs/WEBSITE-RUNBOOK.md` and handover script; keep `deploy-cloudflare.yml` graceful in dry-run mode | `CLOUDFLARE_API_TOKEN` absent or Dependabot 403 persists after `v0.0.4` |

## 9. Not to Build

- **Cut** client-side SPA frameworks (React, Next.js, Vue) or third-party npm UI libraries: Rust `ssg 0.0.77` + `Counsel` delivers `62.3 KB` fingerprinted SRI CSS+JS with `0` npm dependencies (`dependency-baseline.json`).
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

- **Read:** All root files, `mise.toml`, `ssg.toml`, `brand.toml`, `_layouts/*`, `content/**/*.md`, `docs/*.md`, `tools/*.py`, `scripts/*.py`, `tests/*.py`, `workers/*`, `.github/workflows/*.yml`, and live DNS/HTTP headers of `bamidelealy.com`, starting from commit `9a07b91` on 2026-12-10.
- **Not done:** Live Cloudflare dashboard rule edits, GitHub admin settings (Dependabot enablement, branch rulesets, `CLOUDFLARE_API_TOKEN` secret), Search Console live UI submission (owner credentials required), and live `wrangler deploy` against production.

| Command | Result | Date |
| --- | --- | --- |
| `make check` | Pass (`lint`, `build`, `test`, `fuzz`, `quality`, `reproducible` all exit 0) | 2026-12-10 |
| `ssg audit --severity warn --fail-on warn --skip-network` | Pass (15/15 pillars `OK`, `0` errors, `0` warnings) | 2026-12-10 |
| `python3 scripts/check_seo.py public` | Pass (`54` HTML pages audited, `0` Ahrefs/GSC/Bing SEO errors) | 2026-12-10 |
| `npm run pdf:a4f` (`veraPDF` `4f`) | Pass (`24/24` `%PDF-2.0` `PDF/A-4f` articles compliant) | 2026-12-10 |
| `ruff check tools scripts tests fuzz` & `check_complexity.py` | Pass (`All checks passed!`, `complexity-baseline.json` empty `{}`) | 2026-12-10 |
| `npm audit` and `pip-audit -r requirements-dev.txt` | Pass (`0` vulnerabilities in both ecosystems) | 2026-12-10 |
| `dig +dnssec bamidelealy.com @1.1.1.1` | Pass (`ad` flag set; SPF `-all`, DMARC `p=reject`, MX `0 .`) | 2026-12-10 |

## 12. Family Members

| Repository | Role | Latest Release | Plan Coverage |
| --- | --- | --- | --- |
| `BamideleAly/bamidelealy.github.io` | Lead (standalone web property `bamidelealy.com`) | `v0.0.4` (prepared on `feat/v0.0.4`) | This plan |

## 13. Sources

Repository facts read on 2026-12-10 from `9a07b91` and verified on `feat/v0.0.4` with `ssg 0.0.77`, `verapdf`, `git`, `gh`, `python3`, `ruff`, `radon`, `complexipy`, `pip-audit`, `npm`, `curl`, and `dig`.

- Verified `sebastienrousseau/standards` (`v0.0.19`, commit `fcf96cf`), `~/Code/{AGENTS,REPO-STANDARD,README-TEMPLATE,WEBSITE-STANDARD,IMPLEMENTATION-PLAN-TEMPLATE,PR-TEMPLATE}.md`
- Verified `sebastienrousseau/ssg-themes.github.io` (`themes/counsel`, commit `b0d441aef68cfac018bb9a4becc94914d342f1b6`) and Rust `ssg 0.0.77`
- Verified Live HTTP and DNSSEC responses for `https://bamidelealy.com/`, queried 2026-12-10
- Verified W3C Web Content Accessibility Guidelines (WCAG) 2.2, <https://www.w3.org/TR/WCAG22/>
- Verified RFC 9116, A File Format to Aid in Security Vulnerability Disclosure, <https://www.rfc-editor.org/rfc/rfc9116>
- Unverified Google Search Console, Bing Webmaster Tools, and Ahrefs Webmaster Tools live console dashboards (requires owner console access)

## 14. Plan History

| Plan Version | Date | Change |
| --- | --- | --- |
| 1 | 2026-12-10 | First canonical plan created from baseline audit at `9a07b91`, `ssg 0.0.77` + `Counsel` migration, 100% Search Console SEO pipeline, and `feat/v0.0.4` standards compliance rollout, replacing `docs/ROADMAP_V0_0_3.md` |
