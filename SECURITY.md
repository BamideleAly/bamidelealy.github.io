<!-- SPDX-FileCopyrightText: 2026 Bamidele Aly -->
<!-- SPDX-License-Identifier: MIT -->

# Security Policy

## Reporting a Vulnerability

If you discover a security issue or vulnerability on `https://bamidelealy.com/`, in the static site sources, in the publishing toolchain, or in `workers/analytics-worker.js`, report it privately:

- Through GitHub Security Advisories: [Report a vulnerability](https://github.com/BamideleAly/bamidelealy.github.io/security/advisories/new)
- Machine-readable disclosure metadata (RFC 9116): [`/.well-known/security.txt`](.well-known/security.txt) and [`/security.txt`](security.txt)

Do not disclose security issues in public GitHub issues or pull requests until they have been assessed and fixed.

You will receive an acknowledgement within 7 days and an assessment with a remediation plan or fix within 30 days. Advisories credit the reporter unless requested otherwise.

## Supported Versions

Only the latest release deployed from `main` is supported; fixes ship as the next `0.0.x` iteration on `feat/v<next-version>`.

## Scope

In scope:

- Public web pages and assets served on `https://bamidelealy.com/` (Content-Security-Policy bypasses, cross-site scripting, broken origin restrictions, unsafe third-party form handling).
- The aggregate first-party Cloudflare Worker (`workers/analytics-worker.js` on `https://analytics.bamidelealy.com/`), including CORS enforcement and input sanitisation.
- Build, staging, and audit scripts under `tools/` and `scripts/`, and GitHub Actions workflows under `.github/workflows/`.

Out of scope:

- Third-party infrastructure operated outside this repository (Formspree, LinkedIn, Cloudflare platform internals, GitHub Pages infrastructure).
- Automated scanner noise lacking a reproducible impact against the live site or repository code.

## How the Repository Is Protected

- Every non-redirect HTML page carries an explicit Content-Security-Policy restricting script, style, font, form-action, and `connect-src` origins (`self`, `https://formspree.io`, `https://analytics.bamidelealy.com`), verified by `tools/quality-check.py`.
- The Cloudflare zone enforces HTTPS, HSTS (`max-age=31536000; includeSubDomains; preload`), `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy: strict-origin-when-cross-origin`, and restrictive `Permissions-Policy` headers.
- Every GitHub Action in `.github/workflows/` is pinned to an immutable full commit SHA with least-privilege `permissions` and `persist-credentials: false`.
- Third-party dependencies are held to a committed ceiling in `dependency-baseline.json` (`0` npm runtime/dev packages, `2` pinned Python asset-generation packages) and audited with `npm audit` and `pip-audit`.
