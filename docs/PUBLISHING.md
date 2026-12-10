<!-- SPDX-FileCopyrightText: 2026 Bamidele Aly -->
<!-- SPDX-License-Identifier: MIT -->

# Publishing System

`bamidelealy.github.io` operates as a schema-validated multilingual static publishing system compiled by Rust `ssg 0.0.77` (`mise.toml`) with the `Counsel` theme (`_layouts/`) into `public/` and verified by `make check`.

## Content Types

### Standard Page

Used for home, projects, historian, studio, contact, privacy, accessibility, and localized equivalents (`content/*.md`, `content/fr/*.md`, `content/de/*.md`).

Required properties:

- Valid TOML/YAML frontmatter conforming to `content/content.schema.toml` (`title` `30-60` chars, `description` `110-160` chars, `lang`, `permalink` `/x/`, `alternates`)
- Reciprocal `en-GB`, `fr-FR`, `de-DE`, and `x-default` `hreflang` links and `og:url` matching `<link rel="canonical">`
- Explicit `Content-Security-Policy` `<meta>` tag and SHA-384 Subresource Integrity on CSS/JS bundles
- Single `<main id="main-content" class="reader-content">` and single `<h1>`
- Shared `Counsel` header navigation, language switcher, and localized governance footer links synced from `brand.toml`

### Long-Form Note and Research Paper

Used for essays and research papers under `content/notes/`, `content/fr/notes/`, and `content/de/notizen/`.

Required properties:

- All standard-page properties plus `layout: article` (`<article role="article">`)
- Author, publication/modification ISO dates, reading time, and `Article` + `BreadcrumbList` JSON-LD
- Static `%PDF-2.0` (`PDF/A-4f`) asset under `assets/pdfs/`
- Canonical `/x/` QR SVG under `assets/qr/`
- `1200x630` JPEG social card under `assets/social/` with matching `og:image:width` and `og:image:height`

### Conference Report

Used for report hubs and day/session reconstructions (`data/conference-reports/*.json` and `content/{notes,fr/notes,de/notizen}/commercialising-quantum-global-2026*.md`).

Required properties:

- All long-form note properties
- Top-of-article report navigation and expandable programme map (`<details>`)
- Responsive 3:2 photography sets (`2048x1365` master, `760x507` medium, `600x400` small) in JPEG and WebP at 300 DPI
- At least three page-specific `<details>/<summary>` FAQs backed by `FAQPage` JSON-LD

## Publishing Workflow

1. Author the English Markdown page under `content/` (`content/notes/<slug>.md`) ensuring frontmatter conforms to `content/content.schema.toml`.
2. Add the matching French (`content/fr/notes/<slug>.md`) and German (`content/de/notizen/<slug>.md`) localized Markdown pages with reciprocal `alternates` paths.
3. Add 300 DPI responsive photography variants (`< 256 KB` `-760.webp` web sources) and `1200x630` social preview cards under `assets/social/`.
4. Run `make build` (`ssg 0.0.77` + `scripts/post_build.py`) to compile `public/`, update `sitemap.xml`, `rss.xml`, `fr/rss.xml`, `de/rss.xml`, `atom.xml`, `feed.json`, `search-index.json`, and `llms.txt`, and update `ai.txt` and `README.md` page counts if applicable.
5. Start `make serve` and run `npm run assets:articles` to generate tagged `%PDF-2.0` (`PDF/A-4f`) downloads under `assets/pdfs/`, canonical `/x/` QR SVGs under `assets/qr/`, and `docs/SOCIAL_PREVIEW_QA.json`, followed by `make build` so `public/assets/` reflects the freshly generated assets.
6. Run `make check` and `npm run pdf:a4f` before opening the `feat/v<next-version>` pull request.
