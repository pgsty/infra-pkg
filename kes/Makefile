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
VERSION=20261216000000.0.0
TAG=RELEASE.2026-12-16T00-00-00Z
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
SHA256_DEB_amd64=de218f0289f0fec44fa14dcc7a66f151406ec2601891429687faccca9f8b21c8
SHA256_DEB_arm64=1cbe259892f82559002ea3fd18b89dc476833788c66baebd332b68ddedd2ff6d
SHA256_RPM_amd64=68ca17c93baa2f6cba65e9bc060681f15260ab0ca65333cd6e78de95bac1a71d
SHA256_RPM_arm64=6936655bad642d0ac29aeeacec6d686d8765028b35b564df359ce52ec3fad529

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:

.PHONY: default all one get link download verify build clean
