# The signed upstream repositories ship the verification and installation CLI.
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
PACKAGE=packslip
VERSION=1.12.1
REPONAME=jdx/packslip
PROXY ?= http://127.0.0.1:8888

RPM_FILE_amd64=packslip-1.12.1-1.x86_64.rpm
RPM_URL_amd64=https://packslip.dev/rpm/x86_64/packages/packslip-7f084d0645ec081c29a1d02952366b20309e2af783de44f35482a02706859b79.rpm
SHA256_RPM_amd64=7f084d0645ec081c29a1d02952366b20309e2af783de44f35482a02706859b79

DEB_FILE_amd64=packslip_1.12.1-1_amd64.deb
DEB_URL_amd64=https://packslip.dev/apt/pool/main/packslip-fb57611d2d3f09cc1aeb9b3287918d784a24ed45fea8b9d4a56ecb285ab76e65_amd64.deb
SHA256_DEB_amd64=fb57611d2d3f09cc1aeb9b3287918d784a24ed45fea8b9d4a56ecb285ab76e65

RPM_FILE_arm64=packslip-1.12.1-1.aarch64.rpm
RPM_URL_arm64=https://packslip.dev/rpm/aarch64/packages/packslip-0cd3aea7a49facfdb4f57a43b3956a59de0c864f98bc8129d12207f333cb7286.rpm
SHA256_RPM_arm64=0cd3aea7a49facfdb4f57a43b3956a59de0c864f98bc8129d12207f333cb7286

DEB_FILE_arm64=packslip_1.12.1-1_arm64.deb
DEB_URL_arm64=https://packslip.dev/apt/pool/main/packslip-2a3202d0f0765b890ec58bf62e8b2742cd6ee739e638ff5b7c2315302640a4f5_arm64.deb
SHA256_DEB_arm64=2a3202d0f0765b890ec58bf62e8b2742cd6ee739e638ff5b7c2315302640a4f5

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:
.PHONY: default all one
