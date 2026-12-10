<!-- SPDX-FileCopyrightText: 2026 Bamidele Aly -->
<!-- SPDX-License-Identifier: MIT -->

# Migration Guide

How `bamidelealy.github.io` transitioned from root-branch hand-authored `.html` files (`v0.0.2` and `v0.0.3`) to Rust `ssg 0.0.77`, the `Counsel` theme (`themes/counsel` from `sebastienrousseau/ssg-themes.github.io`), canonical `/x/` directory URLs, and Cloudflare Workers static-assets delivery (`v0.0.4`).

## 1. Hand-Authored Root `.html` vs `ssg 0.0.77` + `Counsel` (`v0.0.3` -> `v0.0.4`)

| Area | `v0.0.3` | `v0.0.4` |
| :--- | :--- | :--- |
| Content and templates | 51 hand-authored `.html` files + `styles.css` / `script.js` at repository root | 54 Markdown files in `content/` (`content.schema.toml`) + `brand.toml` + `Counsel` templates in `_layouts/` compiled by `ssg 0.0.77` (`mise.toml`) |
| Canonical URL shape | Mixed directory (`/`, `/notes/`) and `.html` leaf URLs (`/projects.html`, `/notes/<slug>.html`) | Uniform `/x/` trailing-slash directory URLs (`/projects/`, `/notes/<slug>/`) with `301` legacy `.html` rules in `_redirects` |
| Published directory | Entire repository root (`/`) including `_headers`, `tools/`, `tests/`, `.lighthouseci/` | Clean `public/` (`243` files) deployed directly by `wrangler.jsonc` and staged deterministically by `make build` |
| SEO & quality gates | `npm test && npm run quality` | `make check`: `ssg audit --severity warn --fail-on warn` (15/15 pillars), `scripts/check_seo.py` (Ahrefs/GSC/Bing), `lint`, `test`, `fuzz`, `quality`, `reproducible` |
| Workflow pinning | Unpinned `@v4`/`@v5` tags in `static-quality.yml` | Full 40-char commit SHAs across `ci.yml`, `deploy-cloudflare.yml`, `deploy-pages.yml`, `release.yml`, `scorecard.yml` |
| Security disclosure | HTML privacy/accessibility pages only | `SECURITY.md` plus RFC 9116 `/.well-known/security.txt` and `/security.txt` |

## 2. Adapting Local Contributor Commands

- Install the pinned `ssg 0.0.77` binary via `mise install` (`mise.toml` pins `"cargo:ssg" = "0.0.77"`).
- Edit page prose and frontmatter in `content/**/*.md`, shared site tokens in `brand.toml` (`python3 scripts/brand_sync.py`), and `Counsel` layout/CSS/JS templates in `_layouts/` rather than hand-editing compiled files inside `public/`.
- Run `make build` to compile `public/`, run `scripts/post_build.py`, verify all 15 `ssg audit` pillars (`0` warnings), and pass `scripts/check_seo.py public`.
- Replace ad-hoc `npm test && npm run quality` checks with `make check` (or `npm run check`), and keep generated Lighthouse JSON ephemeral in `/tmp/` (`.lighthouseci/` is gitignored).

## 3. Retiring or Redirecting Legacy Page Paths

When retiring or renaming a route (such as legacy `.html` paths or `/about.html`, `/fr/a-propos.html`, `/de/ueber.html` -> `/historian/`, `/fr/historienne/`, `/de/historikerin/`):

1. Add a permanent `301` redirect rule in [`_redirects`](../_redirects) mapping the retired route to its canonical `/x/` destination (automatically copied into `public/_redirects` by `scripts/post_build.py`).
2. Ensure the retired source file is removed from `content/` so `sitemap.xml`, `search-index.json`, `rss.xml`, `atom.xml`, `feed.json`, `llms.txt`, and `ai.txt` emit only active canonical `/x/` URLs.
3. Record and verify live redirect rules in [`docs/WEBSITE-RUNBOOK.md`](WEBSITE-RUNBOOK.md).
