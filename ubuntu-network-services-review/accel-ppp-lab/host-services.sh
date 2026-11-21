#!/bin/bash
set -euo pipefail
export PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/sbin:/usr/bin:/bin

mode=${1:-serve}
access=${LAB_ACCESS:-legacy}
case "$mode" in
    stage)
        # Docker starts this test with --network none.
        test "$(ls /sys/class/net)" = lo
        ip link add wan type bridge
        ip link set wan address 02:ac:22:25:00:01
        ip link add stage-lan type veth peer name stage-peer
        ip link set stage-lan master wan
        ip link set stage-lan up
        ip link set stage-peer up
        ip link add control type bridge
        ip link set wan up
        ip -6 addr add fe80::ac:22:2500:1/64 dev wan nodad
        ip link set control up
        ip addr add 192.168.250.20/24 dev control
        sysctl -qw net.ipv6.conf.all.forwarding=1
        ;;
    serve|rollback)
        ip -4 -o addr show dev control | grep -Fq ' 192.168.250.20/24 '
        test "$(cat /proc/sys/net/ipv4/ip_forward)" = 1
        test "$(cat /proc/sys/net/ipv6/conf/all/forwarding)" = 1
        ;;
    *) exit 2 ;;
esac

for service in named dnsmasq pppoe-server accel-pppd aftr radvd dibbler-server pptpd; do
    if pgrep -x "$service" >/dev/null; then
        echo "$service is already running in this container" >&2
        exit 1
    fi
done

ensure_address() {
    local family=$1 address=$2
    if ! ip "$family" -o addr show dev wan | grep -Fq " $address "; then
        if [[ "$family" == -6 ]]; then
            ip -6 addr add "$address" dev wan nodad
        else
            ip -4 addr add "$address" dev wan
        fi
    fi
}

# The host namespace retains WAN configuration when Docker switches containers.
# Restore these service addresses if Docker starts after an interface reset.
for address in 30.0.0.10/24 30.0.0.20/24 30.0.0.30/32 30.0.0.40/32; do
    ensure_address -4 "$address"
done
for address in 2010::1/64 2010::2/64 2010::3/128 2010::4/128 3000::1/64; do
    ensure_address -6 "$address"
done

# Stale files from the snapshot contain PIDs and interface indexes of old sessions.
# Keep the DUID, DHCP leases, DNS journals and DNS rotation state.
rm -f /run/named/named.pid /run/dnsmasq.pid /run/radvd/radvd.pid /run/radvd.pid \
    /run/pptpd.pid /run/ppp[0-9]*.pid /run/ptp-test0.pid /run/pppd2.tdb \
    /run/ppp-dibbler-sync.fingerprint* /var/lib/dibbler/server.pid
install -d -m 0775 -o root -g bind /run/named
install -d -m 0755 /var/log/dibbler
if [[ $mode != rollback ]]; then
    chgrp -R bind /etc/bind /var/cache/bind /var/lib/bind
    chgrp dip /etc/ppp /etc/ppp/peers
fi

named-checkconf -j -z >/dev/null
dnsmasq --test
if [[ $access == accel ]]; then
    /usr/local/sbin/prepare-accel
else
    IPV6_SYNC_PREPARE=dibbler /etc/ppp/ppp-dibbler-sync.sh
    IPV6_SYNC_PREPARE=radvd /etc/ppp/ppp-dibbler-sync.sh
fi
radvd --configtest

if ip link show dev aftr0 >/dev/null 2>&1; then
    echo 'aftr0 already exists. Check for a running AFTR before teardown.' >&2
    exit 1
fi

/usr/sbin/named
/etc/aftr/aftr -d aftr0 -c /etc/aftr/conf/aftr.conf -s /etc/aftr/conf/aftr-script.linux
/usr/sbin/dnsmasq
if [[ ! -e /var/lib/ipv6-service-control/dibbler.disabled ]]; then
    /usr/local/sbin/dibbler-server start
fi
if [[ ! -e /var/lib/ipv6-service-control/radvd.disabled ]]; then
    /etc/init.d/radvd start
fi
if [[ $access == accel ]]; then
    /usr/sbin/accel-pppd -d -c /etc/accel-ppp/production.conf
else
    /usr/sbin/pppoe-server -I wan -L 31.0.0.20 -R 31.0.0.30
fi
/usr/sbin/pptpd

if [[ $mode == rollback ]]; then
    exit 0
fi

trap 'exit 0' TERM INT
while true; do
    sleep 3600 &
    wait "$!"
done
