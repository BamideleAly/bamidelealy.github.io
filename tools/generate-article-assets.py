#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Bamidele Aly
# SPDX-License-Identifier: MIT
"""Generate article PDFs, QR codes, and social preview QA metadata."""

from __future__ import annotations

import argparse
import importlib.util
import io
import json
import os
import re
import shutil
import subprocess
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

try:
    from PIL import Image, ImageFilter
except ImportError:  # pragma: no cover - installed via qrcode[pil].
    Image = None  # type: ignore[assignment]
    ImageFilter = None  # type: ignore[assignment]
try:
    import qrcode
    import qrcode.image.svg
except ImportError:  # pragma: no cover - dependency guidance is tested via CLI use.
    qrcode = None
try:
    import pikepdf
    from pikepdf import Array, Dictionary, Name, PdfImage, String
except ImportError:  # pragma: no cover - dependency guidance is tested via CLI use.
    pikepdf = None

ROOT = Path(__file__).resolve().parents[1]
PUBLIC_DIR = ROOT / "public"
PDF_DIR = ROOT / "assets" / "pdfs"
QR_DIR = ROOT / "assets" / "qr"
QA_PATH = ROOT / "docs" / "SOCIAL_PREVIEW_QA.json"
CANONICAL_HOST = "https://bamidelealy.com"
SRGB_PROFILE_CANDIDATES = (
    Path("/System/Library/ColorSync/Profiles/sRGB Profile.icc"),
    Path("/Library/ColorSync/Profiles/sRGB Profile.icc"),
    Path("/usr/share/color/icc/sRGB.icc"),
    Path("/usr/share/color/icc/colord/sRGB.icc"),
)
CHROME_CANDIDATES = (
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "google-chrome",
    "chromium",
    "chromium-browser",
)
OG_META_FIELDS = {
    "og:image": "og_image",
    "og:image:width": "og_width",
    "og:image:height": "og_height",
}
LASER_MAX_WIDTH = 1800
SHADOW_LIFT_LUT = [6 + round(249 * ((i / 255.0) ** 0.92)) for i in range(256)]


def resolve_master_report_image(src: str) -> Path | None:
    """Map an article figure `src` URL to its 2048px master JPEG when present."""
    raw_path = urlparse(src).path
    if "/assets/reports/" not in raw_path:
        return None
    unhashed = re.sub(r"\.[0-9a-f]{8}(\.(?:webp|jpg|jpeg))$", r"\1", raw_path)
    master_rel = re.sub(r"-(?:600|760)\.(?:webp|jpg|jpeg)$", ".jpg", unhashed)
    master_rel = re.sub(r"\.webp$", ".jpg", master_rel)
    candidate = ROOT / master_rel.lstrip("/")
    return candidate if candidate.exists() else None


class ArticleParser(HTMLParser):
    """Extract canonical URL, title, description, and Open Graph image fields."""

    def __init__(self) -> None:
        super().__init__()
        self.article_depth = 0
        self.in_title = False
        self.in_description = False
        self.title_parts: list[str] = []
        self.description_parts: list[str] = []
        self.canonical = ""
        self.og_image = ""
        self.og_width = ""
        self.og_height = ""
        self.report_images: list[Path] = []

    def _update_content_flags(
        self, tag: str, data: dict[str, str], classes: set[str]
    ) -> None:
        if tag == "article" and (
            self.article_depth > 0 or data.get("role") == "article"
        ):
            self.article_depth += 1
        self.in_title = self.in_title or (tag == "h1" and "essay-title" in classes)
        self.in_description = self.in_description or (
            tag == "p" and "essay-dek" in classes
        )

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = {key: value or "" for key, value in attrs}
        self._update_content_flags(tag, data, set(data.get("class", "").split()))
        if tag == "link" and data.get("rel") == "canonical":
            self.canonical = data.get("href", "")
        elif tag == "meta":
            target_attr = OG_META_FIELDS.get(data.get("property", ""))
            if target_attr:
                setattr(self, target_attr, data.get("content", ""))
        elif tag == "img" and self.article_depth > 0:
            master = resolve_master_report_image(data.get("src", ""))
            if master is not None:
                self.report_images.append(master)

    def handle_endtag(self, tag: str) -> None:
        if tag == "h1":
            self.in_title = False
        elif tag == "p":
            self.in_description = False
        elif tag == "article" and self.article_depth > 0:
            self.article_depth -= 1

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title_parts.append(data)
        if self.in_description:
            self.description_parts.append(data)

    @property
    def title(self) -> str:
        return re.sub(r"\s+", " ", " ".join(self.title_parts)).strip()

    @property
    def description(self) -> str:
        return re.sub(r"\s+", " ", " ".join(self.description_parts)).strip()


def find_chrome() -> str:
    """Locate a headless-capable Chrome or Chromium binary."""
    for candidate in CHROME_CANDIDATES:
        path = Path(candidate)
        if path.exists():
            return str(path)
        resolved = shutil.which(candidate)
        if resolved:
            return resolved
    raise SystemExit("Chrome or Chromium is required for PDF generation.")


def article_pages() -> list[Path]:
    """Return compiled long-form note and report HTML pages across EN, FR, and DE."""
    pages: list[Path] = []
    for folder in (
        PUBLIC_DIR / "notes",
        PUBLIC_DIR / "fr" / "notes",
        PUBLIC_DIR / "de" / "notizen",
    ):
        for page in sorted(folder.glob("*/index.html")):
            parser = ArticleParser()
            parser.feed(page.read_text(encoding="utf-8", errors="replace"))
            if parser.canonical and parser.title:
                pages.append(page)
    return pages


def asset_stem(page: Path) -> str:
    """Build hyphenated filename stem for an article's PDF and QR assets."""
    return "-".join(page.parent.relative_to(PUBLIC_DIR).parts)


def canonical_path(canonical: str) -> str:
    """Extract URL path component from a canonical URL."""
    return urlparse(canonical).path or "/"


def generate_qr(url: str, output: Path) -> None:
    """Render an accessible SVG QR code pointing to `url`."""
    if qrcode is None:
        raise SystemExit(
            "Install qrcode with `python3 -m pip install 'qrcode[pil]==8.2'` to generate QR assets."
        )
    output.parent.mkdir(parents=True, exist_ok=True)
    factory = qrcode.image.svg.SvgPathImage
    qr = qrcode.QRCode(
        error_correction=qrcode.constants.ERROR_CORRECT_Q,
        border=2,
        box_size=10,
        image_factory=factory,
    )
    qr.add_data(url)
    qr.make(fit=True)
    image = qr.make_image(
        attrib={
            "class": "print-qr-code",
            "role": "img",
            "aria-label": f"QR code for {url}",
        }
    )
    image.save(output)


def _run_chrome_pdf(command: list[str]) -> None:
    last_error: subprocess.CalledProcessError | None = None
    for _ in range(2):
        try:
            subprocess.run(command, check=True)
            return
        except subprocess.CalledProcessError as error:
            last_error = error
    if last_error is not None:
        raise last_error


def generate_pdf(
    chrome: str, base_url: str, page: Path, output: Path, article: ArticleParser
) -> None:
    """Export tagged PDF via Chrome and remediate to PDF 2.0 / PDF/A-4f."""
    output.parent.mkdir(parents=True, exist_ok=True)
    rel_dir = page.parent.relative_to(PUBLIC_DIR).as_posix()
    url = f"{base_url.rstrip('/')}/{rel_dir}/"
    has_mermaid = 'class="mermaid"' in page.read_text(
        encoding="utf-8", errors="replace"
    )
    extra_flags = ["--virtual-time-budget=8000"] if has_mermaid else []
    _run_chrome_pdf(
        [
            chrome,
            "--headless",
            "--no-sandbox",
            "--disable-gpu",
            "--no-pdf-header-footer",
            "--force-renderer-accessibility",
            "--export-tagged-pdf",
            "--enable-features=AccessibilityPDFExport",
            *extra_flags,
            f"--print-to-pdf={output}",
            url,
        ]
    )
    data = output.read_bytes()
    if len(data) < 10_000 or b"/StructTreeRoot" not in data:
        raise SystemExit(f"PDF export failed size or structure-tree gate: {output}")
    rewrite_pdf_2(output, article.title, article.report_images)


def _colour_print_jpeg(source: Image.Image) -> tuple[bytes, int, int]:
    """Prepare a 300-DPI full-colour sRGB JPEG balanced for colour and B&W printers."""
    img = source.convert("RGB")
    if img.width > LASER_MAX_WIDTH:
        height = max(1, round(img.height * LASER_MAX_WIDTH / img.width))
        img = img.resize((LASER_MAX_WIDTH, height), Image.Resampling.LANCZOS)
    y_chan, cb_chan, cr_chan = img.convert("YCbCr").split()
    lifted_y = y_chan.point(SHADOW_LIFT_LUT)
    balanced = Image.merge("YCbCr", (lifted_y, cb_chan, cr_chan)).convert("RGB")
    sharpened = balanced.filter(
        ImageFilter.UnsharpMask(radius=0.9, percent=95, threshold=3)
    )
    buffer = io.BytesIO()
    sharpened.save(buffer, format="JPEG", quality=85, optimize=True)
    return buffer.getvalue(), sharpened.width, sharpened.height


def _visit_xobject(
    xobj: pikepdf.Object, seen: set[tuple[int, int]], out: list[pikepdf.Object]
) -> None:
    objgen = xobj.objgen
    if objgen != (0, 0) and objgen in seen:
        return
    seen.add(objgen)
    subtype = xobj.get("/Subtype")
    if subtype == Name("/Image") and "/SMask" not in xobj:
        out.append(xobj)
    elif subtype == Name("/Form"):
        _collect_page_images(xobj, seen, out)


def _collect_page_images(
    owner: pikepdf.Object, seen: set[tuple[int, int]], out: list[pikepdf.Object]
) -> None:
    resources = owner.get("/Resources")
    if not isinstance(resources, Dictionary) or "/XObject" not in resources:
        return
    xobjs = resources["/XObject"]
    if not isinstance(xobjs, Dictionary):
        return
    for key in list(xobjs.keys()):
        _visit_xobject(xobjs[key], seen, out)


def _optimize_pdf_images_for_laser(
    pdf: pikepdf.Pdf, default_rgb: Array, report_images: list[Path] | None
) -> None:
    if Image is None:
        return
    images: list[pikepdf.Object] = []
    seen: set[tuple[int, int]] = set()
    for page in pdf.pages:
        _collect_page_images(page.obj, seen, images)
    masters = (
        report_images
        if report_images and len(report_images) == len(images)
        else [None] * len(images)
    )
    for xobj, master in zip(images, masters):
        pil_source = (
            Image.open(master) if master is not None else PdfImage(xobj).as_pil_image()
        )
        with pil_source:
            jpeg_bytes, width, height = _colour_print_jpeg(pil_source)
        if "/DecodeParms" in xobj:
            del xobj["/DecodeParms"]
        xobj.write(jpeg_bytes, filter=Name("/DCTDecode"))
        xobj["/Width"] = width
        xobj["/Height"] = height
        xobj["/BitsPerComponent"] = 8
        xobj["/ColorSpace"] = default_rgb


def rewrite_pdf_2(
    output: Path, title: str, report_images: list[Path] | None = None
) -> None:
    """Attach XMP metadata, sRGB OutputIntent, 300-DPI monochrome imagery, and %PDF-2.0."""
    if pikepdf is None:
        raise SystemExit(
            "Install pikepdf with `python3 -m pip install -r requirements-dev.txt` to write PDF 2.0 assets."
        )
    srgb_profile = find_srgb_profile()
    with pikepdf.Pdf.open(output, allow_overwriting_input=True) as pdf:
        root = pdf.Root
        metadata = pdf.make_stream(xmp_metadata(title))
        metadata.Type = Name("/Metadata")
        metadata.Subtype = Name("/XML")
        root.Metadata = metadata
        icc = pdf.make_stream(srgb_profile.read_bytes())
        icc.N = 3
        root.OutputIntents = Array(
            [
                Dictionary(
                    {
                        "/Type": Name("/OutputIntent"),
                        "/S": Name("/GTS_PDFA1"),
                        "/OutputConditionIdentifier": String("sRGB IEC61966-2.1"),
                        "/Info": String("sRGB IEC61966-2.1"),
                        "/DestOutputProfile": icc,
                    }
                )
            ]
        )
        default_rgb = Array([Name("/ICCBased"), icc])
        for page_obj in pdf.pages:
            resources = page_obj.get("/Resources", Dictionary())
            page_obj.Resources = resources
            resources.DefaultRGB = default_rgb
        _optimize_pdf_images_for_laser(pdf, default_rgb, report_images)
        names = root.get("/Names", Dictionary())
        root.Names = names
        names.EmbeddedFiles = Dictionary({"/Names": Array([])})
        if "/Info" in pdf.trailer:
            del pdf.trailer["/Info"]
        spec = importlib.util.spec_from_file_location(
            "pdf_ua2", ROOT / "tools" / "pdf_ua2.py"
        )
        if spec and spec.loader:
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            mod.remediate_pdf_ua2(pdf, title)
        pdf.save(output, force_version="2.0")
    data = output.read_bytes()
    if not data.startswith(b"%PDF-2.0") or b"/StructTreeRoot" not in data:
        raise SystemExit(
            f"PDF 2.0 rewrite failed header or structure-tree check: {output}"
        )


def xmp_metadata(title: str) -> bytes:
    """Build PDF/A-4f and PDF/UA-2 XMP packet bytes."""
    safe_title = (
        title.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&apos;")
    )
    return f"""<?xpacket begin="\ufeff" id="W5M0MpCehiHzreSzNTczkc9d"?>
<x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="bamidelealy-pdf-remediation">
 <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
  <rdf:Description rdf:about="" xmlns:pdfaid="http://www.aiim.org/pdfa/ns/id/" xmlns:pdfuaid="http://www.aiim.org/pdfua/ns/id/" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:xmp="http://ns.adobe.com/xap/1.0/" xmlns:pdf="http://ns.adobe.com/pdf/1.3/">
   <pdfaid:part>4</pdfaid:part>
   <pdfaid:rev>2020</pdfaid:rev>
   <pdfaid:conformance>F</pdfaid:conformance>
   <pdfuaid:part>2</pdfuaid:part>
   <pdfuaid:rev>2024</pdfuaid:rev>
   <dc:title><rdf:Alt><rdf:li xml:lang="x-default">{safe_title}</rdf:li></rdf:Alt></dc:title>
   <dc:creator><rdf:Seq><rdf:li>Bamidele Aly</rdf:li></rdf:Seq></dc:creator>
   <xmp:CreatorTool>Chromium print pipeline with pikepdf remediation</xmp:CreatorTool>
   <pdf:Producer>Chromium; pikepdf</pdf:Producer>
  </rdf:Description>
 </rdf:RDF>
</x:xmpmeta>
<?xpacket end="w"?>""".encode()


def find_srgb_profile() -> Path:
    """Locate an installed sRGB ICC colour profile on macOS or Linux."""
    configured = os.environ.get("SRGB_ICC_PROFILE")
    candidates = [Path(configured)] if configured else []
    candidates.extend(SRGB_PROFILE_CANDIDATES)
    for candidate in candidates:
        if candidate.exists():
            return candidate
    searched = ", ".join(str(item) for item in candidates)
    raise SystemExit(
        f"sRGB ICC profile not found. Set SRGB_ICC_PROFILE or install at: {searched}"
    )


def _process_article(
    page: Path, chrome: str | None, base_url: str, *, skip_existing: bool
) -> dict[str, str | bool]:
    article = ArticleParser()
    article.feed(page.read_text(encoding="utf-8", errors="replace"))
    stem = asset_stem(page)
    rel_dir = page.parent.relative_to(PUBLIC_DIR).as_posix()
    canonical = article.canonical or f"{CANONICAL_HOST}/{rel_dir}/"
    og_clean = re.sub(r"\.[0-9a-f]{8}(\.jpg)$", r"\1", article.og_image)
    pdf_path = PDF_DIR / f"{stem}.pdf"
    qr_path = QR_DIR / f"{stem}.svg"
    generate_qr(canonical, qr_path)
    reuse_pdf = (
        skip_existing
        and pdf_path.exists()
        and pdf_path.stat().st_size > 10_000
        and pdf_path.read_bytes().startswith(b"%PDF-2.0")
    )
    if chrome and not reuse_pdf:
        generate_pdf(chrome, base_url, page, pdf_path, article)
    return {
        "page": page.relative_to(ROOT).as_posix(),
        "title": article.title,
        "canonical": canonical,
        "pdf": pdf_path.relative_to(ROOT).as_posix(),
        "qr": qr_path.relative_to(ROOT).as_posix(),
        "og_image": og_clean,
        "og_width": article.og_width,
        "og_height": article.og_height,
        "social_preview_ok": article.og_width == "1200"
        and article.og_height == "630"
        and "/assets/social/" in og_clean,
    }


def main() -> int:
    """Generate QR SVGs, static PDF/A-4f assets, and docs/SOCIAL_PREVIEW_QA.json."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default="http://127.0.0.1:8081")
    parser.add_argument("--skip-pdf", action="store_true")
    parser.add_argument("--skip-existing", action="store_true")
    args = parser.parse_args()
    PDF_DIR.mkdir(parents=True, exist_ok=True)
    QR_DIR.mkdir(parents=True, exist_ok=True)
    chrome = None if args.skip_pdf else find_chrome()
    qa = [
        _process_article(page, chrome, args.base_url, skip_existing=args.skip_existing)
        for page in article_pages()
    ]
    QA_PATH.write_text(
        json.dumps({"articles": qa}, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(f"Generated assets for {len(qa)} articles")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
