# Preserve upstream Orca desktop packages, including their native metadata.
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH  = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
PACKAGE=orca-ide
VERSION=1.4.291
PROXY ?= http://127.0.0.1:8888

RPM_FILE_arm64=orca-ide-1.4.291.aarch64.rpm
RPM_URL_arm64=https://github.com/stablyai/orca/releases/download/v1.4.291/orca-ide-1.4.291.aarch64.rpm
SHA256_RPM_arm64=1caf127f026a08409a6d0dd573905140ff1efe30434eaaa047eb2dd520693be5
RPM_FILE_amd64=orca-ide-1.4.291.x86_64.rpm
RPM_URL_amd64=https://github.com/stablyai/orca/releases/download/v1.4.291/orca-ide-1.4.291.x86_64.rpm
SHA256_RPM_amd64=7719d53ed892752edf9d98eaa87d3f43a0e6ff04ee2c5f8a2966e491364ed05b
DEB_FILE_amd64=orca-ide_1.4.291_amd64.deb
DEB_URL_amd64=https://github.com/stablyai/orca/releases/download/v1.4.291/orca-ide_1.4.291_amd64.deb
SHA256_DEB_amd64=9108cc0c9d4c0118dd1fff2f929970b0a76cb8f9f30d25aa3853945493db958e
DEB_FILE_arm64=orca-ide_1.4.291_arm64.deb
DEB_URL_arm64=https://github.com/stablyai/orca/releases/download/v1.4.291/orca-ide_1.4.291_arm64.deb
SHA256_DEB_arm64=2bcd5c16f745f75bf2f78460d7dd3d8732f4e1e6715f0d5251cad0d89c5cc94e

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:
.PHONY: default all one get link download verify build clean
