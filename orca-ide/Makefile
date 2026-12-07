# Preserve upstream Orca desktop packages, including their native metadata.
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH  = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
PACKAGE=orca-ide
VERSION=1.4.294
PROXY ?= http://127.0.0.1:8888

RPM_FILE_arm64=orca-ide-1.4.294.aarch64.rpm
RPM_URL_arm64=https://github.com/stablyai/orca/releases/download/v1.4.294/orca-ide-1.4.294.aarch64.rpm
SHA256_RPM_arm64=27ade312a0e0207399bc8481f117041673801fb2b51aa6d79b4afc40b4388574
RPM_FILE_amd64=orca-ide-1.4.294.x86_64.rpm
RPM_URL_amd64=https://github.com/stablyai/orca/releases/download/v1.4.294/orca-ide-1.4.294.x86_64.rpm
SHA256_RPM_amd64=f1565497aa41b7681b4c280abf70aab554e976b120fea4a2d728ab787bcd393e
DEB_FILE_amd64=orca-ide_1.4.294_amd64.deb
DEB_URL_amd64=https://github.com/stablyai/orca/releases/download/v1.4.294/orca-ide_1.4.294_amd64.deb
SHA256_DEB_amd64=7069c3ee58898882fab3e432d1cb258b58569549c80908f4fb517f1a2dd5bf21
DEB_FILE_arm64=orca-ide_1.4.294_arm64.deb
DEB_URL_arm64=https://github.com/stablyai/orca/releases/download/v1.4.294/orca-ide_1.4.294_arm64.deb
SHA256_DEB_arm64=8be39b6b25b48cc14dcf1e7d981f1901da2cc521a548ca7f6ded5aa8e2991774

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:
.PHONY: default all one get link download verify build clean
