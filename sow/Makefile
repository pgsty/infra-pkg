# Preserve the official SOW native RPM/DEB packages.
ARCH ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
REPONAME=pgsty/sow
PACKAGE=sow
VERSION=0.9.1
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=sow_0.9.1-1PGSTY_amd64.deb
DEB_URL_amd64=https://github.com/pgsty/sow/releases/download/v0.9.1/sow_0.9.1-1PGSTY_amd64.deb
RPM_FILE_amd64=sow-0.9.1-1PGSTY.x86_64.rpm
RPM_URL_amd64=https://github.com/pgsty/sow/releases/download/v0.9.1/sow-0.9.1-1PGSTY.x86_64.rpm
DEB_FILE_arm64=sow_0.9.1-1PGSTY_arm64.deb
DEB_URL_arm64=https://github.com/pgsty/sow/releases/download/v0.9.1/sow_0.9.1-1PGSTY_arm64.deb
RPM_FILE_arm64=sow-0.9.1-1PGSTY.aarch64.rpm
RPM_URL_arm64=https://github.com/pgsty/sow/releases/download/v0.9.1/sow-0.9.1-1PGSTY.aarch64.rpm
SHA256_DEB_amd64=a6e49e5badc438eea68c8f7f966b8c5317d75c3106fa588f0f9947a0677d6820
SHA256_RPM_amd64=322e9672499d472fd0d5d9865adcbf853a2b1d58212dac639ad14adac4bdc1f4
SHA256_DEB_arm64=ac22eb7fdc288701ea057b9fb1bea98ad47a57e63c948bbbb54070eb0eb0831c
SHA256_RPM_arm64=f13ce2633418dce82136e486dbd763b70f331f7c96eee6055734d0d3847c6476

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:
.PHONY: default all one get link download verify build verify-dist clean
