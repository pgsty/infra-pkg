# Download upstream Barn native packages without repacking.
# Barn 1.x tracks stable upstream releases; all native payloads are preserved.
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH  = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
REPONAME=pgsty/barn
PACKAGE=barn
VERSION=1.4.0
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=barn_1.4.0_linux_amd64.deb
DEB_FILE_arm64=barn_1.4.0_linux_arm64.deb
RPM_FILE_amd64=barn_1.4.0_linux_amd64.rpm
RPM_FILE_arm64=barn_1.4.0_linux_arm64.rpm
DEB_URL_amd64=https://github.com/pgsty/barn/releases/download/v1.4.0/barn_1.4.0_linux_amd64.deb
DEB_URL_arm64=https://github.com/pgsty/barn/releases/download/v1.4.0/barn_1.4.0_linux_arm64.deb
RPM_URL_amd64=https://github.com/pgsty/barn/releases/download/v1.4.0/barn_1.4.0_linux_amd64.rpm
RPM_URL_arm64=https://github.com/pgsty/barn/releases/download/v1.4.0/barn_1.4.0_linux_arm64.rpm
SHA256_DEB_amd64=28d61f91c5f13f76236417f2a287950a94dc1b005a049b9faa450f93b5c0f1c1
SHA256_DEB_arm64=edebe3269247dc6416ebc96aa17ee8ff7e260583dd11624aeba82146d5d13956
SHA256_RPM_amd64=25189a35e35bb8632cac633a39257ea46cdc50f5a2692e4cdfdbd474f140157a
SHA256_RPM_arm64=225885e448263fcfd1077976a92d032059e2e8d18cc428ddce2a32ee32534805

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:

.PHONY: default all one get link download verify build clean
