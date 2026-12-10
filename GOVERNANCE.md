<!-- SPDX-FileCopyrightText: 2026 Bamidele Aly -->
<!-- SPDX-License-Identifier: MIT -->

# Governance

This repository holds the source, editorial content, and verification toolchain for `https://bamidelealy.com/`.

- **Decisions** are recorded in pull requests and, for architectural choices that affect future contributors, in `docs/ARCHITECTURE.md` and `docs/IMPLEMENTATION-PLAN.md`.
- **Releases** increment by `0.0.1` (`v0.0.1` -> `v0.0.2` -> `v0.0.3` -> `v0.0.4`), funneling all work for an iteration through a single `feat/v<next-version>` pull request targeting `main`.
- **Merging and tagging** are reserved for human maintainers; automated agents prepare branches, commits, verification gates, and pull requests, and never merge or tag on their own ([`AGENTS.md`](AGENTS.md)).
- **Conduct** is governed by [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md).

## Roles and Responsibilities

| Role | Who | Responsibilities |
| :--- | :--- | :--- |
| Site Owner | Bamidele Aly ([@BamideleAly](https://github.com/BamideleAly)) | Owns editorial content, publication decisions, repository administration, domain and Cloudflare account governance, and final release approval. |
| Technical Maintainer | Sebastien Rousseau ([@sebastienrousseau](https://github.com/sebastienrousseau)) | Maintains static site architecture, WCAG 2.2 AAA and PDF/A-4f engineering gates, CI workflows, supply-chain compliance, and release preparation. |
| Contributor | Anyone | Proposes factual fixes, accessibility improvements, or tooling updates via issue or pull request under [`CONTRIBUTING.md`](CONTRIBUTING.md). |
| Agent | AI assistants working for a maintainer | Operate strictly within [`AGENTS.md`](AGENTS.md), verify every change through `make check`, attribute commits with `Assisted-by:`, and hand merges and tags to the human maintainer. |
