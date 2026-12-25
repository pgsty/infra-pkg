ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
PACKAGE=syft
VERSION=1.58.0
REPONAME=anchore/syft
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=syft_1.58.0_linux_amd64.deb
DEB_URL_amd64=https://github.com/anchore/syft/releases/download/v1.58.0/syft_1.58.0_linux_amd64.deb
SHA256_DEB_amd64=3ab35d152de55f3a76a48deda327e3a8c81aa7a18897e031a840d659a4ae5009

RPM_FILE_amd64=syft_1.58.0_linux_amd64.rpm
RPM_URL_amd64=https://github.com/anchore/syft/releases/download/v1.58.0/syft_1.58.0_linux_amd64.rpm
SHA256_RPM_amd64=d26761cfdea255b4416f79050452c5c17c7a0e14fba10d34ab7b6d7687d23d77

DEB_FILE_arm64=syft_1.58.0_linux_arm64.deb
DEB_URL_arm64=https://github.com/anchore/syft/releases/download/v1.58.0/syft_1.58.0_linux_arm64.deb
SHA256_DEB_arm64=2883b5c37194b539ab325c89c08c7be3ce8c5f080618e7550ebb818205b93ef3

RPM_FILE_arm64=syft_1.58.0_linux_arm64.rpm
RPM_URL_arm64=https://github.com/anchore/syft/releases/download/v1.58.0/syft_1.58.0_linux_arm64.rpm
SHA256_RPM_arm64=bc9aad19ef154cf63ff9f2fee401f6287f6ce7568fb3556454aa1cdbe135a7cc

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:
.PHONY: default all one
