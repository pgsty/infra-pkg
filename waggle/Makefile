ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
PACKAGE=waggle
VERSION=0.22.1
REPONAME=danielloader/waggle
PROXY ?= http://127.0.0.1:8888

RPM_FILE_amd64=waggle-0.22.1-1.x86_64.rpm
RPM_URL_amd64=https://github.com/danielloader/waggle/releases/download/v0.22.1/waggle-0.22.1-1.x86_64.rpm
SHA256_RPM_amd64=bebadd1a2cf12cdaffba8b28b720f46b56881721e3186da16e4df7a5b94c3a45

DEB_FILE_amd64=waggle_0.22.1_amd64.deb
DEB_URL_amd64=https://github.com/danielloader/waggle/releases/download/v0.22.1/waggle_0.22.1_amd64.deb
SHA256_DEB_amd64=73ab6655fdac413d0f96f367ccb3a3252bc7eb7548994f0db2e09a3a249d30d2

RPM_FILE_arm64=waggle-0.22.1-1.aarch64.rpm
RPM_URL_arm64=https://github.com/danielloader/waggle/releases/download/v0.22.1/waggle-0.22.1-1.aarch64.rpm
SHA256_RPM_arm64=a69dfec3dec162c74de358401e603d3232a30bcf8b60e08a9d15b8a85071de4a

DEB_FILE_arm64=waggle_0.22.1_arm64.deb
DEB_URL_arm64=https://github.com/danielloader/waggle/releases/download/v0.22.1/waggle_0.22.1_arm64.deb
SHA256_DEB_arm64=fc264b3d80a236f1ff654f9452a0b1d3c737d13c8f259677fc02b7e94ea40cca

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:
.PHONY: default all one
