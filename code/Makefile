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
VERSION=1.151.1
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=code_1.151.1-1797643246_amd64.deb
DEB_FILE_arm64=code_1.151.1-1797642995_arm64.deb
RPM_FILE_amd64=code-1.151.1-1797643298.el8.x86_64.rpm
RPM_FILE_arm64=code-1.151.1-1797643055.el8.aarch64.rpm
DEB_URL_amd64=https://vscode.download.prss.microsoft.com/dbazure/download/stable/5333c1dd678257d8b3d71cbd683e0923ad2d3d0d/code_1.151.1-1797643246_amd64.deb
DEB_URL_arm64=https://vscode.download.prss.microsoft.com/dbazure/download/stable/5333c1dd678257d8b3d71cbd683e0923ad2d3d0d/code_1.151.1-1797642995_arm64.deb
RPM_URL_amd64=https://vscode.download.prss.microsoft.com/dbazure/download/stable/5333c1dd678257d8b3d71cbd683e0923ad2d3d0d/code-1.151.1-1797643298.el8.x86_64.rpm
RPM_URL_arm64=https://vscode.download.prss.microsoft.com/dbazure/download/stable/5333c1dd678257d8b3d71cbd683e0923ad2d3d0d/code-1.151.1-1797643055.el8.aarch64.rpm
SHA256_DEB_amd64=a640c30d7111d6d0bddf9e8aa3ebec9a9a541a43d2299453eb75ad77123f7d93
SHA256_DEB_arm64=16d0eb1e2c41cb04c049dfb140017bc4123321b2408388ef57f3ef1f384945ee
SHA256_RPM_amd64=0337178c493f81f19c1ceef210f48143367d5f81a1734f1cda08b866b03c2de8
SHA256_RPM_arm64=0be2b9e38ce20100a513014ace78fb7d10cfd05542e3c62bbcdce2891a156a04

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:

.PHONY: default all one get link download verify build clean
