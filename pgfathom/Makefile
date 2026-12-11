ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
PACKAGE=pgfathom
VERSION=0.2.0
REPONAME=lvcas-dotcom/pgfathom
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=pgfathom_0.2.0_linux_amd64.deb
DEB_URL_amd64=https://github.com/lvcas-dotcom/pgfathom/releases/download/v0.2.0/pgfathom_0.2.0_linux_amd64.deb
SHA256_DEB_amd64=c5ee21fb205ab838d8bad5b965101414dcdb49e9b3a4758bdecaad78af0f6b05

RPM_FILE_amd64=pgfathom_0.2.0_linux_amd64.rpm
RPM_URL_amd64=https://github.com/lvcas-dotcom/pgfathom/releases/download/v0.2.0/pgfathom_0.2.0_linux_amd64.rpm
SHA256_RPM_amd64=21dad4b87692a7d7b72348efe2c280bc163853d43afbc31b886737800fe3a4ab

DEB_FILE_arm64=pgfathom_0.2.0_linux_arm64.deb
DEB_URL_arm64=https://github.com/lvcas-dotcom/pgfathom/releases/download/v0.2.0/pgfathom_0.2.0_linux_arm64.deb
SHA256_DEB_arm64=17f5481868723b7dd43e5753171cf8ea7e0fb983c3f8eb8f55358b1cf860a874

RPM_FILE_arm64=pgfathom_0.2.0_linux_arm64.rpm
RPM_URL_arm64=https://github.com/lvcas-dotcom/pgfathom/releases/download/v0.2.0/pgfathom_0.2.0_linux_arm64.rpm
SHA256_RPM_arm64=b7b503ee41652cce35334c8253be65c7bbc7dbbed21d84b7acc18c98365e662b

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:
.PHONY: default all one
