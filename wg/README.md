# wg

`make wg` builds the Linux userspace tools from the signed upstream release in the pinned
`pgsty/el8` and `pgsty/el8a` builders. It produces one RPM and one DEB per architecture.
The Makefile records the image digests, source SHA256 and signer fingerprint. Inputs
are cached in `tarball/`. The package includes its compiler flags and ELF dependencies
in `/usr/share/doc/wg/{BUILDINFO,ELF-ABI.txt}`. [Upstream release announcement](https://lists.zx2c4.com/pipermail/wireguard/2026-February/009514.html)

| Property | PGSTY packaging |
| --- | --- |
| Identity | `wg`, with an explicit conflict on `wireguard-tools` in both formats. Switching packages requires removing the installed provider. Review dependent packages and plan for interruption of any tunnels managed by the outgoing package. |
| Commands and configuration | Upstream `wg`, Linux `wg-quick`, units, completions and man pages. Existing configurations use the usual `/etc/wireguard/<interface>.conf` path. An example with placeholder keys is installed under `/usr/share/doc/wg/`. |
| Runtime | EL8 glibc 2.28 baseline. RPM requires glibc, bash, coreutils and iproute. DEB requires libc6 and iproute2. |
| Optional features | The host supplies WireGuard kernel support. `DNS=` uses a resolvconf provider. Automatic default-route handling needs nftables or iptables. Narrow peer routes can use the basic toolset. |
| Lifecycle | Operators enable individual instances. An upgrade reloads systemd unit definitions and preserves running instances. Final removal stops managed instances, disables their persistent enablement links and preserves operator configurations and keys. |

The sample uses host routes and leaves MTU selection to `wg-quick`. Install the
configuration with mode 0600. The binary reports the upstream version through
`wg --version`. [WireGuard quick start](https://www.wireguard.com/quickstart/)
