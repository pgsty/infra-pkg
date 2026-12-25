# Use the Stable CLI feed. LICENSE and THIRD_PARTY_NOTICES come from the matching yetone/magpie source tag.
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

PACKAGE=magpie-cli
VERSION=0.1.6651
RELEASE=1PGSTY
REPONAME=yetone/magpie-releases
ASSET=magpie-cli-linux-$(ARCH)
FILENAME=$(PACKAGE)-$(VERSION)-linux-$(ARCH)
WEB_URL=https://usemagpie.ai/files/v$(VERSION)/$(ASSET)
SHA256_amd64=da8fc1364600723415c6103932a0abb78b5aa623b7eaeb55980e8a6ff193bd72
SHA256_arm64=165e80975793c26c7f0d07f725e2a6a823e79bbd033a10c3bb94656cebb39733

default: all
one: build clean

include ../mk/release-binary.mk

extract:
	install -m 0755 "$(CACHE)" stage/magpie
