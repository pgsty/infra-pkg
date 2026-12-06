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
VERSION=1.149.0
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=code_1.149.0-1796167719_amd64.deb
DEB_FILE_arm64=code_1.149.0-1796167586_arm64.deb
RPM_FILE_amd64=code-1.149.0-1796167774.el8.x86_64.rpm
RPM_FILE_arm64=code-1.149.0-1796167637.el8.aarch64.rpm
DEB_URL_amd64=https://vscode.download.prss.microsoft.com/dbazure/download/stable/fd90a6deb021003d28f232fd2199a70348aa3d28/code_1.149.0-1796167719_amd64.deb
DEB_URL_arm64=https://vscode.download.prss.microsoft.com/dbazure/download/stable/fd90a6deb021003d28f232fd2199a70348aa3d28/code_1.149.0-1796167586_arm64.deb
RPM_URL_amd64=https://vscode.download.prss.microsoft.com/dbazure/download/stable/fd90a6deb021003d28f232fd2199a70348aa3d28/code-1.149.0-1796167774.el8.x86_64.rpm
RPM_URL_arm64=https://vscode.download.prss.microsoft.com/dbazure/download/stable/fd90a6deb021003d28f232fd2199a70348aa3d28/code-1.149.0-1796167637.el8.aarch64.rpm
SHA256_DEB_amd64=8a0c1d93050d34d35efee5814ac69b55f14ff175f5f05ebfde448850b0f3ad72
SHA256_DEB_arm64=f17218b7b90e88deabddf283e3969cc26c7d43e75a6e2bfb711adbc88e643e99
SHA256_RPM_amd64=c4d08c59485249f84c2e098d7ebc90332b1aff8552cb655dfe445004b6bb9e79
SHA256_RPM_arm64=269c2cb30be5c9d631bf1ff444707eab78df53be7da02951c54d1d812031652c

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:

.PHONY: default all one get link download verify build clean
