ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

PACKAGE=sub2api
VERSION=0.2.28
RELEASE=1PGSTY
REPONAME=Wei-Shaw/sub2api
ASSET=sub2api_$(VERSION)_linux_$(ARCH).tar.gz
FILENAME=$(ASSET)
WEB_URL=https://github.com/$(REPONAME)/releases/download/v$(VERSION)/$(ASSET)
SHA256_amd64=f6c603fcc6b4f98db85105cf2479ffacb36629d361eb1c27f1d758b58c31b75d
SHA256_arm64=7ba1d401b5457b7c7f078d412afb82ec7f7c5ca3361396c7b99262e1b43d1c5b

default: all
one: build clean

include ../mk/release-binary.mk

extract:
	tar -xzf "$(CACHE)" -C stage sub2api LICENSE README.md README_CN.md deploy/config.example.yaml deploy/codex-instructions.md.tmpl
