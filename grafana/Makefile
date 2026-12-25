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
VERSION=13.4.1
BUILD=50820429376
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=grafana_13.4.1_50820429376_linux_amd64.deb
DEB_FILE_arm64=grafana_13.4.1_50820429376_linux_arm64.deb
RPM_FILE_amd64=grafana_13.4.1_50820429376_linux_amd64.rpm
RPM_FILE_arm64=grafana_13.4.1_50820429376_linux_arm64.rpm
DEB_URL_amd64=https://dl.grafana.com/grafana/release/13.4.1/grafana_13.4.1_50820429376_linux_amd64.deb
DEB_URL_arm64=https://dl.grafana.com/grafana/release/13.4.1/grafana_13.4.1_50820429376_linux_arm64.deb
RPM_URL_amd64=https://dl.grafana.com/grafana/release/13.4.1/grafana_13.4.1_50820429376_linux_amd64.rpm
RPM_URL_arm64=https://dl.grafana.com/grafana/release/13.4.1/grafana_13.4.1_50820429376_linux_arm64.rpm
SHA256_DEB_amd64=df7525dc6bb7b971cc2fda58c25b9ad1823daf71954e8c2f2a57f1b2c1529850
SHA256_DEB_arm64=245e57997a37839d6ce1f7ee2ffe992021d642025cfef657cb4c28a4337f0376
SHA256_RPM_amd64=02045f5c88ee5a018ef55e1c640c2f1b7084f3b4711888b679fa2875064d3eb6
SHA256_RPM_arm64=540d66cca3cdae17911cffe8aba4814f3c2595299c3ec0af35d33cf47e28494e

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:

.PHONY: default all one get link download verify build clean
