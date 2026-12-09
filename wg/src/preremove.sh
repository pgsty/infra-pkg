#!/bin/sh
# RPM erase and Debian remove. During an upgrade both commands must stay available.
case "${1:-}" in 0|remove) ;; *) exit 0 ;; esac
if [ -d /run/systemd/system ] && command -v systemctl >/dev/null 2>&1; then
    # wg-quick@.service instances may be started independently of the target.
    systemctl stop 'wg-quick@*.service' wg-quick.target || :
    # list-unit-files can omit enabled instances of a template.
    for link in /etc/systemd/system/*.wants/wg-quick@?*.service; do
        [ -L "$link" ] || continue
        case "$(readlink "$link")" in
            */wg-quick@.service) systemctl --no-reload disable "${link##*/}" || : ;;
        esac
    done
fi
