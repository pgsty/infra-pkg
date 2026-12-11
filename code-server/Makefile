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
VERSION=4.150.0
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=code-server_4.150.0_amd64.deb
DEB_FILE_arm64=code-server_4.150.0_arm64.deb
RPM_FILE_amd64=code-server-4.150.0-amd64.rpm
RPM_FILE_arm64=code-server-4.150.0-arm64.rpm
DEB_URL_amd64=https://github.com/coder/code-server/releases/download/v4.150.0/code-server_4.150.0_amd64.deb
DEB_URL_arm64=https://github.com/coder/code-server/releases/download/v4.150.0/code-server_4.150.0_arm64.deb
RPM_URL_amd64=https://github.com/coder/code-server/releases/download/v4.150.0/code-server-4.150.0-amd64.rpm
RPM_URL_arm64=https://github.com/coder/code-server/releases/download/v4.150.0/code-server-4.150.0-arm64.rpm
SHA256_DEB_amd64=534c93fc2c137fbc1f4a3ae7a883b41dadd60c3741f7b9dc08a4965d41a5adb3
SHA256_DEB_arm64=cec37d3f1fbc69df31d69bf9a2da7fe77dcf1baff0ccf40cc555812d2c4f7540
SHA256_RPM_amd64=4043971712f7c23ceeee25743d300f91addad23e4f7389f859dd3efc5ed706c8
SHA256_RPM_arm64=a595fd0a698f07ee61285539c1605a27c4ef4c501d3b0d0c7f07c65b04e58b46

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:

.PHONY: default all one get link download verify build clean
