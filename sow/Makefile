# Preserve the official SOW native RPM/DEB packages.
ARCH ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
REPONAME=pgsty/sow
PACKAGE=sow
VERSION=0.10.0
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=sow_0.10.0-1PGSTY_amd64.deb
DEB_URL_amd64=https://github.com/pgsty/sow/releases/download/v0.10.0/sow_0.10.0-1PGSTY_amd64.deb
RPM_FILE_amd64=sow-0.10.0-1PGSTY.x86_64.rpm
RPM_URL_amd64=https://github.com/pgsty/sow/releases/download/v0.10.0/sow-0.10.0-1PGSTY.x86_64.rpm
DEB_FILE_arm64=sow_0.10.0-1PGSTY_arm64.deb
DEB_URL_arm64=https://github.com/pgsty/sow/releases/download/v0.10.0/sow_0.10.0-1PGSTY_arm64.deb
RPM_FILE_arm64=sow-0.10.0-1PGSTY.aarch64.rpm
RPM_URL_arm64=https://github.com/pgsty/sow/releases/download/v0.10.0/sow-0.10.0-1PGSTY.aarch64.rpm
SHA256_DEB_amd64=4d4a8352e8ccc463f26f8a4a0000d706d5c8571d1f375d042059dd205b4100db
SHA256_RPM_amd64=f105ffe9f0684a7b7df73c549dd70145186a160926db0d7652cc0e62c19e7ca9
SHA256_DEB_arm64=6cb3863155e0265278bd189dc9b5d6e5a662a409a040e3bb59b2387af70ed2d0
SHA256_RPM_arm64=78c9746e6a371d53cd66d8ebdc86b050507469450cb1e4558081724947e862ed

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:
.PHONY: default all one get link download verify build verify-dist clean
