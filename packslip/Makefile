# The signed upstream repositories ship the verification and installation CLI.
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
PACKAGE=packslip
VERSION=1.12.2
REPONAME=jdx/packslip
PROXY ?= http://127.0.0.1:8888

RPM_FILE_amd64=packslip-1.12.2-1.x86_64.rpm
RPM_URL_amd64=https://packslip.dev/rpm/x86_64/packages/packslip-aa6871e9ee221438702454920428a5d73bc8ea2f4378e7cecb14d709ac5a3501.rpm
SHA256_RPM_amd64=aa6871e9ee221438702454920428a5d73bc8ea2f4378e7cecb14d709ac5a3501

DEB_FILE_amd64=packslip_1.12.2-1_amd64.deb
DEB_URL_amd64=https://packslip.dev/apt/pool/main/packslip-2afb1734561c7d9943132eebc6528d031635e9201f935f767a6a21337cc774d7_amd64.deb
SHA256_DEB_amd64=2afb1734561c7d9943132eebc6528d031635e9201f935f767a6a21337cc774d7

RPM_FILE_arm64=packslip-1.12.2-1.aarch64.rpm
RPM_URL_arm64=https://packslip.dev/rpm/aarch64/packages/packslip-358c3bc5c0c88503fc65151b2e534fcf77585d37ef0098c2a0882cd19cfbc579.rpm
SHA256_RPM_arm64=358c3bc5c0c88503fc65151b2e534fcf77585d37ef0098c2a0882cd19cfbc579

DEB_FILE_arm64=packslip_1.12.2-1_arm64.deb
DEB_URL_arm64=https://packslip.dev/apt/pool/main/packslip-ff2abdab3d5371c7358f331aca5f3a9de9064c4319aff3a95b4dd6476d2a92a0_arm64.deb
SHA256_DEB_arm64=ff2abdab3d5371c7358f331aca5f3a9de9064c4319aff3a95b4dd6476d2a92a0

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:
.PHONY: default all one
