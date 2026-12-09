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
VERSION=1.150.0
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=code_1.150.0-1796795979_amd64.deb
DEB_FILE_arm64=code_1.150.0-1796796028_arm64.deb
RPM_FILE_amd64=code-1.150.0-1796796029.el8.x86_64.rpm
RPM_FILE_arm64=code-1.150.0-1796796080.el8.aarch64.rpm
DEB_URL_amd64=https://vscode.download.prss.microsoft.com/dbazure/download/stable/c1c08d4bc39acf595a956a93846b9cd257d466af/code_1.150.0-1796795979_amd64.deb
DEB_URL_arm64=https://vscode.download.prss.microsoft.com/dbazure/download/stable/c1c08d4bc39acf595a956a93846b9cd257d466af/code_1.150.0-1796796028_arm64.deb
RPM_URL_amd64=https://vscode.download.prss.microsoft.com/dbazure/download/stable/c1c08d4bc39acf595a956a93846b9cd257d466af/code-1.150.0-1796796029.el8.x86_64.rpm
RPM_URL_arm64=https://vscode.download.prss.microsoft.com/dbazure/download/stable/c1c08d4bc39acf595a956a93846b9cd257d466af/code-1.150.0-1796796080.el8.aarch64.rpm
SHA256_DEB_amd64=62f0f3444fd6da00b5cbb5112e35c32d974913be7d19aa9c3b42eafc20dd706e
SHA256_DEB_arm64=1993b01db5776d0bdfa79244ff74debd0328fa37ce0f99260bc58532a74825a3
SHA256_RPM_amd64=ef078bc5995a7b588c5c3ddcf4176f8eea758b775a92c97e8b7d6cf87a4c082e
SHA256_RPM_arm64=9a3f0fe363f0e5f8618ffdbb95e86039d278faeae9f51e94d6bd1175b934e6e1

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:

.PHONY: default all one get link download verify build clean
