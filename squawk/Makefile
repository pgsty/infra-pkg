ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

PACKAGE=squawk
VERSION=2.75.0
RELEASE=1PGSTY
REPONAME=sbdchd/squawk
ASSET=squawk-linux-musl-$(if $(filter arm64,$(ARCH)),arm64,x64)
FILENAME=$(PACKAGE)-$(VERSION)-linux-$(ARCH)
WEB_URL=https://github.com/$(REPONAME)/releases/download/v$(VERSION)/$(ASSET)
SHA256_amd64=52aca7f94616f2fee276d6815ed96d34f307e74227166a20ff3f7318d56369ca
SHA256_arm64=a41d3d0d4ef76ff2408e03723c90bdd2ee413f51f1103fc0ec2c1f59eee632c0

default: all
one: build clean

include ../mk/release-binary.mk

extract:
	install -m 0755 "$(CACHE)" stage/squawk
