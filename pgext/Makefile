# Preserve the official PGEXT native RPM/DEB packages.
ARCH ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
REPONAME=pgsty/pgext
PACKAGE=pgext
VERSION=1.9.0
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=pgext_1.9.0-1PGSTY_amd64.deb
DEB_URL_amd64=https://github.com/pgsty/pgext/releases/download/v1.9.0/pgext_1.9.0-1PGSTY_amd64.deb
RPM_FILE_amd64=pgext-1.9.0-1PGSTY.x86_64.rpm
RPM_URL_amd64=https://github.com/pgsty/pgext/releases/download/v1.9.0/pgext-1.9.0-1PGSTY.x86_64.rpm
DEB_FILE_arm64=pgext_1.9.0-1PGSTY_arm64.deb
DEB_URL_arm64=https://github.com/pgsty/pgext/releases/download/v1.9.0/pgext_1.9.0-1PGSTY_arm64.deb
RPM_FILE_arm64=pgext-1.9.0-1PGSTY.aarch64.rpm
RPM_URL_arm64=https://github.com/pgsty/pgext/releases/download/v1.9.0/pgext-1.9.0-1PGSTY.aarch64.rpm
SHA256_DEB_amd64=da5a84ae8ce3a60ba507009fda4e9c1a7c197e10a7fff98fb80dcfe61205cb1b
SHA256_RPM_amd64=32e00b46281efe20474f7f248de61c259b1c40ac50f6212f0419616189257cd6
SHA256_DEB_arm64=52e96790e4f5df6856e3c12904ed438e2b390b7081924b9c660d74a6d1daeb88
SHA256_RPM_arm64=e2c0cf09be3347c95bb156fc851a4260c9ecb0f05facd3fb577f69cdd583440b

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:
.PHONY: default all one get link download verify build verify-dist clean
