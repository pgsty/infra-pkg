# Preserve upstream Orca desktop packages, including their native metadata.
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH  = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
PACKAGE=orca-ide
VERSION=1.4.284
PROXY ?= http://127.0.0.1:8888

RPM_FILE_arm64=orca-ide-1.4.284.aarch64.rpm
RPM_URL_arm64=https://github.com/stablyai/orca/releases/download/v1.4.284/orca-ide-1.4.284.aarch64.rpm
SHA256_RPM_arm64=f110bfbee332fb80fabffc801a5d768b57168ddbfc24e4dbaa30b8c903f238bb
RPM_FILE_amd64=orca-ide-1.4.284.x86_64.rpm
RPM_URL_amd64=https://github.com/stablyai/orca/releases/download/v1.4.284/orca-ide-1.4.284.x86_64.rpm
SHA256_RPM_amd64=047ba98f6d476c76f86ae308346c8cf8d1afcd7ebe49fd4e1934eacf152e128c
DEB_FILE_amd64=orca-ide_1.4.284_amd64.deb
DEB_URL_amd64=https://github.com/stablyai/orca/releases/download/v1.4.284/orca-ide_1.4.284_amd64.deb
SHA256_DEB_amd64=e3704a70510e1e48b4d21306d3fc359e6b593db9e1226a73fb2f5bc49b326c4d
DEB_FILE_arm64=orca-ide_1.4.284_arm64.deb
DEB_URL_arm64=https://github.com/stablyai/orca/releases/download/v1.4.284/orca-ide_1.4.284_arm64.deb
SHA256_DEB_arm64=a4d460a9dc4b8db130ae0be9b71e14b0f6508b0c17603ad845a26bc8b410160a

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:
.PHONY: default all one get link download verify build clean
