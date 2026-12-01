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
VERSION=1.148.0
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=code_1.148.0-1795526052_amd64.deb
DEB_FILE_arm64=code_1.148.0-1795525917_arm64.deb
RPM_FILE_amd64=code-1.148.0-1795526106.el8.x86_64.rpm
RPM_FILE_arm64=code-1.148.0-1795525969.el8.aarch64.rpm
DEB_URL_amd64=https://vscode.download.prss.microsoft.com/dbazure/download/stable/661626d0e72f97806550790a98fb87116c9db825/code_1.148.0-1795526052_amd64.deb
DEB_URL_arm64=https://vscode.download.prss.microsoft.com/dbazure/download/stable/661626d0e72f97806550790a98fb87116c9db825/code_1.148.0-1795525917_arm64.deb
RPM_URL_amd64=https://vscode.download.prss.microsoft.com/dbazure/download/stable/661626d0e72f97806550790a98fb87116c9db825/code-1.148.0-1795526106.el8.x86_64.rpm
RPM_URL_arm64=https://vscode.download.prss.microsoft.com/dbazure/download/stable/661626d0e72f97806550790a98fb87116c9db825/code-1.148.0-1795525969.el8.aarch64.rpm
SHA256_DEB_amd64=da33c10565e17b83f93508a365222f31bba116ab5c9e7bef7f562783943fd513
SHA256_DEB_arm64=e5615144459c865cf5689ac1cd11ed5507532c64aace93ab8eb2c185a2565f18
SHA256_RPM_amd64=ec85173fcf8fd244badb045995ba260bea224831145d317188b2aa165363995f
SHA256_RPM_arm64=8180ffb2166f197b7bd2d3610abae439a2d0608d4a36fe15f31fd851b0f360bb

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:

.PHONY: default all one get link download verify build clean
