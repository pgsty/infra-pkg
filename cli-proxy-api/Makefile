ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

PACKAGE=cli-proxy-api
VERSION=8.1.20
RELEASE=1PGSTY
REPONAME=router-for-me/CLIProxyAPI
ASSET=CLIProxyAPI_$(VERSION)_linux_$(if $(filter arm64,$(ARCH)),aarch64,amd64)_no-plugin.tar.gz
FILENAME=$(ASSET)
WEB_URL=https://github.com/$(REPONAME)/releases/download/v$(VERSION)/$(ASSET)
SHA256_amd64=198d6ac512a86673c600678f241ee3041d456f940eb3d28fff4e744a91124cb8
SHA256_arm64=603dd44e8e2233e51c22aee17684dbbaa2ac3d50f89d9e9cb0ac375f81663218

default: all
one: build clean

include ../mk/release-binary.mk

extract:
	tar -xzf "$(CACHE)" -C stage cli-proxy-api LICENSE README.md README_CN.md config.example.yaml
