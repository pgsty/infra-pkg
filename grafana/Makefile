#==============================================================#
# File      :   Makefile
# Desc      :   Download official Grafana OSS DEB/RPM packages
# Path      :   grafana/Makefile
#==============================================================#
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH  = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
PACKAGE=grafana
VERSION=13.3.2
BUILD=44555861735
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=grafana_13.3.2_44555861735_linux_amd64.deb
DEB_FILE_arm64=grafana_13.3.2_44555861735_linux_arm64.deb
RPM_FILE_amd64=grafana_13.3.2_44555861735_linux_amd64.rpm
RPM_FILE_arm64=grafana_13.3.2_44555861735_linux_arm64.rpm
DEB_URL_amd64=https://dl.grafana.com/grafana/release/13.3.2/grafana_13.3.2_44555861735_linux_amd64.deb
DEB_URL_arm64=https://dl.grafana.com/grafana/release/13.3.2/grafana_13.3.2_44555861735_linux_arm64.deb
RPM_URL_amd64=https://dl.grafana.com/grafana/release/13.3.2/grafana_13.3.2_44555861735_linux_amd64.rpm
RPM_URL_arm64=https://dl.grafana.com/grafana/release/13.3.2/grafana_13.3.2_44555861735_linux_arm64.rpm
SHA256_DEB_amd64=ab62d8122404cc7510778d4f1c8cd7e8414b95f781a7a3d13f89f07ebb9382a6
SHA256_DEB_arm64=23b7e3c971c7f1dc81f6dcd9d9d846da11718416ec4f76396f26d8e613fcbcb7
SHA256_RPM_amd64=4a54124bc112bc78c610b8242c878c337ad0425b36a38df529daa863ffccae2d
SHA256_RPM_arm64=30739b717e3aba00a811777c2e9720374884f76f510dad94cca9fbb7c8cf0146

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:

.PHONY: default all one get link download verify build clean
