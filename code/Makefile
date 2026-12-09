#==============================================================#
# File      :   Makefile
# Desc      :   Download official Visual Studio Code DEB/RPM packages
# Path      :   code/Makefile
#==============================================================#
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH  = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
PACKAGE=code
VERSION=1.149.1
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=code_1.149.1-1796404682_amd64.deb
DEB_FILE_arm64=code_1.149.1-1796404667_arm64.deb
RPM_FILE_amd64=code-1.149.1-1796404735.el8.x86_64.rpm
RPM_FILE_arm64=code-1.149.1-1796404718.el8.aarch64.rpm
DEB_URL_amd64=https://vscode.download.prss.microsoft.com/dbazure/download/stable/b26542a094470aaf60ce086474e7ff20588b3d0f/code_1.149.1-1796404682_amd64.deb
DEB_URL_arm64=https://vscode.download.prss.microsoft.com/dbazure/download/stable/b26542a094470aaf60ce086474e7ff20588b3d0f/code_1.149.1-1796404667_arm64.deb
RPM_URL_amd64=https://vscode.download.prss.microsoft.com/dbazure/download/stable/b26542a094470aaf60ce086474e7ff20588b3d0f/code-1.149.1-1796404735.el8.x86_64.rpm
RPM_URL_arm64=https://vscode.download.prss.microsoft.com/dbazure/download/stable/b26542a094470aaf60ce086474e7ff20588b3d0f/code-1.149.1-1796404718.el8.aarch64.rpm
SHA256_DEB_amd64=d43592ebced22c4e3b898cdc9afcb9bb834d9c8ce234b832590882ebc8261a9c
SHA256_DEB_arm64=1ac5614ca85e249ee3c8a926f5f19a979d7694accf5829edc79b19b330f9ccc2
SHA256_RPM_amd64=b21a2c41ce6b939ff93884cf4c2c512a800cb21d5f8b81e172cfc4b6ee76d36b
SHA256_RPM_arm64=052cda7eccf5d555f88658ba2657df98abf1dcb302f1b6806df54b32675446c4

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:

.PHONY: default all one get link download verify build clean
