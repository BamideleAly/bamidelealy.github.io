<!-- SPDX-FileCopyrightText: 2026 Bamidele Aly -->
<!-- SPDX-License-Identifier: MIT -->

# PDF/UA and PDF/A Validation

The site ships browser-tagged static article PDFs under `assets/pdfs/`. The quality gate (`make quality`) requires a PDF structure tree, QR/source print metadata, and `%PDF-2.0` containers for every long-form article across English, French, and German.

## Standard Boundary

Headless Chrome exports tagged PDFs via Skia/PDF, and `tools/generate-article-assets.py` rewrites the committed article PDFs as `%PDF-2.0` containers with a structure tree, XMP metadata, an sRGB output intent, and `PDF/A-4f` identifier metadata. All 24 committed PDFs pass strict `PDF/A-4f` validation in `veraPDF`.

Do not describe a generated PDF as `PDF/UA-2` compliant unless the strict combined validator (`npm run pdf:ua2-a4f`) passes. Remaining `PDF/UA-2` failures are semantic tag-tree limitations from browser PDF generation: unartifacted generated content, non-standard `Strong`/`Em` structure types, figure alternate text placement, and PDF 2.0 namespace rules.

## Commands

Fast structural tagged-PDF audit (run automatically by `make quality` and `make check`):

```bash
npm run pdf:audit
```

Strict `PDF/A-4f` target audit with `verapdf`:

```bash
npm run pdf:a4f
```

Strict `PDF/UA-1` and `PDF/UA-2` audit with `verapdf`:

```bash
npm run pdf:ua
```

Strict combined `PDF/UA-2` + `PDF/A-4f` target audit:

```bash
npm run pdf:ua2-a4f
```

The audit writes `docs/PDF_UA_AUDIT.json` with byte sizes, PDF header version, structure-tree presence, and XMP signals.

## Remediation Path for Full PDF/UA-2

If strict `PDF/UA-2` certification is required for an external submission, post-process the exported PDF with a dedicated remediation toolchain:

- PAC for interactive PDF/UA inspection;
- axesPDF for tagged-PDF structure remediation;
- Adobe Acrobat Preflight for PDF/UA and PDF/A profile checks;
- veraPDF (`npm run pdf:ua2-a4f`) for machine-readable conformance verification.
