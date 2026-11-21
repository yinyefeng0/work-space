#!/bin/bash
set -euo pipefail
cd /

control_files=()
if [[ -f usr/local/bin/ipv6 && -f usr/local/lib/ipv6-service-control/ipv6_clients.py ]]; then
    control_files=(usr/local/bin/ipv6 usr/local/lib/ipv6-service-control/ipv6_clients.py)
fi
if [[ -f etc/accel-ppp/production.conf ]]; then
    control_files+=(etc/accel-ppp/production.conf)
fi
if [[ -f usr/local/lib/ipv6-service-control/dhcpv6_models.py ]]; then
    control_files+=(usr/local/lib/ipv6-service-control/dhcpv6_models.py)
fi

tar --numeric-owner --format=posix -cf - \
    etc/ppp etc/aftr etc/bind etc/dibbler etc/dnsmasq.conf etc/dnsmasq.d \
    etc/radvd.conf etc/radvd.ppp.conf etc/pptpd.conf \
    etc/default/dnsmasq etc/default/named etc/{hosts.allow,hosts.deny} \
    usr/local/lib/pppd \
    usr/local/sbin/{dibbler-server,ppp-dns-addresses.sh,ppp-dns-rotate.py,pppoe-rpz-mac.py} \
    var/cache/bind var/lib/bind var/lib/ipv6-service-control \
    var/lib/misc/dnsmasq.leases \
    var/lib/dibbler/{server-duid,server-AddrMgr.xml,server-cache.xml,ppp-dns-rotation.json} \
    "${control_files[@]}"
