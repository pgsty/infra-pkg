# Download the upstream SILO Console native DEB/RPM packages without repacking.
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH  = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
REPONAME=pgsty/silo-console
PACKAGE=silo-console
VERSION=2.8.2
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=silo-console_$(VERSION)_linux_amd64.deb
DEB_FILE_arm64=silo-console_$(VERSION)_linux_arm64.deb
RPM_FILE_amd64=silo-console_$(VERSION)_linux_amd64.rpm
RPM_FILE_arm64=silo-console_$(VERSION)_linux_arm64.rpm
DEB_URL_amd64=https://github.com/pgsty/silo-console/releases/download/v$(VERSION)/$(DEB_FILE_amd64)
DEB_URL_arm64=https://github.com/pgsty/silo-console/releases/download/v$(VERSION)/$(DEB_FILE_arm64)
RPM_URL_amd64=https://github.com/pgsty/silo-console/releases/download/v$(VERSION)/$(RPM_FILE_amd64)
RPM_URL_arm64=https://github.com/pgsty/silo-console/releases/download/v$(VERSION)/$(RPM_FILE_arm64)
SHA256_DEB_amd64=8a3e6dd08dc88b8122a0f3d19909e7e591929c8e2eb49de21352401ae55ee391
SHA256_DEB_arm64=0682e9c9b9bf5dd44648dfc26ce545ffd25ee5ac0d58a8aff1e55cd957f8fcbe
SHA256_RPM_amd64=ff1219f0185460c9646e46d3648ede15a85f1580c954a9ac808c96d52f10e31a
SHA256_RPM_arm64=0f91aa9b2ee87d24cede1f0bbda109d21f996c5d42dbcc441b843c5c161e9aab

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:

.PHONY: default all one get link download verify build clean
