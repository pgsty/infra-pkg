# Download upstream Barn native packages without repacking.
# Barn 1.x tracks stable upstream releases; all native payloads are preserved.
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH  = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
REPONAME=pgsty/barn
PACKAGE=barn
VERSION=1.7.0
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=barn_1.7.0_linux_amd64.deb
DEB_FILE_arm64=barn_1.7.0_linux_arm64.deb
RPM_FILE_amd64=barn_1.7.0_linux_amd64.rpm
RPM_FILE_arm64=barn_1.7.0_linux_arm64.rpm
DEB_URL_amd64=https://github.com/pgsty/barn/releases/download/v1.7.0/barn_1.7.0_linux_amd64.deb
DEB_URL_arm64=https://github.com/pgsty/barn/releases/download/v1.7.0/barn_1.7.0_linux_arm64.deb
RPM_URL_amd64=https://github.com/pgsty/barn/releases/download/v1.7.0/barn_1.7.0_linux_amd64.rpm
RPM_URL_arm64=https://github.com/pgsty/barn/releases/download/v1.7.0/barn_1.7.0_linux_arm64.rpm
SHA256_DEB_amd64=5e4078052280e216d040db58b4089aa01c5cc2cdfe9008e2b713aa7a34cc4c5e
SHA256_DEB_arm64=822fecb120b4bf7edbb2fdf7f4d59e43a206d016591bd5e76988cb1bb8002d8c
SHA256_RPM_amd64=8659b0be22265c421d501299969e92cc4ca8e6a58d1776b22f497a08694c6ad3
SHA256_RPM_arm64=355abd7bce98797b5f60acad63275253d158fa32e8a7213e3948c820de473104

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:

.PHONY: default all one get link download verify build clean
