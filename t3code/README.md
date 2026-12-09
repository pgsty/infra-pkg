# T3 Code desktop packages

`make t3-code` (alias of `make t3code`) builds amd64 and arm64 packages.
The package and desktop executable are named `t3code`, matching upstream.

Upstream [v0.1.15](https://github.com/pingdotgg/t3code/releases/tag/v0.1.15)
publishes DEB packages for both architectures but no RPM. The recipe preserves
the official DEBs byte for byte and uses their verified payloads to create
`t3code-0.1.15-1PGSTY` RPMs with nFPM. SHA256 pins come from GitHub release asset
digests. Building requires `dpkg-deb` and the repository's pinned nFPM.
Output DEBs use `t3code_0.1.15_<arch>.deb` filenames for the repository's stash
workflow; renaming does not change their contents or native metadata.

The RPM keeps `/opt/T3 Code (Beta)`, desktop entries, icons, bundled runtime,
native modules and third-party notices. It owns `/usr/bin/t3code` directly,
installs Chromium's sandbox as root:root 04755, and refreshes the desktop cache
without launching the app or configuring a user account. The standalone `t3`
server archive is not a separate package in this recipe.

Both RPMs and the amd64 DEB require glibc 2.34 or newer. The official arm64
DEB requires glibc 2.39. The optional KDE screenshot helper on both architectures
and the optional arm64 Cursor sandbox require glibc 2.39. KDE capture also
requires a matching KDE environment. These are desktop packages,
so a graphical session and configured agent providers are needed for normal use.

Use APT/DNF for package updates. Upstream's desktop updater may offer DEB updates;
there is no upstream RPM update asset. Keep user state and credentials in the
application's normal per-user directories.

Upstream includes both Linux architectures of the optional `node-pty` prebuilds.
Its loader selects the directory using `process.platform` and `process.arch`;
the matching native module is present in each package. Preserve these upstream
files when repackaging the desktop runtime.
