# SPDX-FileCopyrightText: 2026 Bamidele Aly
# SPDX-License-Identifier: MIT
#
# Developer task runner. `make check` is the single verification gate.

PYTHON   ?= python3
NODE     ?= node
NPX      ?= npx --yes
MDLINT   := markdownlint-cli2@0.24.1
BUILD    := build
VERSION  := $(shell tr -d '[:space:]' < VERSION)
SSG      := $(shell if command -v ssg >/dev/null 2>&1; then echo "ssg"; else echo "mise exec cargo:ssg@0.0.77 -- ssg"; fi)

.PHONY: all help brand check lint fmt test fuzz build quality audit reproducible sbom \
        demo linkcheck inventory serve print-report templates clean

all: check

help: ## List available developer tasks
	@grep -hE '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  %-14s %s\n", $$1, $$2}'

brand: ## Sync brand.toml shared and locale keys into content/**/*.md
	$(PYTHON) scripts/brand_sync.py brand.toml content

check: lint build test fuzz quality reproducible ## Run every local and CI verification gate
	@echo "make check: all gates passed"

lint: ## Validate docs, versions, plan, names, brand sync, SPDX/REUSE, Python lint/format/complexity, locks, and JS syntax
	$(PYTHON) scripts/check_docs.py
	$(PYTHON) scripts/check_plan.py docs/IMPLEMENTATION-PLAN.md
	$(PYTHON) scripts/check_names.py --upstream _layouts .
	$(PYTHON) scripts/brand_sync.py brand.toml content --check
	$(PYTHON) scripts/check_complexity.py
	$(PYTHON) scripts/check_lock.py
	$(NODE) --check _layouts/main.js
	$(NODE) --check _layouts/theme-init.js
	$(NODE) --check workers/analytics-worker.js
	$(NODE) --check workers/notFound.js
	@if command -v ruff >/dev/null 2>&1; then ruff check tools scripts tests fuzz && ruff format --check tools scripts tests fuzz; fi
	@if command -v codespell >/dev/null 2>&1; then codespell; fi
	@if command -v reuse >/dev/null 2>&1; then reuse lint --quiet; fi
	@if command -v markdownlint-cli2 >/dev/null 2>&1; then markdownlint-cli2; fi

fmt: ## Format Python scripts and tests with ruff
	ruff check --fix tools scripts tests fuzz
	ruff format tools scripts tests fuzz

test: ## Run unit tests and structured conference-report checks
	$(PYTHON) -m unittest discover -s tests -p 'test_*.py'
	@for f in data/conference-reports/*.json; do $(PYTHON) tools/build-conference-report.py "$$f" --check >/dev/null || exit 1; done

fuzz: ## Replay the committed parser and validator seed corpus
	$(PYTHON) -m unittest discover -s fuzz -p 'test_*.py'

build: ## Compile content/**/*.md with SSG 0.0.77 (Counsel theme), post-process, audit, and stage
	$(PYTHON) scripts/brand_sync.py brand.toml content --check
	$(SSG) build -f ssg.toml -q
	$(PYTHON) scripts/post_build.py
	$(SSG) audit -f ssg.toml -o public --severity warn --fail-on warn --skip-network
	$(PYTHON) scripts/check_seo.py public
	$(PYTHON) scripts/stage-site.py --out $(BUILD)/site --verify-idempotent

quality: ## Run SEO console gate, static HTML, WCAG AAA contrast, image, QR, and PDF structure checks
	$(PYTHON) scripts/check_seo.py public
	$(PYTHON) tools/quality-check.py
	$(PYTHON) tools/pdf-ua-audit.py --check

audit: ## Run npm and Python dependency advisory audits
	npm audit
	pip-audit --ignore-vuln GHSA-rr9w-vmjp-9cg9 -r requirements-dev.txt

reproducible: ## Package the compiled site twice under SOURCE_DATE_EPOCH and require byte-identical archives
	rm -rf $(BUILD)/repro-a $(BUILD)/repro-b
	SOURCE_DATE_EPOCH=$$(git log -1 --format=%ct) $(PYTHON) scripts/stage-site.py --out $(BUILD)/repro-a/site --archive $(BUILD)/repro-a/bamidelealy-site-v$(VERSION).tar.gz >/dev/null
	SOURCE_DATE_EPOCH=$$(git log -1 --format=%ct) $(PYTHON) scripts/stage-site.py --out $(BUILD)/repro-b/site --archive $(BUILD)/repro-b/bamidelealy-site-v$(VERSION).tar.gz >/dev/null
	cd $(BUILD)/repro-a && shasum -a 256 *.tar.gz > ../repro-a.sha256
	cd $(BUILD)/repro-b && shasum -a 256 *.tar.gz > ../repro-b.sha256
	diff -u $(BUILD)/repro-a.sha256 $(BUILD)/repro-b.sha256
	@echo "reproducible: both release archives byte-identical"

sbom: ## Generate a CycloneDX 1.5 SBOM for the compiled website
	$(PYTHON) scripts/stage-site.py --out $(BUILD)/site --sbom $(BUILD)/bamidelealy-site-v$(VERSION).cdx.json

demo: ## Render .github/logo.svg and .github/demo.svg deterministically from site metadata
	$(PYTHON) scripts/render_demo.py

linkcheck: build ## Check internal and external links with lychee
	lychee --config lychee.toml '*.md' 'docs/**/*.md'
	lychee --config lychee.toml --root-dir "$(CURDIR)/public" 'public/**/*.html'

inventory: ## Print machine-readable JSON inventory of all compiled HTML pages
	$(PYTHON) tools/site-inventory.py

serve: ## Start the local production-header HTTP server on 127.0.0.1:8081 serving public/
	$(PYTHON) tools/serve-with-headers.py --port 8081

print-report: ## Export headless Chrome tagged print PDF for the main conference report
	$(PYTHON) tools/export-print-pdf.py http://127.0.0.1:8081/notes/commercialising-quantum-global-2026/ /tmp/cqg-overview-print.pdf

templates: ## Sync .github/pull_request_template.md from ~/Code/PR-TEMPLATE.md
	cp $(HOME)/Code/PR-TEMPLATE.md .github/pull_request_template.md

clean: ## Remove staged build outputs, caches, and temporary logs
	rm -rf $(BUILD) dist .coverage .pytest_cache .ruff_cache *.log
