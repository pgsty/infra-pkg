ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

PACKAGE=mcp-grafana
VERSION=2.10.0
RELEASE=1PGSTY
REPONAME=grafana/mcp-grafana
ASSET=mcp-grafana_Linux_$(if $(filter arm64,$(ARCH)),arm64,x86_64).tar.gz
FILENAME=$(PACKAGE)-$(VERSION)-linux-$(ARCH).tar.gz
WEB_URL=https://github.com/$(REPONAME)/releases/download/v$(VERSION)/$(ASSET)
SHA256_amd64=c9ff0e50fa5244639975259cb50ce4d68a5d716dba527f93306b3469aef88a9b
SHA256_arm64=dfeecd4224d9e294ff2b681bd5b5821d07349ef97efcfaa13772b20555aa5435

default: all
one: build clean

include ../mk/release-binary.mk

extract:
	tar -xzf "$(CACHE)" -C stage mcp-grafana LICENSE README.md
