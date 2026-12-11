# Use the Stable CLI feed. LICENSE and THIRD_PARTY_NOTICES come from the matching yetone/magpie source tag.
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

PACKAGE=magpie-cli
VERSION=0.1.5560
RELEASE=1PGSTY
REPONAME=yetone/magpie-releases
ASSET=magpie-cli-linux-$(ARCH)
FILENAME=$(PACKAGE)-$(VERSION)-linux-$(ARCH)
WEB_URL=https://usemagpie.ai/files/v$(VERSION)/$(ASSET)
SHA256_amd64=125ffb8bdc33ec75baceedd240d5e82dd6d2afc387b89558be193562772d825e
SHA256_arm64=aa5147f6bff278c24d1c3211005553a85b108152683e8c948777b5d8af031193

default: all
one: build clean

include ../mk/release-binary.mk

extract:
	install -m 0755 "$(CACHE)" stage/magpie
