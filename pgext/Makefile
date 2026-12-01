# Preserve the official PGEXT native RPM/DEB packages.
ARCH ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
REPONAME=pgsty/pgext
PACKAGE=pgext
VERSION=1.8.0
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=pgext_1.8.0-1PGSTY_amd64.deb
DEB_URL_amd64=https://github.com/pgsty/pgext/releases/download/v1.8.0/pgext_1.8.0-1PGSTY_amd64.deb
RPM_FILE_amd64=pgext-1.8.0-1PGSTY.x86_64.rpm
RPM_URL_amd64=https://github.com/pgsty/pgext/releases/download/v1.8.0/pgext-1.8.0-1PGSTY.x86_64.rpm
DEB_FILE_arm64=pgext_1.8.0-1PGSTY_arm64.deb
DEB_URL_arm64=https://github.com/pgsty/pgext/releases/download/v1.8.0/pgext_1.8.0-1PGSTY_arm64.deb
RPM_FILE_arm64=pgext-1.8.0-1PGSTY.aarch64.rpm
RPM_URL_arm64=https://github.com/pgsty/pgext/releases/download/v1.8.0/pgext-1.8.0-1PGSTY.aarch64.rpm
SHA256_DEB_amd64=a683cc649879ae4e43c74728fa36155a4acace2ff2617d314b4aa5e950b1d0be
SHA256_RPM_amd64=8496855c65ad20ebab570e2c7486fa00c9089ecea41647dd8be5ea1684762efe
SHA256_DEB_arm64=33a8ca0d615579ebb38daaff094fe18ad92e894234c44801a8053d149cea17c2
SHA256_RPM_arm64=6307eceafdb23f005fe43d688e8246b84442d9e9d2e5974f4bfa3e94f104fb8a

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:
.PHONY: default all one get link download verify build verify-dist clean
