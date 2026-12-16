# The OSS transport tag is transports/v<VERSION>. Maxim serves its Linux executables separately.
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

PACKAGE=bifrost-http
VERSION=2.9.1
RELEASE=1PGSTY
REPONAME=maximhq/bifrost
ASSET=$(PACKAGE)
FILENAME=$(PACKAGE)-$(VERSION)-linux-$(ARCH)
WEB_URL=https://downloads.getmaxim.ai/bifrost/v$(VERSION)/linux/$(ARCH)/$(ASSET)
SHA256_amd64=c9157307e0d7225c518d1934e775671507e37629918c3fc8fa461390a42b6962
SHA256_arm64=91817e068e9062ebc5ac36e6f6d8fa69716a0d8c54ac84aede12e7b40d8c0b10

default: all
one: build clean

include ../mk/release-binary.mk

extract:
	install -m 0755 "$(CACHE)" stage/bifrost-http
