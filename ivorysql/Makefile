# Preserve upstream ivorysql native packages without repacking.
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH  = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
REPONAME=IvorySQL/IvorySQL
PACKAGE=ivorysql
VERSION=6.0
PROXY ?= http://127.0.0.1:8888

RPM_FILE_arm64=IvorySQL-6.0-2269591-20261203.aarch64.rpm
RPM_URL_arm64=https://github.com/IvorySQL/IvorySQL/releases/download/IvorySQL_6.0/IvorySQL-6.0-2269591-20261203.aarch64.rpm
SHA256_RPM_arm64=779451f55ae6c3575c8f007d21ba600acb9b1f711ce483a38846d3c19d31dc05
DEB_FILE_amd64=IvorySQL-6.0-2269591-20261203.amd64.deb
DEB_URL_amd64=https://github.com/IvorySQL/IvorySQL/releases/download/IvorySQL_6.0/IvorySQL-6.0-2269591-20261203.amd64.deb
SHA256_DEB_amd64=ec45bdcedea356c4b80426bac1e439f263107bd88751ea39f4c04cbb64d962f9
DEB_FILE_arm64=IvorySQL-6.0-2269591-20261203.arm64.deb
DEB_URL_arm64=https://github.com/IvorySQL/IvorySQL/releases/download/IvorySQL_6.0/IvorySQL-6.0-2269591-20261203.arm64.deb
SHA256_DEB_arm64=45153b29f1046617f6e51403936eb24c4682776b601127e5aa0d3caa2fb3ad5d
RPM_FILE_amd64=IvorySQL-6.0-2269591-20261203.x86_64.rpm
RPM_URL_amd64=https://github.com/IvorySQL/IvorySQL/releases/download/IvorySQL_6.0/IvorySQL-6.0-2269591-20261203.x86_64.rpm
SHA256_RPM_amd64=897dd60497855fd0459ad7ab1d340d2ea928c4657307706c7e0416a4e47b6576

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:
.PHONY: default all one get link download verify build verify-dist clean
