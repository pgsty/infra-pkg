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
VERSION=1.151.0
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=code_1.151.0-1797318014_amd64.deb
DEB_FILE_arm64=code_1.151.0-1797317939_arm64.deb
RPM_FILE_amd64=code-1.151.0-1797318065.el8.x86_64.rpm
RPM_FILE_arm64=code-1.151.0-1797317989.el8.aarch64.rpm
DEB_URL_amd64=https://vscode.download.prss.microsoft.com/dbazure/download/stable/b0a88f1ae0e77a6c2f8c67a67ff4f514ab307a97/code_1.151.0-1797318014_amd64.deb
DEB_URL_arm64=https://vscode.download.prss.microsoft.com/dbazure/download/stable/b0a88f1ae0e77a6c2f8c67a67ff4f514ab307a97/code_1.151.0-1797317939_arm64.deb
RPM_URL_amd64=https://vscode.download.prss.microsoft.com/dbazure/download/stable/b0a88f1ae0e77a6c2f8c67a67ff4f514ab307a97/code-1.151.0-1797318065.el8.x86_64.rpm
RPM_URL_arm64=https://vscode.download.prss.microsoft.com/dbazure/download/stable/b0a88f1ae0e77a6c2f8c67a67ff4f514ab307a97/code-1.151.0-1797317989.el8.aarch64.rpm
SHA256_DEB_amd64=052130651145c4e2d1fb95b56af56712cdba64059d3fba89025f3feb8b08cfd4
SHA256_DEB_arm64=60c4a8f639727b73e179e742841f3acb975606746a0f907fedb2c461753af607
SHA256_RPM_amd64=53bb95e5f4adf4acc1ab0a482da13086a67da9ec23b1203eafc82b2610ed538a
SHA256_RPM_arm64=0b846104ddb06f5a65f32a6bd3ea559167e14957e1e3fd16f00088eaffb40079

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:

.PHONY: default all one get link download verify build clean
