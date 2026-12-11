ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

PACKAGE=grafana-gcx
VERSION=1.10.0
RELEASE=1PGSTY
REPONAME=grafana/gcx
ASSET=gcx_$(VERSION)_linux_$(ARCH).tar.gz
FILENAME=$(ASSET)
WEB_URL=https://github.com/$(REPONAME)/releases/download/v$(VERSION)/$(ASSET)
SHA256_amd64=6d2732e6577a12b24bddb4509365dd67039a2a767e5c5e50eb4e915e4ad193da
SHA256_arm64=7c17100897bfea9996305f71a5bcf50eace6a7b9fb3ef900b102dc4defb1e7f3

default: all
one: build clean

include ../mk/release-binary.mk

extract:
	tar -xzf "$(CACHE)" -C stage gcx LICENSE README.md
