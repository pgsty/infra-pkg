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
VERSION=4.151.0
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=code-server_4.151.0_amd64.deb
DEB_FILE_arm64=code-server_4.151.0_arm64.deb
RPM_FILE_amd64=code-server-4.151.0-amd64.rpm
RPM_FILE_arm64=code-server-4.151.0-arm64.rpm
DEB_URL_amd64=https://github.com/coder/code-server/releases/download/v4.151.0/code-server_4.151.0_amd64.deb
DEB_URL_arm64=https://github.com/coder/code-server/releases/download/v4.151.0/code-server_4.151.0_arm64.deb
RPM_URL_amd64=https://github.com/coder/code-server/releases/download/v4.151.0/code-server-4.151.0-amd64.rpm
RPM_URL_arm64=https://github.com/coder/code-server/releases/download/v4.151.0/code-server-4.151.0-arm64.rpm
SHA256_DEB_amd64=e1b6f213383e0c5021ee5652a68769b99879fbdcc01cc0eac01a16967143be01
SHA256_DEB_arm64=a7bfacea27dd6540399102df2f4e82197090e933081212d1187b170a809466f2
SHA256_RPM_amd64=5d4ca6a801208e158daf9c35fef139abe880550a39f710f912143f6a7200cb05
SHA256_RPM_arm64=5d78a8fb8ec4d729ce979d121621c50fd6251b12e692a2dc1573678767234286

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:

.PHONY: default all one get link download verify build clean
