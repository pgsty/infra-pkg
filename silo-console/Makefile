# Download the upstream SILO Console native DEB/RPM packages without repacking.
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH  = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
REPONAME=pgsty/silo-console
PACKAGE=silo-console
VERSION=2.8.5
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=silo-console_$(VERSION)_linux_amd64.deb
DEB_FILE_arm64=silo-console_$(VERSION)_linux_arm64.deb
RPM_FILE_amd64=silo-console_$(VERSION)_linux_amd64.rpm
RPM_FILE_arm64=silo-console_$(VERSION)_linux_arm64.rpm
DEB_URL_amd64=https://github.com/pgsty/silo-console/releases/download/v$(VERSION)/$(DEB_FILE_amd64)
DEB_URL_arm64=https://github.com/pgsty/silo-console/releases/download/v$(VERSION)/$(DEB_FILE_arm64)
RPM_URL_amd64=https://github.com/pgsty/silo-console/releases/download/v$(VERSION)/$(RPM_FILE_amd64)
RPM_URL_arm64=https://github.com/pgsty/silo-console/releases/download/v$(VERSION)/$(RPM_FILE_arm64)
SHA256_DEB_amd64=1f9dc517c7a12f2a7d8f6ca8232e405b7bba691bea853b5bf3890ba02bb08680
SHA256_DEB_arm64=02db2456e3011908759704a2c7df7b40e79e64ad38683ce791043dc00c0dc4ea
SHA256_RPM_amd64=3dcd601bf6373def5e52256db60feca3830de1ec1f5f2d6d884e7d1a6e9aab1c
SHA256_RPM_arm64=1d086490cf44478417e51ff7bd7baaa6d289427379fe686a3d2a52a2951d9edb

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:

.PHONY: default all one get link download verify build clean
