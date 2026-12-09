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
VERSION=13.4.0
BUILD=47910217634
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=grafana_13.4.0_47910217634_linux_amd64.deb
DEB_FILE_arm64=grafana_13.4.0_47910217634_linux_arm64.deb
RPM_FILE_amd64=grafana_13.4.0_47910217634_linux_amd64.rpm
RPM_FILE_arm64=grafana_13.4.0_47910217634_linux_arm64.rpm
DEB_URL_amd64=https://dl.grafana.com/grafana/release/13.4.0/grafana_13.4.0_47910217634_linux_amd64.deb
DEB_URL_arm64=https://dl.grafana.com/grafana/release/13.4.0/grafana_13.4.0_47910217634_linux_arm64.deb
RPM_URL_amd64=https://dl.grafana.com/grafana/release/13.4.0/grafana_13.4.0_47910217634_linux_amd64.rpm
RPM_URL_arm64=https://dl.grafana.com/grafana/release/13.4.0/grafana_13.4.0_47910217634_linux_arm64.rpm
SHA256_DEB_amd64=9166bed5a2579e2f03d21b346b39aca4a5ea9ff622427f47f2442b6d751d887d
SHA256_DEB_arm64=eb8eacf885c2a1748b6756631f7a5c40b28e1907f06ca768e762a35026fcdaae
SHA256_RPM_amd64=2bf7008c1750ea9a1879e0214b73f107b0a0c1b21389b9640230eac84a6aba50
SHA256_RPM_arm64=45ff0eb0d515ac71cc0326a2638005be3b374ac4e3f4841ee96d4d2d5e9d3023

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:

.PHONY: default all one get link download verify build clean
