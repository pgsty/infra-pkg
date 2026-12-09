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
VERSION=4.149.1
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=code-server_4.149.1_amd64.deb
DEB_FILE_arm64=code-server_4.149.1_arm64.deb
RPM_FILE_amd64=code-server-4.149.1-amd64.rpm
RPM_FILE_arm64=code-server-4.149.1-arm64.rpm
DEB_URL_amd64=https://github.com/coder/code-server/releases/download/v4.149.1/code-server_4.149.1_amd64.deb
DEB_URL_arm64=https://github.com/coder/code-server/releases/download/v4.149.1/code-server_4.149.1_arm64.deb
RPM_URL_amd64=https://github.com/coder/code-server/releases/download/v4.149.1/code-server-4.149.1-amd64.rpm
RPM_URL_arm64=https://github.com/coder/code-server/releases/download/v4.149.1/code-server-4.149.1-arm64.rpm
SHA256_DEB_amd64=4e812b5833c79deb2cc8ed5944a3fd722bbdc8e421dd1681792f76d6e6683808
SHA256_DEB_arm64=41f16f3bc1bfc311d797593e607b0603e2e16a083e26a850b55fa10dc052c589
SHA256_RPM_amd64=eb18011d0d554d441cba8a522c600dd5ebf3c345aa7827813ae732e315ce4fe1
SHA256_RPM_arm64=8e9fbbd226c2382ce45df38b704033dbc1fbc6f78d5df6487e5120996dad1fa7

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:

.PHONY: default all one get link download verify build clean
