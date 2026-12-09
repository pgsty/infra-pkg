# Preserve upstream Orca desktop packages, including their native metadata.
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH  = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
PACKAGE=orca-ide
VERSION=1.4.301
PROXY ?= http://127.0.0.1:8888

RPM_FILE_arm64=orca-ide-1.4.301.aarch64.rpm
RPM_URL_arm64=https://github.com/stablyai/orca/releases/download/v1.4.301/orca-ide-1.4.301.aarch64.rpm
SHA256_RPM_arm64=b7dd6870277ea3b9f3e7cd3ff95665d0ec122b537f56191271be6929cb636db7
RPM_FILE_amd64=orca-ide-1.4.301.x86_64.rpm
RPM_URL_amd64=https://github.com/stablyai/orca/releases/download/v1.4.301/orca-ide-1.4.301.x86_64.rpm
SHA256_RPM_amd64=c8b0b39e3304f79bdb79b0c0d53ad1d64367f2d92a771227b1124c99cadf7ef1
DEB_FILE_amd64=orca-ide_1.4.301_amd64.deb
DEB_URL_amd64=https://github.com/stablyai/orca/releases/download/v1.4.301/orca-ide_1.4.301_amd64.deb
SHA256_DEB_amd64=2a83b83b5a915b9ade0c825425ebb2166f598aa402faf0f1f132ec70c12d7541
DEB_FILE_arm64=orca-ide_1.4.301_arm64.deb
DEB_URL_arm64=https://github.com/stablyai/orca/releases/download/v1.4.301/orca-ide_1.4.301_arm64.deb
SHA256_DEB_arm64=8d0d643ca5a153db5b8856f4095e631e8db0208a85f8a584160a568f3a64ace3

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:
.PHONY: default all one get link download verify build clean
