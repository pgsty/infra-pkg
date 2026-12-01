# Preserve the official SOW native RPM/DEB packages.
ARCH ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
REPONAME=pgsty/sow
PACKAGE=sow
VERSION=0.9.0
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=sow_0.9.0-1PGSTY_amd64.deb
DEB_URL_amd64=https://github.com/pgsty/sow/releases/download/v0.9.0/sow_0.9.0-1PGSTY_amd64.deb
RPM_FILE_amd64=sow-0.9.0-1PGSTY.x86_64.rpm
RPM_URL_amd64=https://github.com/pgsty/sow/releases/download/v0.9.0/sow-0.9.0-1PGSTY.x86_64.rpm
DEB_FILE_arm64=sow_0.9.0-1PGSTY_arm64.deb
DEB_URL_arm64=https://github.com/pgsty/sow/releases/download/v0.9.0/sow_0.9.0-1PGSTY_arm64.deb
RPM_FILE_arm64=sow-0.9.0-1PGSTY.aarch64.rpm
RPM_URL_arm64=https://github.com/pgsty/sow/releases/download/v0.9.0/sow-0.9.0-1PGSTY.aarch64.rpm
SHA256_DEB_amd64=324de319cc18a57554295663718604664e217a9b456088b8661d985da38bc8a6
SHA256_RPM_amd64=d14739581e3bdbdd0717538d42c1fd45e3bc535e3e5c22b6aba9924115f53006
SHA256_DEB_arm64=e44285d96635aa98fc49920cbadbfe03a2f900ade4b9f68faa4a56bfe3583467
SHA256_RPM_arm64=0da15045da7480cc04221ec27f47bffa5f8312535604d4061a0ea9ef4b9407a8

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:
.PHONY: default all one get link download verify build verify-dist clean
