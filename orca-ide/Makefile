# Preserve upstream Orca desktop packages, including their native metadata.
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH  = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
PACKAGE=orca-ide
VERSION=1.4.292
PROXY ?= http://127.0.0.1:8888

RPM_FILE_arm64=orca-ide-1.4.292.aarch64.rpm
RPM_URL_arm64=https://github.com/stablyai/orca/releases/download/v1.4.292/orca-ide-1.4.292.aarch64.rpm
SHA256_RPM_arm64=588438c3fb23f73ae99b74ea23a46b314dd1d63d2ffc7a6bcfa68f0f0b1e8928
RPM_FILE_amd64=orca-ide-1.4.292.x86_64.rpm
RPM_URL_amd64=https://github.com/stablyai/orca/releases/download/v1.4.292/orca-ide-1.4.292.x86_64.rpm
SHA256_RPM_amd64=9913e0766c5ec161299d69bc014ebd21ef31b74ffd51cd0f78e4a5e02060cd11
DEB_FILE_amd64=orca-ide_1.4.292_amd64.deb
DEB_URL_amd64=https://github.com/stablyai/orca/releases/download/v1.4.292/orca-ide_1.4.292_amd64.deb
SHA256_DEB_amd64=b63a2d942bb27c9c916ba7fb0070e3099585bba7979ffb4e2e4765590ca44fcd
DEB_FILE_arm64=orca-ide_1.4.292_arm64.deb
DEB_URL_arm64=https://github.com/stablyai/orca/releases/download/v1.4.292/orca-ide_1.4.292_arm64.deb
SHA256_DEB_arm64=2be57c4089ad052440f0fba0a4d42785f9070a6166dbf54a1300b6ef1650fa42

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:
.PHONY: default all one get link download verify build clean
