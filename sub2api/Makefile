ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

PACKAGE=sub2api
VERSION=0.2.29
RELEASE=1PGSTY
REPONAME=Wei-Shaw/sub2api
ASSET=sub2api_$(VERSION)_linux_$(ARCH).tar.gz
FILENAME=$(ASSET)
WEB_URL=https://github.com/$(REPONAME)/releases/download/v$(VERSION)/$(ASSET)
SHA256_amd64=7237bc4c71e098a80223cf14b60abdb4c19cd35461633eb34ab51883d5590d58
SHA256_arm64=1dcefb3b53dfd4a2574c0b4ed7ea0edb9b22c62acb5f37be77b8be9c0f8fad80

default: all
one: build clean

include ../mk/release-binary.mk

extract:
	tar -xzf "$(CACHE)" -C stage sub2api LICENSE README.md README_CN.md deploy/config.example.yaml deploy/codex-instructions.md.tmpl
