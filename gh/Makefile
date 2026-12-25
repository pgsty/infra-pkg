ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
PACKAGE=gh
VERSION=2.108.0
REPONAME=cli/cli
PROXY ?= http://127.0.0.1:8888

DEB_FILE_amd64=gh_2.108.0_linux_amd64.deb
DEB_URL_amd64=https://github.com/cli/cli/releases/download/v2.108.0/gh_2.108.0_linux_amd64.deb
SHA256_DEB_amd64=76a64c047e63e296c7dc193ec56918dd852b6da8f1dbeeab5e60eb1faed01b7f

RPM_FILE_amd64=gh_2.108.0_linux_amd64.rpm
RPM_URL_amd64=https://github.com/cli/cli/releases/download/v2.108.0/gh_2.108.0_linux_amd64.rpm
SHA256_RPM_amd64=bad80687c1da7ef3b72c1e5e1dfec110c2aa45bef43c68f888465ee7c191ac80

DEB_FILE_arm64=gh_2.108.0_linux_arm64.deb
DEB_URL_arm64=https://github.com/cli/cli/releases/download/v2.108.0/gh_2.108.0_linux_arm64.deb
SHA256_DEB_arm64=dc79baf37de1cd59e48ea51176ab2e2f86822da14fc1f7aec7a9c5f6792843ac

RPM_FILE_arm64=gh_2.108.0_linux_arm64.rpm
RPM_URL_arm64=https://github.com/cli/cli/releases/download/v2.108.0/gh_2.108.0_linux_arm64.rpm
SHA256_RPM_arm64=34dc7da5571fb62d2f020126816494cd85bb846509b0fccd6938fc8bfb4ac4e9

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:
.PHONY: default all one
