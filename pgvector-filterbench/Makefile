ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

PACKAGE=pgvector-filterbench
VERSION=0.1.2
RELEASE=1PGSTY
REPONAME=lame13/pgvector-filterbench
ASSET=pgvector-filterbench_linux_$(ARCH)
FILENAME=$(PACKAGE)-$(VERSION)-linux-$(ARCH)
WEB_URL=https://github.com/$(REPONAME)/releases/download/v$(VERSION)/$(ASSET)
SHA256_amd64=9e7b145fe3d044bec1ade88f3b441e5bb667c86a82b7c1ccb7ab0dcddb475aeb
SHA256_arm64=170e08131b69601fc20529d25f929fc12db492e5fc86659ef4181f3d7c0f3fa1

default: all
one: build clean

include ../mk/release-binary.mk

extract:
	install -m 0755 "$(CACHE)" stage/pgvector-filterbench
