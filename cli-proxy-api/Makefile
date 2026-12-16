ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

PACKAGE=cli-proxy-api
VERSION=8.1.27
RELEASE=1PGSTY
REPONAME=router-for-me/CLIProxyAPI
ASSET=CLIProxyAPI_$(VERSION)_linux_$(if $(filter arm64,$(ARCH)),aarch64,amd64)_no-plugin.tar.gz
FILENAME=$(ASSET)
WEB_URL=https://github.com/$(REPONAME)/releases/download/v$(VERSION)/$(ASSET)
SHA256_amd64=6c2cce0d0441e1f0888478b9c57df71f991d83c872086fee6435fa81ab447c4f
SHA256_arm64=345c00608429f5c570aad05b2051c5c91e41f3e5dfcec8c0961d5e320eca9c2a

default: all
one: build clean

include ../mk/release-binary.mk

extract:
	tar -xzf "$(CACHE)" -C stage cli-proxy-api LICENSE README.md README_CN.md config.example.yaml
