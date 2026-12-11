# Package recipes select an upstream asset, pin both digests, and stage its payload.
PROXY ?= http://127.0.0.1:8888
CACHE = ../tarball/$(FILENAME)
SHA256 = $(SHA256_$(ARCH))
SHA256SUM := $(shell command -v sha256sum || echo 'shasum -a 256')

all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done

link:
	@echo "$(WEB_URL)"

download:
	@set -eu; if [ ! -f "$(CACHE)" ]; then \
		mkdir -p ../tarball; \
		part=$$(mktemp "$(CACHE).XXXXXX"); trap 'rm -f "$$part"' EXIT; \
		curl --fail --silent --show-error --location --retry 3 --proxy "$(PROXY)" "$(WEB_URL)" -o "$$part"; \
		printf '%s  %s\n' "$(SHA256)" "$$part" | $(SHA256SUM) -c -; \
		mv "$$part" "$(CACHE)"; \
	fi

verify: download
	@printf '%s  %s\n' "$(SHA256)" "$(CACHE)" | $(SHA256SUM) -c -

prepare: verify
	rm -rf stage
	mkdir -p stage

extract: prepare
get: extract
build: rpm deb
rpm: extract
	../bin/nfpm package --config nfpm.yaml --packager rpm --target ../dist/rpm/
deb: extract
	../bin/nfpm package --config nfpm.yaml --packager deb --target ../dist/deb/

clean:
	rm -rf stage

.NOTPARALLEL:
.PHONY: default all one link download verify prepare extract get build rpm deb clean
