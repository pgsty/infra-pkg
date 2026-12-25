ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

PACKAGE=cli-proxy-api
VERSION=8.1.37
RELEASE=1PGSTY
REPONAME=router-for-me/CLIProxyAPI
ASSET=CLIProxyAPI_$(VERSION)_linux_$(if $(filter arm64,$(ARCH)),aarch64,amd64)_no-plugin.tar.gz
FILENAME=$(ASSET)
WEB_URL=https://github.com/$(REPONAME)/releases/download/v$(VERSION)/$(ASSET)
SHA256_amd64=10073e56f0b3daf96fb91ebdd8ff441958c58a885e0700606eb1ded12b4a4c8a
SHA256_arm64=1fb18f0228e9b2f151e21e3e1b07277a6f1577a819d084fb258e816575fbe4b8

default: all
one: build clean

include ../mk/release-binary.mk

extract:
	tar -xzf "$(CACHE)" -C stage cli-proxy-api LICENSE README.md README_CN.md config.example.yaml
