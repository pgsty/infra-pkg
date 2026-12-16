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
VERSION=2.1.348
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=claude-code_2.1.348-1_amd64.deb
DEB_FILE_arm64=claude-code_2.1.348-1_arm64.deb
RPM_FILE_amd64=claude-code-2.1.348-1.x86_64.rpm
RPM_FILE_arm64=claude-code-2.1.348-1.aarch64.rpm
DEB_URL_amd64=https://downloads.claude.ai/claude-code/apt/latest/pool/main/c/claude-code/claude-code_2.1.348-1_amd64.deb
DEB_URL_arm64=https://downloads.claude.ai/claude-code/apt/latest/pool/main/c/claude-code/claude-code_2.1.348-1_arm64.deb
RPM_URL_amd64=https://downloads.claude.ai/claude-code/rpm/latest/Packages/claude-code-2.1.348-1.x86_64.rpm
RPM_URL_arm64=https://downloads.claude.ai/claude-code/rpm/latest/Packages/claude-code-2.1.348-1.aarch64.rpm
SHA256_DEB_amd64=106f0e306cf94dc8be69352724528017838ce6151fd5162b83fe6c1aa12f9f2b
SHA256_DEB_arm64=e7bbf24ca4876b5aca0721612f7928fd3e0d0b1687dddd0a52d047ae35a01a1d
SHA256_RPM_amd64=7a8bfeceb78f2d7eab394cb7d47e3b3d9f59aeadcb2c03bd7ab71eb514905312
SHA256_RPM_arm64=ade3d049cf280d5cb09b77f20aee532b4a33a68e2dd9f0a13cca139814c1c509

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:

.PHONY: default all one get link download verify build clean
