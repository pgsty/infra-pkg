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
#   apt: dists/latest/Release + Release.gpg -> main/binary-<arch>/Packages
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
VERSION=2.1.358
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=claude-code_2.1.358-1_amd64.deb
DEB_FILE_arm64=claude-code_2.1.358-1_arm64.deb
RPM_FILE_amd64=claude-code-2.1.358-1.x86_64.rpm
RPM_FILE_arm64=claude-code-2.1.358-1.aarch64.rpm
DEB_URL_amd64=https://downloads.claude.ai/claude-code/apt/latest/pool/main/c/claude-code/claude-code_2.1.358-1_amd64.deb
DEB_URL_arm64=https://downloads.claude.ai/claude-code/apt/latest/pool/main/c/claude-code/claude-code_2.1.358-1_arm64.deb
RPM_URL_amd64=https://downloads.claude.ai/claude-code/rpm/latest/Packages/claude-code-2.1.358-1.x86_64.rpm
RPM_URL_arm64=https://downloads.claude.ai/claude-code/rpm/latest/Packages/claude-code-2.1.358-1.aarch64.rpm
SHA256_DEB_amd64=af34dc5c8cf7576be341928d67367512961d2d255c11b14615967f3b04c11b1c
SHA256_DEB_arm64=c0001979017e8098785611f063f67a5e4dafbc8c7823980f258838b103c05c29
SHA256_RPM_amd64=e120651406b30767fab7ddcfb3dbc02159f45021da808e8407a31e8a9324cac6
SHA256_RPM_arm64=985847d6c36a9b73285dfa99ab437f34b0a7adfd5f872ed94d1f39b6673364fe

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:

.PHONY: default all one get link download verify build clean
