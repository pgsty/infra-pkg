# Preserve upstream Orca desktop packages, including their native metadata.
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH  = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
PACKAGE=orca-ide
VERSION=1.4.322
PROXY ?= http://127.0.0.1:8888

RPM_FILE_arm64=orca-ide-1.4.322.aarch64.rpm
RPM_URL_arm64=https://github.com/stablyai/orca/releases/download/v1.4.322/orca-ide-1.4.322.aarch64.rpm
SHA256_RPM_arm64=d34775d5fbc17a02ca217ac8eb5e722fcc06c608d3c0f19c5ac1b880f842742d
RPM_FILE_amd64=orca-ide-1.4.322.x86_64.rpm
RPM_URL_amd64=https://github.com/stablyai/orca/releases/download/v1.4.322/orca-ide-1.4.322.x86_64.rpm
SHA256_RPM_amd64=2eb7b2cb4167917129764de22ce1a7505758b9d2fb934d75824e8ec08fd48b75
DEB_FILE_amd64=orca-ide_1.4.322_amd64.deb
DEB_URL_amd64=https://github.com/stablyai/orca/releases/download/v1.4.322/orca-ide_1.4.322_amd64.deb
SHA256_DEB_amd64=a2698da5ac00bf70bcb21aeffea724e0deffc3a036b6e9ca2aa0f3b4621f6028
DEB_FILE_arm64=orca-ide_1.4.322_arm64.deb
DEB_URL_arm64=https://github.com/stablyai/orca/releases/download/v1.4.322/orca-ide_1.4.322_arm64.deb
SHA256_DEB_arm64=5269d010d5970e6a9b606d7e871ceeb2a9160bf1287ae5d91d4ae95c0ab853c3

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:
.PHONY: default all one get link download verify build clean
