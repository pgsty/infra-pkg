#==============================================================#
# File      :   Makefile
# Desc      :   Download official KES DEB/RPM packages
# Path      :   kes/Makefile
#==============================================================#
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH  = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
PACKAGE=kes
VERSION=20261207070000.0.0
TAG=RELEASE.2026-12-07T07-00-00Z
RELEASE=1
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=kes_$(VERSION)_amd64.deb
DEB_FILE_arm64=kes_$(VERSION)_arm64.deb
RPM_FILE_amd64=kes-$(VERSION)-$(RELEASE).x86_64.rpm
RPM_FILE_arm64=kes-$(VERSION)-$(RELEASE).aarch64.rpm
DEB_URL_amd64=https://github.com/pgsty/kes/releases/download/$(TAG)/$(DEB_FILE_amd64)
DEB_URL_arm64=https://github.com/pgsty/kes/releases/download/$(TAG)/$(DEB_FILE_arm64)
RPM_URL_amd64=https://github.com/pgsty/kes/releases/download/$(TAG)/$(RPM_FILE_amd64)
RPM_URL_arm64=https://github.com/pgsty/kes/releases/download/$(TAG)/$(RPM_FILE_arm64)
SHA256_DEB_amd64=832f9257fb6b8978c8a44187d0d5539a9994bc1582b6affd34a7b4950d0d06e5
SHA256_DEB_arm64=58123cf40acaaa2c5149cf1bb23096cfb285f437fdcd3c0f7b92c89dd45deb9d
SHA256_RPM_amd64=c91ed3027b0ba781d88769c894b441206ee41ad24cd3e57a1d2915d88f90a359
SHA256_RPM_arm64=ec45d1bfc7e52c9bd87c9ef5bcc46525ea8b00811ad865ace5ea981c7f344a25

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:

.PHONY: default all one get link download verify build clean
