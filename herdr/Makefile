ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

PACKAGE=herdr
VERSION=0.9.5
RELEASE=1PGSTY
REPONAME=herdrdev/herdr
ASSET=herdr-linux-$(RARCH)
FILENAME=$(PACKAGE)-$(VERSION)-linux-$(ARCH)
WEB_URL=https://github.com/$(REPONAME)/releases/download/v$(VERSION)/$(ASSET)
SHA256_amd64=14d9e8bc8b4a9e0118d77c32266f76d461f09b40342eb23752960bd89f59929d
SHA256_arm64=17d7536f2da50859523680ef279dffcac8e4a235f4e46fe8da6c2ec44141897c

default: all
one: build clean

include ../mk/release-binary.mk

extract:
	install -m 0755 "$(CACHE)" stage/herdr
