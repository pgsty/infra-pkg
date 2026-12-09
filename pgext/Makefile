# Preserve the official PGEXT native RPM/DEB packages.
ARCH ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
REPONAME=pgsty/pgext
PACKAGE=pgext
VERSION=1.9.2
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=pgext_1.9.2-1PGSTY_amd64.deb
DEB_URL_amd64=https://github.com/pgsty/pgext/releases/download/v1.9.2/pgext_1.9.2-1PGSTY_amd64.deb
RPM_FILE_amd64=pgext-1.9.2-1PGSTY.x86_64.rpm
RPM_URL_amd64=https://github.com/pgsty/pgext/releases/download/v1.9.2/pgext-1.9.2-1PGSTY.x86_64.rpm
DEB_FILE_arm64=pgext_1.9.2-1PGSTY_arm64.deb
DEB_URL_arm64=https://github.com/pgsty/pgext/releases/download/v1.9.2/pgext_1.9.2-1PGSTY_arm64.deb
RPM_FILE_arm64=pgext-1.9.2-1PGSTY.aarch64.rpm
RPM_URL_arm64=https://github.com/pgsty/pgext/releases/download/v1.9.2/pgext-1.9.2-1PGSTY.aarch64.rpm
SHA256_DEB_amd64=43a4e078a07acb0fe99bc486c6ca4823a053576a2c8fadc9feababa14ba86446
SHA256_RPM_amd64=a800e076de784b06b2f7f292137c0c9feba97444f355dd210313292d69d90463
SHA256_DEB_arm64=858a562a0635dcdbbdf544153a654ca7578f287cebed59c402073859b8fe3d90
SHA256_RPM_arm64=7df7ada78d221ea4f43d65fa3c6318c77c86263cbdeb14c99293998434261d58

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:
.PHONY: default all one get link download verify build verify-dist clean
