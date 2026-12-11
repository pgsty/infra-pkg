ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

PACKAGE=obi
VERSION=1.0.1
RELEASE=1PGSTY
REPONAME=open-telemetry/opentelemetry-ebpf-instrumentation
ASSET=obi-v$(VERSION)-linux-$(ARCH).tar.gz
FILENAME=$(ASSET)
WEB_URL=https://github.com/$(REPONAME)/releases/download/v$(VERSION)/$(ASSET)
SHA256_amd64=4c2fdc99a876106b25820d710da4729b6143656f22590c3874cf38ecb16a6715
SHA256_arm64=caa4553aaaa2308ece0d3bdecbf2ba85cdd1a940f68ecd757f7c29f09afd0d87

default: all
one: build clean

include ../mk/release-binary.mk

extract:
	tar -xzf "$(CACHE)" -C stage obi LICENSE NOTICE NOTICES
