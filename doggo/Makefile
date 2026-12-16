ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

PACKAGE=doggo
VERSION=1.5.0
RELEASE=1PGSTY
REPONAME=mr-karan/doggo
ASSET=doggo-linux-$(RARCH).tar.gz
FILENAME=$(PACKAGE)-$(VERSION)-linux-$(ARCH).tar.gz
WEB_URL=https://github.com/$(REPONAME)/releases/download/v$(VERSION)/$(ASSET)
SHA256_amd64=61e05402b9f00b7e9a655f2c2f78b82a9c5d1465c0080e38998110dc75b07614
SHA256_arm64=d89c906ae017c1eb43da800883c366334ab84c360244cbb76d2d2b3483324891

default: all
one: build clean

include ../mk/release-binary.mk

extract:
	tar -xzf "$(CACHE)" -C stage doggo LICENSE README.md
