#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Bamidele Aly
# SPDX-License-Identifier: MIT
"""Serve the static site locally with production-like cache/security headers."""

from __future__ import annotations

import argparse
import functools
import gzip
import io
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATIC_EXTENSIONS = {
    ".avif",
    ".css",
    ".gif",
    ".ico",
    ".jpeg",
    ".jpg",
    ".js",
    ".json",
    ".png",
    ".svg",
    ".webmanifest",
    ".webp",
    ".woff2",
    ".xml",
}
COMPRESS_EXTENSIONS = {".css", ".html", ".js", ".json", ".svg", ".txt", ".xml"}


def _resolve_index(path: Path) -> Path | None:
    for index in ("index.html", "index.htm"):
        candidate = path / index
        if candidate.exists():
            return candidate
    return None


class HeaderHandler(SimpleHTTPRequestHandler):
    """Simple static handler applying production cache and security headers."""

    no_cache: bool = False

    def _serve_bytes(
        self, content_type: str, data: bytes, *, compressed: bool
    ) -> io.BytesIO:
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        if compressed:
            self.send_header("Content-Encoding", "gzip")
            self.send_header("Vary", "Accept-Encoding")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        return io.BytesIO(data)

    def send_head(self) -> io.BytesIO | None:  # type: ignore[override]
        path = Path(self.translate_path(self.path))
        if path.is_dir():
            resolved = _resolve_index(path)
            if resolved is None:
                return super().send_head()  # type: ignore[return-value]
            path = resolved
        if not path.exists() or not path.is_file():
            self.send_error(404, "File not found")
            return None
        data = path.read_bytes()
        use_gzip = (
            "gzip" in self.headers.get("Accept-Encoding", "")
            and path.suffix.lower() in COMPRESS_EXTENSIONS
        )
        payload = gzip.compress(data, compresslevel=9) if use_gzip else data
        return self._serve_bytes(
            self.guess_type(str(path)), payload, compressed=use_gzip
        )

    def end_headers(self) -> None:
        path = self.path.split("?", 1)[0]
        suffix = Path(path).suffix.lower()
        if self.no_cache:
            self.send_header("Cache-Control", "no-store, max-age=0")
        elif path.startswith("/assets/") or suffix in STATIC_EXTENSIONS:
            self.send_header("Cache-Control", "public, max-age=31536000, immutable")
        elif path == "/" or path.endswith("/") or suffix == ".html":
            self.send_header("Cache-Control", "public, max-age=300, must-revalidate")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "strict-origin-when-cross-origin")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header(
            "Permissions-Policy", "camera=(), microphone=(), geolocation=()"
        )
        super().end_headers()


def main(argv: list[str] | None = None) -> int:
    """Start local threaded HTTP server."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", default=8081, type=int)
    parser.add_argument("--dir", type=Path, default=ROOT / "public")
    parser.add_argument("--no-cache", action="store_true")
    args = parser.parse_args(argv)
    serve_root = (args.dir if args.dir.is_dir() else ROOT).resolve()
    HeaderHandler.no_cache = bool(args.no_cache)
    handler = functools.partial(HeaderHandler, directory=str(serve_root))
    server = ThreadingHTTPServer((args.host, args.port), handler)
    print(f"Serving {serve_root} at http://{args.host}:{args.port}/")
    server.serve_forever()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
