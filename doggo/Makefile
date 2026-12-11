ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

PACKAGE=doggo
VERSION=1.4.2
RELEASE=1PGSTY
REPONAME=mr-karan/doggo
ASSET=doggo-linux-$(RARCH).tar.gz
FILENAME=$(PACKAGE)-$(VERSION)-linux-$(ARCH).tar.gz
WEB_URL=https://github.com/$(REPONAME)/releases/download/v$(VERSION)/$(ASSET)
SHA256_amd64=634d88c92e1e98a8e5f6bc9758ca39a797f4237e4c542156e48c441be702742c
SHA256_arm64=87f876e7c7f78282b4ceb5cfef119a82f9bfa54ef7e6ab916e5a6edb5f1cb878

default: all
one: build clean

include ../mk/release-binary.mk

extract:
	tar -xzf "$(CACHE)" -C stage doggo LICENSE README.md
