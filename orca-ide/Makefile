# Preserve upstream Orca desktop packages, including their native metadata.
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH  = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
PACKAGE=orca-ide
VERSION=1.4.300
PROXY ?= http://127.0.0.1:8888

RPM_FILE_arm64=orca-ide-1.4.300.aarch64.rpm
RPM_URL_arm64=https://github.com/stablyai/orca/releases/download/v1.4.300/orca-ide-1.4.300.aarch64.rpm
SHA256_RPM_arm64=b6ce66d5034bc4e344bd4e33e129a85d1f73460419f1ef37bef6ece51b5f88a4
RPM_FILE_amd64=orca-ide-1.4.300.x86_64.rpm
RPM_URL_amd64=https://github.com/stablyai/orca/releases/download/v1.4.300/orca-ide-1.4.300.x86_64.rpm
SHA256_RPM_amd64=8d97affc4cb7a68512df28841687c9740822669f6fdbf72e1c4ed64e9f6b1256
DEB_FILE_amd64=orca-ide_1.4.300_amd64.deb
DEB_URL_amd64=https://github.com/stablyai/orca/releases/download/v1.4.300/orca-ide_1.4.300_amd64.deb
SHA256_DEB_amd64=281adfda1f4c4ef1a2ab8f12398994b031a5ec59a3747351ead99e32bd884fee
DEB_FILE_arm64=orca-ide_1.4.300_arm64.deb
DEB_URL_arm64=https://github.com/stablyai/orca/releases/download/v1.4.300/orca-ide_1.4.300_arm64.deb
SHA256_DEB_arm64=8e00cfc45478d285ca9604bf7370c2d69acbf81c18d4162f5cf676af0555668f

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:
.PHONY: default all one get link download verify build clean
