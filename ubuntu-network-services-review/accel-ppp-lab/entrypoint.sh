#!/bin/bash
set -euo pipefail
# No host device is ever attached here. lab0 exists only inside this container.
ip link add lab0 type bridge
ip link set lab0 address 02:ac:25:00:00:01
ip link set lab0 up
ip addr add 198.18.250.1/24 dev lab0
for a in 198.18.250.53 198.18.250.54; do ip addr add "$a/32" dev lo; done
for a in fd42:250::1 fd42:250:53::1 fd42:250:54::1; do ip -6 addr add "$a/128" dev lo; done
mkdir -p /run/named /var/cache/bind /var/lib/misc /var/log/accel-ppp
chown bind:bind /run/named /var/cache/bind
test -s /run/lab-secrets/chap-secrets
named-checkconf -z /etc/lab/named.conf
dnsmasq --test --conf-file=/etc/lab/dnsmasq.conf
pids=()
cleanup() { trap - TERM INT EXIT; kill "${pids[@]}" 2>/dev/null || true; wait || true; }
trap cleanup TERM INT EXIT
named -g -u bind -c /etc/lab/named.conf -n 1 & pids+=("$!")
dnsmasq --keep-in-foreground --conf-file=/etc/lab/dnsmasq.conf & pids+=("$!")
accel-pppd -c /etc/lab/accel-ppp.conf & pids+=("$!")
set +e
wait -n "${pids[@]}"
exit 1
