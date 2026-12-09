# Download upstream Barn native packages without repacking.
# Barn 1.x tracks stable upstream releases; all native payloads are preserved.
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH  = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
REPONAME=pgsty/barn
PACKAGE=barn
VERSION=1.6.0
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=barn_1.6.0_linux_amd64.deb
DEB_FILE_arm64=barn_1.6.0_linux_arm64.deb
RPM_FILE_amd64=barn_1.6.0_linux_amd64.rpm
RPM_FILE_arm64=barn_1.6.0_linux_arm64.rpm
DEB_URL_amd64=https://github.com/pgsty/barn/releases/download/v1.6.0/barn_1.6.0_linux_amd64.deb
DEB_URL_arm64=https://github.com/pgsty/barn/releases/download/v1.6.0/barn_1.6.0_linux_arm64.deb
RPM_URL_amd64=https://github.com/pgsty/barn/releases/download/v1.6.0/barn_1.6.0_linux_amd64.rpm
RPM_URL_arm64=https://github.com/pgsty/barn/releases/download/v1.6.0/barn_1.6.0_linux_arm64.rpm
SHA256_DEB_amd64=f04430a61fe68740b85633482316a226c5aca536f8736ff117f79bc08aae82f3
SHA256_DEB_arm64=dca6e6158e0528a4c048fefe8a7708c7c8afbc8f51e725cf92eb3fcd4f1ddd2a
SHA256_RPM_amd64=add1bace6998e9ef69e6315cb039fb8bad38a6d8a0514d7a70b7034c1f2dc586
SHA256_RPM_arm64=c2bbb4d8a6c7e56253c28215748e4a85f1a76ecd9aa396f0af15ea281d7429f2

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:

.PHONY: default all one get link download verify build clean
