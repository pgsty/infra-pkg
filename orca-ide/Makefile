# Preserve upstream Orca desktop packages, including their native metadata.
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH  = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
PACKAGE=orca-ide
VERSION=1.4.304
PROXY ?= http://127.0.0.1:8888

RPM_FILE_arm64=orca-ide-1.4.304.aarch64.rpm
RPM_URL_arm64=https://github.com/stablyai/orca/releases/download/v1.4.304/orca-ide-1.4.304.aarch64.rpm
SHA256_RPM_arm64=860ca8bb31f7e744a841734c938a579a58080b8304e3660e629a6403f910882a
RPM_FILE_amd64=orca-ide-1.4.304.x86_64.rpm
RPM_URL_amd64=https://github.com/stablyai/orca/releases/download/v1.4.304/orca-ide-1.4.304.x86_64.rpm
SHA256_RPM_amd64=edfa28aa7af24029f67d967c25226d9857525fc23ee03db8bc14a0863a178828
DEB_FILE_amd64=orca-ide_1.4.304_amd64.deb
DEB_URL_amd64=https://github.com/stablyai/orca/releases/download/v1.4.304/orca-ide_1.4.304_amd64.deb
SHA256_DEB_amd64=6377bd8211d5932ce6a303843feb3ff024fbe0133484bfda45996b343fe9f2c2
DEB_FILE_arm64=orca-ide_1.4.304_arm64.deb
DEB_URL_arm64=https://github.com/stablyai/orca/releases/download/v1.4.304/orca-ide_1.4.304_arm64.deb
SHA256_DEB_arm64=afd42dd640cbb2458a968f29734659fadbf7c4d2b36807c9dc24041172f4c6cc

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:
.PHONY: default all one get link download verify build clean
