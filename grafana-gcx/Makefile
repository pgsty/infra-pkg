ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

PACKAGE=grafana-gcx
VERSION=1.12.0
RELEASE=1PGSTY
REPONAME=grafana/gcx
ASSET=gcx_$(VERSION)_linux_$(ARCH).tar.gz
FILENAME=$(ASSET)
WEB_URL=https://github.com/$(REPONAME)/releases/download/v$(VERSION)/$(ASSET)
SHA256_amd64=dd994919ddfb39d784ff24dcda21c003e94760a70576992e7574a47582eb340c
SHA256_arm64=a405c1c1d5a0fdd98b3bca1102a72970636c7fbacab32e48e9a517b571dc2dcb

default: all
one: build clean

include ../mk/release-binary.mk

extract:
	tar -xzf "$(CACHE)" -C stage gcx LICENSE README.md
