# Preserve the official PGEXT native RPM/DEB packages.
ARCH ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
REPONAME=pgsty/pgext
PACKAGE=pgext
VERSION=1.9.1
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=pgext_1.9.1-1PGSTY_amd64.deb
DEB_URL_amd64=https://github.com/pgsty/pgext/releases/download/v1.9.1/pgext_1.9.1-1PGSTY_amd64.deb
RPM_FILE_amd64=pgext-1.9.1-1PGSTY.x86_64.rpm
RPM_URL_amd64=https://github.com/pgsty/pgext/releases/download/v1.9.1/pgext-1.9.1-1PGSTY.x86_64.rpm
DEB_FILE_arm64=pgext_1.9.1-1PGSTY_arm64.deb
DEB_URL_arm64=https://github.com/pgsty/pgext/releases/download/v1.9.1/pgext_1.9.1-1PGSTY_arm64.deb
RPM_FILE_arm64=pgext-1.9.1-1PGSTY.aarch64.rpm
RPM_URL_arm64=https://github.com/pgsty/pgext/releases/download/v1.9.1/pgext-1.9.1-1PGSTY.aarch64.rpm
SHA256_DEB_amd64=7f18ac65e6423b0492a770fbf59aa2662cb006cb41d7a87931f6dd95b06aa63b
SHA256_RPM_amd64=104f33b37e4377ed8079a3c3564e0d61c64f8e67f31e51bc8db293612172cf6c
SHA256_DEB_arm64=325b6a4e9148cee5f0fcd9de539f4e29c302cae595f46a16c28be041a0b1dc1a
SHA256_RPM_arm64=42cfcfcd4cf30e9483a166e527202286c327866d6325a03c9db8b048d61a5570

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:
.PHONY: default all one get link download verify build verify-dist clean
