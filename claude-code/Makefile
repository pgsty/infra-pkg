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
VERSION=2.1.337
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=claude-code_2.1.337-1_amd64.deb
DEB_FILE_arm64=claude-code_2.1.337-1_arm64.deb
RPM_FILE_amd64=claude-code-2.1.337-1.x86_64.rpm
RPM_FILE_arm64=claude-code-2.1.337-1.aarch64.rpm
DEB_URL_amd64=https://downloads.claude.ai/claude-code/apt/latest/pool/main/c/claude-code/claude-code_2.1.337-1_amd64.deb
DEB_URL_arm64=https://downloads.claude.ai/claude-code/apt/latest/pool/main/c/claude-code/claude-code_2.1.337-1_arm64.deb
RPM_URL_amd64=https://downloads.claude.ai/claude-code/rpm/latest/Packages/claude-code-2.1.337-1.x86_64.rpm
RPM_URL_arm64=https://downloads.claude.ai/claude-code/rpm/latest/Packages/claude-code-2.1.337-1.aarch64.rpm
SHA256_DEB_amd64=840d4417e977712250920fba9fc3da048b85c46ceb67cd6fa13d7a379f856028
SHA256_DEB_arm64=4e769ea1f41e9562cc2a9ac6e903c5828c6d586ff9a0757319142c88c4c6b77d
SHA256_RPM_amd64=d20f421d41873d1b970c4a073e320e9ce3e0922b1af9100310e1c71df88174dd
SHA256_RPM_arm64=1bf4121a5beac250fcc0e172669373a7ded896e975901a11b77e785233d69ef0

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:

.PHONY: default all one get link download verify build clean
