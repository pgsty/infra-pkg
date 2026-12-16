#==============================================================#
# File      :   Makefile
# Desc      :   Download official Silo DEB/RPM packages
# Path      :   silo/Makefile
#==============================================================#
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH  = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

# Release ID 483920630. Public assets verified after publication.
# The release tag resolves to commit 863e1f307ed264f79dbb4a54f49e31d99c9c9e2e.
VENDOR_DIRECT=1
PACKAGE=silo
VERSION=20261216000000.0.0
TAG=RELEASE.2026-12-16T00-00-00Z
RELEASE=1PGSTY
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=silo_$(VERSION)-$(RELEASE)_amd64.deb
DEB_FILE_arm64=silo_$(VERSION)-$(RELEASE)_arm64.deb
RPM_FILE_amd64=silo-$(VERSION)-$(RELEASE).x86_64.rpm
RPM_FILE_arm64=silo-$(VERSION)-$(RELEASE).aarch64.rpm
DEB_URL_amd64=https://github.com/pgsty/silo/releases/download/$(TAG)/$(DEB_FILE_amd64)
DEB_URL_arm64=https://github.com/pgsty/silo/releases/download/$(TAG)/$(DEB_FILE_arm64)
RPM_URL_amd64=https://github.com/pgsty/silo/releases/download/$(TAG)/$(RPM_FILE_amd64)
RPM_URL_arm64=https://github.com/pgsty/silo/releases/download/$(TAG)/$(RPM_FILE_arm64)
SHA256_DEB_amd64=6a2454ed0c9b58fba15aac8967d56c140aafaa81f05c4a9dcd2fb2f4e49b8b40
SHA256_DEB_arm64=69e185092aa24d9f6aa23be0932a3c3c4c45a3a226bdbb00a1398cfc808ea788
SHA256_RPM_amd64=d0a4130b8ab5cd5dfaf854e648d1a0b6fe26e58b05578974fc26ece0e0dc3dce
SHA256_RPM_arm64=ef2792eb0b15f92e173749448bd23c647354836d3786cbc8a5e68bbc4998d12b

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:

.PHONY: default all one get link download verify build clean
