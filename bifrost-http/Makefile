# The OSS transport tag is transports/v<VERSION>. Maxim serves its Linux executables separately.
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

PACKAGE=bifrost-http
VERSION=2.9.2
RELEASE=1PGSTY
REPONAME=maximhq/bifrost
ASSET=$(PACKAGE)
FILENAME=$(PACKAGE)-$(VERSION)-linux-$(ARCH)
WEB_URL=https://downloads.getmaxim.ai/bifrost/v$(VERSION)/linux/$(ARCH)/$(ASSET)
SHA256_amd64=0ab36917e5d065dd2c202b8694bf8205e3ab4fa09a131ac4e8c237e3c1da95ce
SHA256_arm64=49ba4d377002b53c358dc25a69cc668af4451679c120a5c52704901f3395a559

default: all
one: build clean

include ../mk/release-binary.mk

extract:
	install -m 0755 "$(CACHE)" stage/bifrost-http
