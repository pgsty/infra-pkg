ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

PACKAGE=squawk
VERSION=2.77.0
RELEASE=1PGSTY
REPONAME=sbdchd/squawk
ASSET=squawk-linux-musl-$(if $(filter arm64,$(ARCH)),arm64,x64)
FILENAME=$(PACKAGE)-$(VERSION)-linux-$(ARCH)
WEB_URL=https://github.com/$(REPONAME)/releases/download/v$(VERSION)/$(ASSET)
SHA256_amd64=791241f1555455a3685e1eceb3c760e35c2410e48f5911321292fa06829657fd
SHA256_arm64=8b007bdb7848921630d1da85e67bf7d091f4da6262d73f46abcdacbf31c3c5e0

default: all
one: build clean

include ../mk/release-binary.mk

extract:
	install -m 0755 "$(CACHE)" stage/squawk
