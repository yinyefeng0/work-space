#!/bin/bash
set -euo pipefail

cd /
find etc/ppp etc/bind etc/aftr/conf etc/dibbler etc/dnsmasq.d \
    -type f ! -name '*.jnl' ! -name '*.lock' \
    ! -path etc/dibbler/server.conf -print0 |
    sort -z | xargs -0 -r sha256sum

sha256sum etc/dnsmasq.conf etc/radvd.ppp.conf etc/pptpd.conf \
    usr/local/sbin/ppp-dns-addresses.sh usr/local/sbin/ppp-dns-rotate.py \
    usr/local/sbin/pppoe-rpz-mac.py usr/local/lib/pppd/ppp-dns-ipcp.so \
    etc/aftr/aftr usr/local/sbin/dibbler-server

# PPP interface blocks are rebuilt on dial-up. Compare the durable WAN blocks.
for config in etc/dibbler/server.conf etc/radvd.conf; do
    digest=$(awk '
        /^# BEGIN PPP_IFACE / { skip=1; next }
        /^# END PPP_IFACE / { skip=0; next }
        !skip { lines[++count]=$0 }
        END {
            while (count && lines[count] ~ /^[[:space:]]*$/) count--
            for(i=1; i<=count; i++) print lines[i]
        }' "$config" | sha256sum)
    printf '%s  %s\n' "${digest%% *}" "$config"
done
