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
VERSION=2.1.345
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=claude-code_2.1.345-1_amd64.deb
DEB_FILE_arm64=claude-code_2.1.345-1_arm64.deb
RPM_FILE_amd64=claude-code-2.1.345-1.x86_64.rpm
RPM_FILE_arm64=claude-code-2.1.345-1.aarch64.rpm
DEB_URL_amd64=https://downloads.claude.ai/claude-code/apt/latest/pool/main/c/claude-code/claude-code_2.1.345-1_amd64.deb
DEB_URL_arm64=https://downloads.claude.ai/claude-code/apt/latest/pool/main/c/claude-code/claude-code_2.1.345-1_arm64.deb
RPM_URL_amd64=https://downloads.claude.ai/claude-code/rpm/latest/Packages/claude-code-2.1.345-1.x86_64.rpm
RPM_URL_arm64=https://downloads.claude.ai/claude-code/rpm/latest/Packages/claude-code-2.1.345-1.aarch64.rpm
SHA256_DEB_amd64=898ddb0bfa5cc7b1e488ba5efee4b98f07a5126a7d7533202f01b5e0e599cc13
SHA256_DEB_arm64=1e608dd96e1065945f3864fc0dc60559fa88c81b90031cca2018586de5d8f1e6
SHA256_RPM_amd64=1ad0b84fe2ad7ee00347696a1e1b36e39c9d2d45107322bb139c8594711fee26
SHA256_RPM_arm64=e39667773841c99eafbbac321f44a55af880e258a711c91baa19077485c3bf1e

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:

.PHONY: default all one get link download verify build clean
