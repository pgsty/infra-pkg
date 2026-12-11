ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
PACKAGE=syft
VERSION=1.57.2
REPONAME=anchore/syft
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=syft_1.57.2_linux_amd64.deb
DEB_URL_amd64=https://github.com/anchore/syft/releases/download/v1.57.2/syft_1.57.2_linux_amd64.deb
SHA256_DEB_amd64=6506f83726ac716122d2a78cb1b8ed525fb366c145ad94a25ceb9ded2470cb9e

RPM_FILE_amd64=syft_1.57.2_linux_amd64.rpm
RPM_URL_amd64=https://github.com/anchore/syft/releases/download/v1.57.2/syft_1.57.2_linux_amd64.rpm
SHA256_RPM_amd64=1b91e8980963c334a4e10e7a42ed8fedc0b81396d43fe6de89ddc6a96b6d0f56

DEB_FILE_arm64=syft_1.57.2_linux_arm64.deb
DEB_URL_arm64=https://github.com/anchore/syft/releases/download/v1.57.2/syft_1.57.2_linux_arm64.deb
SHA256_DEB_arm64=c55b65aa9dea152391b0f7fcd285d7c97aba7e925a33b4d1da927b83266065e4

RPM_FILE_arm64=syft_1.57.2_linux_arm64.rpm
RPM_URL_arm64=https://github.com/anchore/syft/releases/download/v1.57.2/syft_1.57.2_linux_arm64.rpm
SHA256_RPM_arm64=14ef91339c76bc3acf18da3d8f41c44910f0b45c9134e39db4f52035ae00b537

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:
.PHONY: default all one
