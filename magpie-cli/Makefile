# Use the Stable CLI feed. LICENSE and THIRD_PARTY_NOTICES come from the matching yetone/magpie source tag.
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

PACKAGE=magpie-cli
VERSION=0.1.6157
RELEASE=1PGSTY
REPONAME=yetone/magpie-releases
ASSET=magpie-cli-linux-$(ARCH)
FILENAME=$(PACKAGE)-$(VERSION)-linux-$(ARCH)
WEB_URL=https://usemagpie.ai/files/v$(VERSION)/$(ASSET)
SHA256_amd64=9beabe648de5d743bec4f95572afd15fcebd7c68e34e2c0d6cd69a860fa02e11
SHA256_arm64=89e34622d9e3d78cad680cf4bd35da881621b9e2d3c12e72908a155d3e4e56c3

default: all
one: build clean

include ../mk/release-binary.mk

extract:
	install -m 0755 "$(CACHE)" stage/magpie
