ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH  = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

PACKAGE=lego
REPONAME=go-acme/lego
VERSION=5.9.0
RELEASE_PAGE=https://github.com/$(REPONAME)/releases/tag/v$(VERSION)
FILENAME=$(PACKAGE)_v$(VERSION)_linux_$(ARCH).tar.gz
WEB_URL=https://github.com/$(REPONAME)/releases/download/v$(VERSION)/$(FILENAME)
ARCHIVE=../tarball/$(FILENAME)
SHA256_amd64=996d191bd3684e812df703d8dd72cf4f8afe8965f41c5bf49da1f2df9904a793
SHA256_arm64=3bce4a80ae89416ce3f31dc661e2a6e3c1e98e2c96217091f20bee46a9647dcc
SHA256=$(SHA256_$(ARCH))
SHA256SUM := $(shell command -v sha256sum 2>/dev/null || echo 'shasum -a 256')

.NOTPARALLEL:
.PHONY: all one link download verify extract get build rpm deb clean

all:
	@set -e; for a in $(ARCHS); do $(MAKE) one ARCH=$$a; done

one: build clean
link:
	@echo $(RELEASE_PAGE)
	@echo $(WEB_URL)

download: $(ARCHIVE)
$(ARCHIVE):
	@mkdir -p ../tarball
	@set -eu; tmp=$$(mktemp "$@.XXXXXX"); trap 'rm -f "$$tmp"' 0; \
	  curl -fL --retry 2 "$(WEB_URL)" -o "$$tmp"; \
	  echo "$(SHA256)  $$tmp" | $(SHA256SUM) -c -; \
	  mv "$$tmp" "$@"

verify: download
	@echo "$(SHA256)  $(ARCHIVE)" | $(SHA256SUM) -c -

get: extract
extract: verify
	mkdir -p stage
	tar -xzf $(ARCHIVE) -C stage lego LICENSE CHANGELOG.md

build: rpm deb
rpm: extract
	../bin/nfpm package --config nfpm.yaml --packager rpm --target ../dist/rpm/
deb: extract
	../bin/nfpm package --config nfpm.yaml --packager deb --target ../dist/deb/

clean:
	rm -rf stage
