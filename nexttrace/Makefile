# Keep the Full DEBs with their upstream revision and use their payloads for the RPMs.
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DEB=1
PACKAGE=nexttrace
VERSION=1.7.7
RELEASE=1PGSTY
REPONAME=nxtrace/NTrace-core
DEB_VERSION=$(VERSION)+1
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=nexttrace_1.7.7+1_amd64.deb
DEB_URL_amd64=https://github.com/nxtrace/nexttrace-debs/releases/download/v1.7.7/nexttrace_1.7.7%2B1_amd64.deb
SHA256_DEB_amd64=9193e058e434eb2bf3da610240b867f6ccf8f6033f31c49a1bda4a50117fe55a

DEB_FILE_arm64=nexttrace_1.7.7+1_arm64.deb
DEB_URL_arm64=https://github.com/nxtrace/nexttrace-debs/releases/download/v1.7.7/nexttrace_1.7.7%2B1_arm64.deb
SHA256_DEB_arm64=0950bc6647917c6e1c0f9de3c8f96a16739bf81b5f9241a0e85f2326d0ee4bb1

DEB_FILE=$(DEB_FILE_$(ARCH))
DEB_URL=$(DEB_URL_$(ARCH))
SHA256_DEB=$(SHA256_DEB_$(ARCH))
SHA256SUM := $(shell command -v sha256sum || echo 'shasum -a 256')

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify extract build clean

download:
	@if [ -f "../tarball/$(DEB_FILE)" ]; then cp "../tarball/$(DEB_FILE)" "$(DEB_FILE)"; else \
		curl --fail --silent --show-error --location --retry 3 --proxy "$(PROXY)" "$(DEB_URL)" -o "$(DEB_FILE).part" && mv "$(DEB_FILE).part" "$(DEB_FILE)"; fi

verify: download
	@printf '%s  %s\n' "$(SHA256_DEB)" "$(DEB_FILE)" | $(SHA256SUM) -c -
	@test "$$(dpkg-deb -f "$(DEB_FILE)" Package)" = "$(PACKAGE)"
	@test "$$(dpkg-deb -f "$(DEB_FILE)" Version)" = "$(DEB_VERSION)"
	@test "$$(dpkg-deb -f "$(DEB_FILE)" Architecture)" = "$(ARCH)"

extract: verify
	rm -rf stage
	dpkg-deb -x "$(DEB_FILE)" stage

get: extract
build: rpm deb
rpm: extract
	../bin/nfpm package --config nfpm.yaml --packager rpm --target ../dist/rpm/
deb: verify
	mkdir -p ../dist/deb
	cp -p $(DEB_FILE) ../dist/deb/$(DEB_FILE)

link:
	@echo "$(DEB_URL)"
clean:
	rm -rf stage
	rm -f "$(DEB_FILE)" "$(DEB_FILE).part"

.NOTPARALLEL:
.PHONY: default all one download verify extract get build rpm deb link clean
