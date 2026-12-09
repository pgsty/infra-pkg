#==============================================================#
# File      :   Makefile
# Desc      :   Download official Claude Code DEB/RPM packages
# Path      :   claude-code/Makefile
#==============================================================#
# Anthropic publishes signed apt/dnf repositories for claude-code:
#   https://code.claude.com/docs/en/setup#install-with-linux-package-managers
# This recipe follows the latest channel. The pinned SHA256 values come from
# the signed repository indexes
# (key 31DDDE24DDFAB679F42D7BD2BAA929FF1A7ECACE), not from the downloads:
#   apt: dists/latest/InRelease -> main/binary-<arch>/Packages
#   rpm: repodata/repomd.xml(.asc) -> repodata/*-primary.xml.gz
# It replaces the obsolete self-maintained claude package and preserves the
# upstream package bytes without nFPM repacking.
# To bump: change VERSION and the four SHA256 values.
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH  = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
PACKAGE=claude-code
VERSION=2.1.340
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=claude-code_2.1.340-1_amd64.deb
DEB_FILE_arm64=claude-code_2.1.340-1_arm64.deb
RPM_FILE_amd64=claude-code-2.1.340-1.x86_64.rpm
RPM_FILE_arm64=claude-code-2.1.340-1.aarch64.rpm
DEB_URL_amd64=https://downloads.claude.ai/claude-code/apt/latest/pool/main/c/claude-code/claude-code_2.1.340-1_amd64.deb
DEB_URL_arm64=https://downloads.claude.ai/claude-code/apt/latest/pool/main/c/claude-code/claude-code_2.1.340-1_arm64.deb
RPM_URL_amd64=https://downloads.claude.ai/claude-code/rpm/latest/Packages/claude-code-2.1.340-1.x86_64.rpm
RPM_URL_arm64=https://downloads.claude.ai/claude-code/rpm/latest/Packages/claude-code-2.1.340-1.aarch64.rpm
SHA256_DEB_amd64=aa2356b5f4c79136fbbe2c52c6ef319409a6f121ce859dbe741721fa9a95cd21
SHA256_DEB_arm64=03eab2ee5acb0ac53a22a6f53aa6515eb4c7b9c938d07966de5dd7368b256b5b
SHA256_RPM_amd64=6f4327c5ec0a4e59b9056567420f8bea627cc3e30a830c8967f9ff5b3ad30134
SHA256_RPM_arm64=15efbd7f030e25f4f47cb704d95fa2ab362802db6e3b1b9a23b6506e4de38916

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:

.PHONY: default all one get link download verify build clean
