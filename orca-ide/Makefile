# Preserve upstream Orca desktop packages, including their native metadata.
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH  = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
PACKAGE=orca-ide
VERSION=1.4.311
PROXY ?= http://127.0.0.1:8888

RPM_FILE_arm64=orca-ide-1.4.311.aarch64.rpm
RPM_URL_arm64=https://github.com/stablyai/orca/releases/download/v1.4.311/orca-ide-1.4.311.aarch64.rpm
SHA256_RPM_arm64=5da8fe27c6fc5a50e7b36cd7d09cba84d9ed0de7a041ff95d4b90502ea91c276
RPM_FILE_amd64=orca-ide-1.4.311.x86_64.rpm
RPM_URL_amd64=https://github.com/stablyai/orca/releases/download/v1.4.311/orca-ide-1.4.311.x86_64.rpm
SHA256_RPM_amd64=4332cbc2d306cdffc937512f591759ba257f7dc00301d472ac87003ac606546b
DEB_FILE_amd64=orca-ide_1.4.311_amd64.deb
DEB_URL_amd64=https://github.com/stablyai/orca/releases/download/v1.4.311/orca-ide_1.4.311_amd64.deb
SHA256_DEB_amd64=77e741ad296d25e89b801be918ee94ebe2ad1e17fa462aa0993ae2998325bb54
DEB_FILE_arm64=orca-ide_1.4.311_arm64.deb
DEB_URL_arm64=https://github.com/stablyai/orca/releases/download/v1.4.311/orca-ide_1.4.311_arm64.deb
SHA256_DEB_arm64=e8ecf93c6c2c3e5ef951f0bb60aaa63b05e1a6ef58f1f1bb731f0ff735d6b6ec

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:
.PHONY: default all one get link download verify build clean
