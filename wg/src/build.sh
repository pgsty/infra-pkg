#!/bin/bash
set -euo pipefail
version=$1
arch=$2
test "$(uname -m)" = "$arch"
test "$(getconf GNU_LIBC_VERSION)" = 'glibc 2.28'
case "$arch" in
    x86_64) cpu_flags='-march=x86-64 -mtune=generic'; loader=ld-linux-x86-64.so.2 ;;
    aarch64) cpu_flags='-march=armv8-a'; loader=ld-linux-aarch64.so.1 ;;
    *) exit 1 ;;
esac

cd /tmp
tar -xf /source.tar.xz
cd "wireguard-tools-$version"
export CFLAGS="-O2 $cpu_flags -D_FORTIFY_SOURCE=2 -fstack-protector-strong -fPIE"
export LDFLAGS="-pie -Wl,-z,relro,-z,now,--build-id=sha1"
make -C src -j2 V=1 RUNSTATEDIR=/run WIREGUARD_TOOLS_VERSION="$version" \
    DESTDIR=/stage WITH_WGQUICK=yes WITH_SYSTEMDUNITS=yes WITH_BASHCOMPLETION=yes \
    SYSTEMDUNITDIR=/usr/lib/systemd/system install
wg=/stage/usr/bin/wg
strip --strip-unneeded "$wg"
"$wg" --version | grep -F "wireguard-tools v$version -"
readelf -h "$wg" | grep 'Type:.*DYN'
readelf -lW "$wg" | grep GNU_RELRO
readelf -dW "$wg" > /tmp/dynamic
grep BIND_NOW /tmp/dynamic
if grep -q '(RELR)' /tmp/dynamic; then exit 1; fi
libs=$(sed -n 's/.*(NEEDED).*\[\(.*\)\]/\1/p' /tmp/dynamic)
grep -Fx libc.so.6 <<< "$libs"
for lib in $libs; do
    case "$lib" in libc.so.6|"$loader") ;; *) echo "unexpected dependency: $lib" >&2; exit 1 ;; esac
done
versions=$(readelf -VW "$wg" | grep -oE 'GLIBC_[[:alnum:]_.]+' | sort -Vu)
while read -r symbol; do
    [[ $symbol =~ ^GLIBC_[0-9]+(\.[0-9]+)+$ ]]
done <<< "$versions"
test "$(printf '%s\n' "$versions" GLIBC_2.28 | sort -V | tail -1)" = GLIBC_2.28
doc=/stage/usr/share/doc/wg
mkdir -p "$doc"
{
    printf 'NEEDED %s\n' $libs
    printf 'Requires %s\n' $versions
} | tee "$doc/ELF-ABI.txt"
{
    echo "wireguard-tools $version"
    echo "builder=$BUILD_IMAGE"
    echo "compiler=$(cc -dumpfullversion -dumpversion)"
    echo "arch=$arch"
    echo "source_sha256=$(sha256sum /source.tar.xz | cut -d' ' -f1)"
    echo "CFLAGS=$CFLAGS"
    echo "LDFLAGS=$LDFLAGS"
} > "$doc/BUILDINFO"
gzip -nf -9 /stage/usr/share/man/man8/{wg,wg-quick}.8
install -Dm644 COPYING /stage/usr/share/doc/wg/COPYING
install -m644 README.md /stage/usr/share/doc/wg/
