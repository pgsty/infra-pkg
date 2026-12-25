ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

PACKAGE=sub2api
VERSION=0.2.32
RELEASE=1PGSTY
REPONAME=Wei-Shaw/sub2api
ASSET=sub2api_$(VERSION)_linux_$(ARCH).tar.gz
FILENAME=$(ASSET)
WEB_URL=https://github.com/$(REPONAME)/releases/download/v$(VERSION)/$(ASSET)
SHA256_amd64=1b27bf4ace5b41ac80152f5a6e87ca55a176ca7f76c4e83ddbb27016659ceb5d
SHA256_arm64=34ba642c7490214ad1af63e429ce73c814f1a5db7a6b99e7680487fd2b5af381

default: all
one: build clean

include ../mk/release-binary.mk

extract:
	tar -xzf "$(CACHE)" -C stage sub2api LICENSE README.md README_CN.md deploy/config.example.yaml deploy/codex-instructions.md.tmpl
