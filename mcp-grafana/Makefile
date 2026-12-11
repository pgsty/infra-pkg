ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

PACKAGE=mcp-grafana
VERSION=2.7.0
RELEASE=1PGSTY
REPONAME=grafana/mcp-grafana
ASSET=mcp-grafana_Linux_$(if $(filter arm64,$(ARCH)),arm64,x86_64).tar.gz
FILENAME=$(PACKAGE)-$(VERSION)-linux-$(ARCH).tar.gz
WEB_URL=https://github.com/$(REPONAME)/releases/download/v$(VERSION)/$(ASSET)
SHA256_amd64=7effe16905cfae78590bea387109fe26cfc0a1d03e79ad2dd260f8b1f0ab9025
SHA256_arm64=2a5032d79419fd6fd5d84a3ebd3c83400ebc6da6dd5d0ba95ca060b0f22b67b4

default: all
one: build clean

include ../mk/release-binary.mk

extract:
	tar -xzf "$(CACHE)" -C stage mcp-grafana LICENSE README.md
