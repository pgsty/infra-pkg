#==============================================================#
# File      :   Makefile
# Desc      :   Download official Silo DEB/RPM packages
# Path      :   silo/Makefile
#==============================================================#
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH  = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

# Release ID 471677712; public assets verified after formal release publication.
# The release tag and both binaries resolve to commit ce33110a0f5b7a16a162846ade0e1b07117266c8.
VENDOR_DIRECT=1
PACKAGE=silo
VERSION=20261207070000.0.0
TAG=RELEASE.2026-12-07T07-00-00Z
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
SHA256_DEB_amd64=540df2991b3471e8950570d375ca9f8053b42d8a0fb361de0c314df9b2701d7a
SHA256_DEB_arm64=9a94bdba1d48ecb906f59fafad9e02f5fa1fa0f601cd222a94703c36b99dcf51
SHA256_RPM_amd64=203dddf4210a20634e622aa5226e3ee357818eee8b120c1fbd6b84240fbab049
SHA256_RPM_arm64=7bbe2fc0574acfb8c473421c46828f2979cc60ba4154d16286b015c74592240d

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:

.PHONY: default all one get link download verify build clean
