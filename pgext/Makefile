# Preserve the official PGEXT native RPM/DEB packages.
ARCH ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
REPONAME=pgsty/pgext
PACKAGE=pgext
VERSION=1.11.2
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=pgext_1.11.2-1PGSTY_amd64.deb
DEB_URL_amd64=https://github.com/pgsty/pgext/releases/download/v1.11.2/pgext_1.11.2-1PGSTY_amd64.deb
RPM_FILE_amd64=pgext-1.11.2-1PGSTY.x86_64.rpm
RPM_URL_amd64=https://github.com/pgsty/pgext/releases/download/v1.11.2/pgext-1.11.2-1PGSTY.x86_64.rpm
DEB_FILE_arm64=pgext_1.11.2-1PGSTY_arm64.deb
DEB_URL_arm64=https://github.com/pgsty/pgext/releases/download/v1.11.2/pgext_1.11.2-1PGSTY_arm64.deb
RPM_FILE_arm64=pgext-1.11.2-1PGSTY.aarch64.rpm
RPM_URL_arm64=https://github.com/pgsty/pgext/releases/download/v1.11.2/pgext-1.11.2-1PGSTY.aarch64.rpm
SHA256_DEB_amd64=d0306b9d75460d37b057beef5ae684d39d1e6bdc2a1687e93ad22b4d3e199785
SHA256_RPM_amd64=9707727ad09abb7ce090524ec2a95c5080457a2f4793152a301ffc322715b20e
SHA256_DEB_arm64=3952063fd9f759ccead88bb06a257e25ddde369ff8decfebf28bcb79f1b5a162
SHA256_RPM_arm64=4fa44f752d1e625420cb0d3e227e0f8176f38e73db90d3df390bf18097b0755a

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:
.PHONY: default all one get link download verify build verify-dist clean
