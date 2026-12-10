# SPDX-FileCopyrightText: 2026 Bamidele Aly
# SPDX-License-Identifier: MIT
#
# Unix install contract staging the verified static site tree into DESTDIR/PREFIX.

PREFIX  ?= /usr/local
DESTDIR ?=
DATADIR := $(DESTDIR)$(PREFIX)/share/bamidelealy.github.io

include Makefile

.PHONY: install uninstall

install: build ## Stage the verified static site into $(DESTDIR)$(PREFIX)/share/bamidelealy.github.io
	mkdir -p "$(DATADIR)"
	cp -R $(BUILD)/site/. "$(DATADIR)/"

uninstall: ## Remove the staged static site from $(DESTDIR)$(PREFIX)/share/bamidelealy.github.io
	rm -rf "$(DATADIR)"
