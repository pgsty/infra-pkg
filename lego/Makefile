ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH  = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

PACKAGE=lego
REPONAME=go-acme/lego
VERSION=5.10.0
RELEASE_PAGE=https://github.com/$(REPONAME)/releases/tag/v$(VERSION)
FILENAME=$(PACKAGE)_v$(VERSION)_linux_$(ARCH).tar.gz
WEB_URL=https://github.com/$(REPONAME)/releases/download/v$(VERSION)/$(FILENAME)
ARCHIVE=../tarball/$(FILENAME)
SHA256_amd64=5a62f559ffd4df410e37ae299d79b8d8ce5fa1c8aa8498bd1422fc2df97a210d
SHA256_arm64=17623b42abc5ff655bf0683323d3418a113b2ab5c90dd3ebbf8a6c8e235ed95f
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
