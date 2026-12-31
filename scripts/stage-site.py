#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Bamidele Aly
# SPDX-License-Identifier: MIT
"""Stage the public static website tree and build reproducible release artifacts."""

from __future__ import annotations

import argparse
import gzip
import hashlib
import io
import json
import os
import shutil
import sys
import tarfile
import uuid
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC_ROOT_FILES = (
    "404.html",
    "_redirects",
    "ai.txt",
    "atom.xml",
    "favicon.ico",
    "favicon.svg",
    "feed.json",
    "index.html",
    "llms.txt",
    "manifest.json",
    "robots.txt",
    "rss.xml",
    "sbom.cdx.json",
    "search-index.json",
    "security.txt",
    "sitemap.xml",
)
PUBLIC_DIRS = (".well-known", "_csp", "assets", "de", "fr", "notes")
TEXT_SUFFIXES = {".css", ".html", ".js", ".json", ".svg", ".txt", ".xml"}
FORBIDDEN_STAGE_NAMES = {".DS_Store", "_headers", "CNAME"}
REQUIRED_SECURITY_FIELDS = (
    "Contact:",
    "Expires:",
    "Preferred-Languages:",
    "Canonical:",
    "Policy:",
)


def copy_clean_tree(src: Path, dst: Path) -> None:
    """Copy a public asset directory while skipping macOS and editor noise."""
    for item in sorted(src.rglob("*")):
        if item.name in FORBIDDEN_STAGE_NAMES:
            continue
        target = dst / item.relative_to(src)
        if item.is_dir():
            target.mkdir(parents=True, exist_ok=True)
        elif item.is_file():
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(item, target)


def _validate_public_source(source: Path) -> None:
    if not source.is_dir():
        raise SystemExit(f"Compiled output directory missing: {source}")
    missing_files = [f for f in PUBLIC_ROOT_FILES if not (source / f).is_file()]
    if missing_files:
        raise SystemExit(f"Missing required public root file: {missing_files[0]}")
    missing_dirs = [d for d in PUBLIC_DIRS if not (source / d).is_dir()]
    if missing_dirs:
        raise SystemExit(f"Missing required public directory: {missing_dirs[0]}")


def stage_site(out_dir: Path, src_root: Path | None = None) -> list[Path]:
    """Populate out_dir from the compiled public/ static website tree."""
    source = src_root if src_root is not None else (ROOT / "public")
    _validate_public_source(source)
    if out_dir.resolve() != source.resolve():
        shutil.rmtree(out_dir, ignore_errors=True)
        out_dir.mkdir(parents=True, exist_ok=True)
        copy_clean_tree(source, out_dir)
    return sorted(path for path in out_dir.rglob("*") if path.is_file())


def verify_security_txt(out_dir: Path) -> None:
    """Confirm security.txt and .well-known/security.txt match RFC 9116."""
    root_sec = (out_dir / "security.txt").read_text(encoding="utf-8")
    well_known = (out_dir / ".well-known" / "security.txt").read_text(encoding="utf-8")
    if root_sec != well_known:
        raise SystemExit("security.txt and .well-known/security.txt differ")
    for field in REQUIRED_SECURITY_FIELDS:
        if field not in well_known:
            raise SystemExit(f".well-known/security.txt missing {field}")
    for line in well_known.splitlines():
        if line.startswith("Expires:"):
            raw = line.split("Expires:", 1)[1].strip()
            expires = datetime.fromisoformat(raw)
            if expires <= datetime.now(UTC):
                raise SystemExit(f"security.txt Expires is not in the future: {raw}")


def verify_staged_tree(out_dir: Path, files: list[Path]) -> str:
    """Assert no forbidden files or development hosts exist and return tree digest."""
    verify_security_txt(out_dir)
    digest = hashlib.sha256()
    for path in files:
        rel = path.relative_to(out_dir).as_posix()
        if path.name in FORBIDDEN_STAGE_NAMES:
            raise SystemExit(f"Forbidden file staged in output: {rel}")
        data = path.read_bytes()
        if path.suffix.lower() in TEXT_SUFFIXES:
            text = data.decode("utf-8", errors="replace")
            if "127.0.0.1" in text or "localhost" in text:
                raise SystemExit(
                    f"Development host reference found in staged file: {rel}"
                )
        file_hash = hashlib.sha256(data).hexdigest()
        digest.update(f"{file_hash}  {rel}\n".encode())
    return digest.hexdigest()


def write_deterministic_archive(
    out_dir: Path, files: list[Path], archive_path: Path, epoch: int
) -> str:
    """Write a reproducible .tar.gz archive with normalized tar metadata and mtime."""
    archive_path.parent.mkdir(parents=True, exist_ok=True)
    tar_buffer = io.BytesIO()
    with tarfile.open(fileobj=tar_buffer, mode="w") as tar:
        for path in files:
            rel = path.relative_to(out_dir).as_posix()
            data = path.read_bytes()
            info = tarfile.TarInfo(name=rel)
            info.size = len(data)
            info.mtime = epoch
            info.mode = 0o644
            info.uid = 0
            info.gid = 0
            info.uname = ""
            info.gname = ""
            tar.addfile(info, io.BytesIO(data))
    compressed = gzip.compress(tar_buffer.getvalue(), compresslevel=9, mtime=epoch)
    archive_path.write_bytes(compressed)
    return hashlib.sha256(compressed).hexdigest()


def write_cyclonedx_sbom(
    out_dir: Path, files: list[Path], sbom_path: Path, version: str
) -> None:
    """Emit a deterministic CycloneDX 1.5 JSON SBOM for the staged site tree."""
    sbom_path.parent.mkdir(parents=True, exist_ok=True)
    components = [
        {
            "type": "file",
            "name": path.relative_to(out_dir).as_posix(),
            "hashes": [
                {
                    "alg": "SHA-256",
                    "content": hashlib.sha256(path.read_bytes()).hexdigest(),
                }
            ],
        }
        for path in files
    ]
    serial_uuid = uuid.uuid5(
        uuid.NAMESPACE_URL, f"https://bamidelealy.com/releases/v{version}"
    )
    payload = {
        "$schema": "http://cyclonedx.org/schema/bom-1.5.schema.json",
        "bomFormat": "CycloneDX",
        "specVersion": "1.5",
        "serialNumber": f"urn:uuid:{serial_uuid}",
        "version": 1,
        "metadata": {
            "component": {
                "type": "application",
                "name": "bamidelealy.github.io",
                "version": version,
                "licenses": [{"license": {"id": "MIT"}}],
            }
        },
        "components": components,
    }
    sbom_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    """Construct the command-line parser."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "build" / "site")
    parser.add_argument("--verify-idempotent", action="store_true")
    parser.add_argument(
        "--archive", type=Path, help="write reproducible tar.gz of staged site"
    )
    parser.add_argument("--sbom", type=Path, help="write CycloneDX 1.5 SBOM JSON")
    return parser


def main(argv: list[str] | None = None) -> int:
    """Stage the public site, verify invariants, and optionally package release assets."""
    args = build_parser().parse_args(argv)
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    epoch = int(os.environ.get("SOURCE_DATE_EPOCH", "0"))
    files = stage_site(args.out)
    first_digest = verify_staged_tree(args.out, files)
    if args.verify_idempotent:
        second_files = stage_site(args.out)
        second_digest = verify_staged_tree(args.out, second_files)
        if first_digest != second_digest:
            raise SystemExit(
                "Staging is not idempotent: tree digests differed across runs"
            )
    if args.archive:
        archive_sha = write_deterministic_archive(args.out, files, args.archive, epoch)
        print(f"archive: {archive_sha}  {args.archive}")
    if args.sbom:
        write_cyclonedx_sbom(args.out, files, args.sbom, version)
        print(f"sbom: {args.sbom}")
    print(
        f"staged {len(files)} public files into {args.out} (tree sha256: {first_digest})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
