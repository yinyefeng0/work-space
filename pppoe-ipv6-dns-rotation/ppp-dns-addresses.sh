#!/bin/sh
# Recreate the extra local DNS addresses after host/container/network restarts.
set -eu
PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/sbin:/usr/bin:/bin
changed=0
for address in 30.0.0.30 30.0.0.40; do
    if ! ip -4 -o addr show dev wan | grep -Fq " $address/32 "; then
        ip -4 addr replace "$address/32" dev wan
        changed=1
    fi
done
for address in 2010::3 2010::4; do
    if ! ip -6 -o addr show dev wan | grep -Fq " $address/128 "; then
        ip -6 addr replace "$address/128" dev wan nodad
        changed=1
    fi
done
if [ "$changed" -eq 1 ]; then
    # Reopen BIND listeners immediately rather than waiting for its interface scan.
    rndc reconfig
fi
