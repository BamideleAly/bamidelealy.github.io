<!-- SPDX-FileCopyrightText: 2026 Bamidele Aly -->
<!-- SPDX-License-Identifier: MIT -->

# PDF/UA-2 and PDF/A-4f Validation

The site ships browser-tagged, post-remediated static article PDFs under `assets/pdfs/`. The quality gate (`make quality`) verifies a PDF structure tree, QR/source print metadata, and `%PDF-2.0` containers for every long-form article across English, French, and German, and `veraPDF` verifies strict ISO 14289-2:2024 (`PDF/UA-2`) and ISO 19005-4:2020 (`PDF/A-4f`) compliance across all 24 PDFs.

## Standard Conformance

Headless Chrome exports tagged PDFs via Skia/PDF, and `tools/generate-article-assets.py` + `tools/pdf_ua2.py` remediate every committed article PDF as a `%PDF-2.0` container with:

- ISO 14289-2:2024 (`PDF/UA-2`) PDF 2.0 structure-tree namespaces (`http://iso.org/pdf2/ssn`), normalized `<Document>`, `<Sect>`, `<Div>`, `<P>`, `<LI>`/`<LBody>`, and `<Figure>` `/Alt` structure elements, `/ViewerPreferences << /DisplayDocTitle true >>`, and `/Artifact BMC ... EMC` wrapping for untagged page furniture;
- ISO 19005-4:2020 (`PDF/A-4f`) XMP metadata, embedded sRGB IEC61966-2.1 `OutputIntent`, and embedded-files dictionary conformance.

All 24 committed PDFs (`24/24`) pass strict combined `PDF/UA-2` and `PDF/A-4f` validation (`npm run pdf:ua2-a4f`, recorded in `docs/PDF_UA_AUDIT.json`).

## Commands

Fast structural tagged-PDF audit (run automatically by `make quality` and `make check`):

```bash
npm run pdf:audit
```

Strict `PDF/A-4f` audit with `verapdf`:

```bash
npm run pdf:a4f
```

Strict combined `PDF/UA-2` + `PDF/A-4f` audit with `verapdf`:

```bash
npm run pdf:ua2-a4f
```

The audit writes `docs/PDF_UA_AUDIT.json` with byte sizes, PDF header version, structure-tree presence, and `veraPDF` rule summaries.
