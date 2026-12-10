<!-- SPDX-FileCopyrightText: 2026 Bamidele Aly -->
<!-- SPDX-License-Identifier: MIT -->

# Policies

Minimum toolchain floors, versioning rules, URL stability guarantees, and dependency discipline for `bamidelealy.github.io`.

## 1. Minimum Toolchain Policy

| Tool | Minimum Version | Enforced In | Policy for Raising the Floor |
| :--- | :--- | :--- | :--- |
| Rust `ssg` | `0.0.77` | `mise.toml` (`"cargo:ssg" = "0.0.77"`) and `.github/workflows/*.yml` | Advances deliberately via `mise.toml` pin bumps verified by `make check` and recorded in `CHANGELOG.md`. |
| Python | `3.11` | `.github/workflows/ci.yml` (`3.11` and `3.13` on Linux and macOS) | Rises only when the oldest active Python release tested in CI reaches end-of-life, recorded in `CHANGELOG.md` and this table. |
| Node.js | `20` | `.github/workflows/ci.yml` (`node --check` and `npx` runners) | Rises only with active Node.js Maintenance LTS end-of-life, recorded in `CHANGELOG.md`. |
| GNU Make | `3.81` | `Makefile` and `GNUmakefile` on macOS and Ubuntu runners | Locked to POSIX / macOS system `make` syntax (`3.81`) so clean macOS checkouts need no Homebrew `gmake`. |

## 2. Versioning and Release Branch Policy

- Releases increment strictly by `0.0.1` (`v0.0.1` -> `v0.0.2` -> `v0.0.3` -> `v0.0.4`).
- All changes for an iteration land on one `feat/v<next-version>` branch and funnel through a single pull request into `main`.
- `scripts/check_docs.py` enforces exact version agreement across `VERSION`, `package.json`, `package-lock.json`, `CITATION.cff`, and the top `## [<version>]` section of `CHANGELOG.md`.
- Git tags use `v<VERSION>` with signed annotated message `bamidelealy.github.io v<VERSION>`; GitHub Release titles use `bamidelealy.github.io <VERSION>` without a leading `v`.

## 3. URL and Output Stability Policy

- Every published canonical `/x/` directory URL across `/`, `/fr/`, `/de/`, `/notes/`, `/fr/notes/`, and `/de/notizen/` is treated as a public permalink. Retiring or renaming an existing path requires a permanent `301` redirect in `_redirects` (plus Cloudflare zone rule verification recorded in [`docs/WEBSITE-RUNBOOK.md`](WEBSITE-RUNBOOK.md)).
- Changing the compiled file set in `public/`, dropping a localized `hreflang` alternate, violating Ahrefs/Google/Bing title (`30-60` chars) or description (`110-160` chars) limits (`scripts/check_seo.py`), lowering a WCAG 2.2 AAA contrast token below `7.0:1`, or shipping an untagged PDF under `assets/pdfs/` fails `make check` and is treated as a breaking regression.

## 4. Dependency and Complexity Policy

- **Strict dependency ceiling**: `dependency-baseline.json` locks npm packages at `0` and Python asset-generation packages at `2` (`pikepdf==10.7.2`, `qrcode[pil]==8.2`). Adding any new package fails `scripts/check_lock.py` and requires prior maintainer approval and a documented rationale.
- **Complexity ceiling**: `complexity-baseline.json` is `{}`. Every Python file in `tools/`, `scripts/`, `tests/`, and `fuzz/` must remain at or under `500` lines, and every function within cyclomatic `10`, cognitive `15`, Halstead difficulty `30.0`, and `60` lines.
