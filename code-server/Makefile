#==============================================================#
# File      :   Makefile
# Desc      :   Download official code-server DEB/RPM packages
# Path      :   code-server/Makefile
#==============================================================#
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH  = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
PACKAGE=code-server
VERSION=4.149.0
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=code-server_4.149.0_amd64.deb
DEB_FILE_arm64=code-server_4.149.0_arm64.deb
RPM_FILE_amd64=code-server-4.149.0-amd64.rpm
RPM_FILE_arm64=code-server-4.149.0-arm64.rpm
DEB_URL_amd64=https://github.com/coder/code-server/releases/download/v4.149.0/code-server_4.149.0_amd64.deb
DEB_URL_arm64=https://github.com/coder/code-server/releases/download/v4.149.0/code-server_4.149.0_arm64.deb
RPM_URL_amd64=https://github.com/coder/code-server/releases/download/v4.149.0/code-server-4.149.0-amd64.rpm
RPM_URL_arm64=https://github.com/coder/code-server/releases/download/v4.149.0/code-server-4.149.0-arm64.rpm
SHA256_DEB_amd64=343bd654c96e276f26af6d7c636aff24461e3ebc044f41a65726755b7750973b
SHA256_DEB_arm64=aee17488deebbce0281f4232509ce4d9cb68ac4187d80719e4b7a01ac3bdbfd2
SHA256_RPM_amd64=57c3b8ffe4b68daa124f87f60451c1579e08a70656afff3a3bac12fb0edb4605
SHA256_RPM_arm64=6f1c5f5fdbd30fc95f038d1e2bbc0d1250f9b1ef2773d5cd74910a7f224bd4ad

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:

.PHONY: default all one get link download verify build clean
