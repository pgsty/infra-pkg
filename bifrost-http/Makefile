# The OSS transport tag is transports/v<VERSION>. Maxim serves its Linux executables separately.
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

PACKAGE=bifrost-http
VERSION=2.9.0
RELEASE=1PGSTY
REPONAME=maximhq/bifrost
ASSET=$(PACKAGE)
FILENAME=$(PACKAGE)-$(VERSION)-linux-$(ARCH)
WEB_URL=https://downloads.getmaxim.ai/bifrost/v$(VERSION)/linux/$(ARCH)/$(ASSET)
SHA256_amd64=9fe286f31069fb990d6ea96919cda0bf42fd8885174d1e8da003c79133e4a7b7
SHA256_arm64=460846bdc6eee48cddc324fbf747576c9327fb00a64ff8bc9bf80cd675947fc0

default: all
one: build clean

include ../mk/release-binary.mk

extract:
	install -m 0755 "$(CACHE)" stage/bifrost-http
