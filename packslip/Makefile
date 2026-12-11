# The signed upstream repositories ship the verification and installation CLI.
ARCH  ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VENDOR_DIRECT=1
PACKAGE=packslip
VERSION=1.12.0
REPONAME=jdx/packslip
PROXY ?= http://127.0.0.1:8888

RPM_FILE_amd64=packslip-1.12.0-1.x86_64.rpm
RPM_URL_amd64=https://packslip.dev/rpm/x86_64/packages/packslip-c6d3093de01b46eee6b7b9968e01f9c9de29ba6acdf47207a00e361d90489c61.rpm
SHA256_RPM_amd64=c6d3093de01b46eee6b7b9968e01f9c9de29ba6acdf47207a00e361d90489c61

DEB_FILE_amd64=packslip_1.12.0-1_amd64.deb
DEB_URL_amd64=https://packslip.dev/apt/pool/main/packslip-ec1ee17694d7d19b4a5a39d198d73a66325754258568bb67e2edb24edafbb60d_amd64.deb
SHA256_DEB_amd64=ec1ee17694d7d19b4a5a39d198d73a66325754258568bb67e2edb24edafbb60d

RPM_FILE_arm64=packslip-1.12.0-1.aarch64.rpm
RPM_URL_arm64=https://packslip.dev/rpm/aarch64/packages/packslip-b85cb0ef1e2d5618857789fd57023d49fdc6bca6c8d9dde0ce7dd4657b736611.rpm
SHA256_RPM_arm64=b85cb0ef1e2d5618857789fd57023d49fdc6bca6c8d9dde0ce7dd4657b736611

DEB_FILE_arm64=packslip_1.12.0-1_arm64.deb
DEB_URL_arm64=https://packslip.dev/apt/pool/main/packslip-4cdf298857a3bdf309e6bd511c8a90bae8271b0c1656ac6823310f0bd0dc658e_arm64.deb
SHA256_DEB_arm64=4cdf298857a3bdf309e6bd511c8a90bae8271b0c1656ac6823310f0bd0dc658e

default: all
all:
	@set -e; for a in $(ARCHS); do $(MAKE) ARCH=$$a one; done
one: download verify build clean

include ../mk/vendor-direct.mk

.NOTPARALLEL:
.PHONY: default all one
