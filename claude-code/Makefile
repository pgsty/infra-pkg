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
VERSION=2.1.333
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=claude-code_2.1.333-1_amd64.deb
DEB_FILE_arm64=claude-code_2.1.333-1_arm64.deb
RPM_FILE_amd64=claude-code-2.1.333-1.x86_64.rpm
RPM_FILE_arm64=claude-code-2.1.333-1.aarch64.rpm
DEB_URL_amd64=https://downloads.claude.ai/claude-code/apt/latest/pool/main/c/claude-code/claude-code_2.1.333-1_amd64.deb
DEB_URL_arm64=https://downloads.claude.ai/claude-code/apt/latest/pool/main/c/claude-code/claude-code_2.1.333-1_arm64.deb
RPM_URL_amd64=https://downloads.claude.ai/claude-code/rpm/latest/Packages/claude-code-2.1.333-1.x86_64.rpm
RPM_URL_arm64=https://downloads.claude.ai/claude-code/rpm/latest/Packages/claude-code-2.1.333-1.aarch64.rpm
SHA256_DEB_amd64=048b0e97f6ffe0b09c3e601daeb4edca25d51c3ea16ce299eb34af987b976052
SHA256_DEB_arm64=64c7de6eeab2d062acada811cff35ff94f8d63a0088fc5d8dce534d1fba932a5
SHA256_RPM_amd64=a97b8a47f47eafea40ec262f21f873825114a3f271e505356b37b73c5e2442ee
SHA256_RPM_arm64=49a0da30261e6f5da5da55036fcc90d11b88276f64621140aaa5c8922563ad2c

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:

.PHONY: default all one get link download verify build clean
