ARCH ?= amd64
ARCHS ?= amd64 arm64
RARCH = $(if $(filter arm64,$(ARCH)),aarch64,x86_64)
export ARCH RARCH

VERSION=1.0.20260223
SHA256=af459827b80bfd31b83b08077f4b5843acb7d18ad9a33a2ef532d3090f291fbf
SIGNER=AB9942E6D4A4CFC3412620A749FC7012A5DE03AE
BASE=wireguard-tools-$(VERSION)
SOURCE_URL=https://git.zx2c4.com/wireguard-tools/snapshot
SOURCE_DATE_EPOCH=1771885763
export SOURCE_DATE_EPOCH
IMAGE_amd64=pgsty/el8@sha256:968dbcbaab3305994a13241fee13af672e16f11f0fcaa6070e02fc74059fd126
IMAGE_arm64=pgsty/el8a@sha256:2f3dd4ae6b78b50cc846ef7eee3f1f2a171fd99a1b0e0c57433b22ba6b7043c8
WORK=$(CURDIR)/build
CACHE=$(abspath ../tarball)
PROXY ?= http://127.0.0.1:8888

all:
	@set -e; for arch in $(ARCHS); do $(MAKE) one ARCH=$$arch; done

one: build
	rm -rf "$(WORK)"

build: binary
	../bin/nfpm package --config nfpm.yaml --packager rpm --target ../dist/rpm/
	../bin/nfpm package --config nfpm.yaml --packager deb --target ../dist/deb/

binary: verify
	rm -rf "$(WORK)/stage"
	mkdir -p "$(WORK)/stage"
	docker run --rm --network none --platform linux/$(ARCH) --user "$$(id -u):$$(id -g)" \
		-e SOURCE_DATE_EPOCH -e "BUILD_IMAGE=$(IMAGE_$(ARCH))" -v "$(WORK)/$(BASE).tar.xz:/source.tar.xz:ro" \
		-v "$(CURDIR)/src:/recipe:ro" -v "$(WORK)/stage:/stage" \
		--entrypoint /bin/bash "$(IMAGE_$(ARCH))" /recipe/build.sh "$(VERSION)" "$(RARCH)"

get: verify
verify: download
	cd "$(WORK)" && echo "$(SHA256)  $(BASE).tar.xz" | shasum -a 256 -c -
	xz -dc "$(WORK)/$(BASE).tar.xz" > "$(WORK)/source.tar"
	mkdir -p -m 0700 "$(WORK)/keyring"
	gpg --homedir "$(WORK)/keyring" --batch --yes --dearmor --output "$(WORK)/release.gpg" src/release-key.asc
	gpgv --homedir "$(WORK)/keyring" --keyring "$(WORK)/release.gpg" --status-fd 1 "$(WORK)/$(BASE).tar.asc" "$(WORK)/source.tar" > "$(WORK)/signature.status"
	grep -F 'VALIDSIG $(SIGNER) ' "$(WORK)/signature.status"
	@set -e; for ext in tar.xz tar.asc; do \
		file=$(BASE).$$ext; if [ ! -f "$(CACHE)/$$file" ]; then \
			part=$$(mktemp "$(CACHE)/$$file.XXXXXX"); cp "$(WORK)/$$file" "$$part"; mv "$$part" "$(CACHE)/$$file"; \
		fi; done

download:
	@case "$(ARCH)" in amd64|arm64) ;; *) echo "unsupported ARCH=$(ARCH)" >&2; exit 1;; esac
	mkdir -p "$(WORK)" "$(CACHE)"
	@set -e; for ext in tar.xz tar.asc; do \
		file=$(BASE).$$ext; if [ -f "$(CACHE)/$$file" ]; then cp "$(CACHE)/$$file" "$(WORK)/$$file"; \
		else curl --fail --location --retry 3 --connect-timeout 10 --max-time 90 --proxy "$(PROXY)" "$(SOURCE_URL)/$$file" -o "$(WORK)/$$file"; fi; done

.NOTPARALLEL:
.PHONY: all one build binary get verify download
