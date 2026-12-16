#==============================================================#
# File      :   Makefile
# Desc      :   Download official mcli DEB/RPM packages
# Path      :   mcli/Makefile
#==============================================================#
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH  = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
PACKAGE=mcli
VERSION=20261216000000.0.0
TAG=RELEASE.2026-12-16T00-00-00Z
RELEASE=1
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=mcli_$(VERSION)_amd64.deb
DEB_FILE_arm64=mcli_$(VERSION)_arm64.deb
RPM_FILE_amd64=mcli-$(VERSION)-$(RELEASE).x86_64.rpm
RPM_FILE_arm64=mcli-$(VERSION)-$(RELEASE).aarch64.rpm
DEB_URL_amd64=https://github.com/pgsty/mc/releases/download/$(TAG)/$(DEB_FILE_amd64)
DEB_URL_arm64=https://github.com/pgsty/mc/releases/download/$(TAG)/$(DEB_FILE_arm64)
RPM_URL_amd64=https://github.com/pgsty/mc/releases/download/$(TAG)/$(RPM_FILE_amd64)
RPM_URL_arm64=https://github.com/pgsty/mc/releases/download/$(TAG)/$(RPM_FILE_arm64)
SHA256_DEB_amd64=b40806391791f8f551deb75702180f2db2a39a93ef43fbe1982cd19c2eb61942
SHA256_DEB_arm64=3971abfb2277ef6963657ff5661006604b398675e5ca04e03da80a3dfad4633d
SHA256_RPM_amd64=f3187e33b7ca963790b48e3889be58c5b019064b58273d40359b11782dc0bfb7
SHA256_RPM_arm64=d26d5f1a2e667003df57318665fc6d4faa5fe3b5419ca17b36c175f281c5725c

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:

.PHONY: default all one get link download verify build clean
