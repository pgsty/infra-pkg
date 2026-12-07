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
VERSION=20261207070000.0.0
TAG=RELEASE.2026-12-07T07-00-00Z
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
SHA256_DEB_amd64=933292d1e155c453ee2fb5ff1e91624f3b1af8182196cf0ed8b2019beaf3754a
SHA256_DEB_arm64=1ac25268e7c69b6d0bbe9f17fcf4e880143090e285224f088fa18cfe39b23304
SHA256_RPM_amd64=8ef94f30909f88dcbe9e13e2340c4916781a7eea4fb1e6f2acc8d835c6b8be0e
SHA256_RPM_arm64=647a790049241e2db671b64289922ecc245bd91e5234f0e96112edc9ff3f7266

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:

.PHONY: default all one get link download verify build clean
