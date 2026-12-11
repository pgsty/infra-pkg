ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

PACKAGE=sccache
VERSION=0.21.0
RELEASE=1PGSTY
REPONAME=mozilla/sccache
ASSET=sccache-v$(VERSION)-$(RARCH)-unknown-linux-musl.tar.gz
FILENAME=$(ASSET)
WEB_URL=https://github.com/$(REPONAME)/releases/download/v$(VERSION)/$(ASSET)
SHA256_amd64=178e37c0b0d48f8f95f72b6ea9e1f2c1327be93822dc98de36d25c851dc65c80
SHA256_arm64=3665b29aa28a6bf40eb13cbc559a0597822d3cf6c868015de1dacd8372266918

default: all
one: build clean

include ../mk/release-binary.mk

extract:
	tar -xzf "$(CACHE)" -C stage --strip-components=1
