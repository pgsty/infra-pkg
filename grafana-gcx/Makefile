ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

PACKAGE=grafana-gcx
VERSION=1.11.0
RELEASE=1PGSTY
REPONAME=grafana/gcx
ASSET=gcx_$(VERSION)_linux_$(ARCH).tar.gz
FILENAME=$(ASSET)
WEB_URL=https://github.com/$(REPONAME)/releases/download/v$(VERSION)/$(ASSET)
SHA256_amd64=f089aa5409685aa2de6492dd5b723e5a5e8f5dddf884bfe83595662cf5927781
SHA256_arm64=f4a4692225a9308f7270ec61c090f4dc7afbac7da4411299760613de50ed2df4

default: all
one: build clean

include ../mk/release-binary.mk

extract:
	tar -xzf "$(CACHE)" -C stage gcx LICENSE README.md
