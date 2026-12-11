ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
PACKAGE=gh
VERSION=2.107.0
REPONAME=cli/cli
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=gh_2.107.0_linux_amd64.deb
DEB_URL_amd64=https://github.com/cli/cli/releases/download/v2.107.0/gh_2.107.0_linux_amd64.deb
SHA256_DEB_amd64=eef63efde703127117947baa68b4b21d29b3959a839a5ff131bcbad5e1967ba2

RPM_FILE_amd64=gh_2.107.0_linux_amd64.rpm
RPM_URL_amd64=https://github.com/cli/cli/releases/download/v2.107.0/gh_2.107.0_linux_amd64.rpm
SHA256_RPM_amd64=667ef9583d1f323d50d4715ac8bee16cbbf9fe77ae5a2315da9976337efabcda

DEB_FILE_arm64=gh_2.107.0_linux_arm64.deb
DEB_URL_arm64=https://github.com/cli/cli/releases/download/v2.107.0/gh_2.107.0_linux_arm64.deb
SHA256_DEB_arm64=5bfb8243c06d2ae01f7370ebe8d04cac4ff76c46e9b0348e57489eb4415151c5

RPM_FILE_arm64=gh_2.107.0_linux_arm64.rpm
RPM_URL_arm64=https://github.com/cli/cli/releases/download/v2.107.0/gh_2.107.0_linux_arm64.rpm
SHA256_RPM_arm64=e7bdfd3bbbcf6c4ec3b121a74718748f2ac957d7031f2ee7ddb7997f259ee8c2

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:
.PHONY: default all one
