#!/bin/bash
set -euo pipefail

for service in named dnsmasq pppoe-server aftr radvd dibbler-server pptpd; do
    pgrep -x "$service" >/dev/null
done

for ip in 20.0.0.11 20.0.0.20 20.0.0.30 20.0.0.40 fd42:21:10::1 fd42:21:10::2 fd42:21:10::3 fd42:21:10::4; do
    test "$(dig +short +time=1 +tries=1 "@$ip" aftr.fortest6.com AAAA)" = fd42:21:40::2
done

ip -4 route get 20.0.0.50 | grep -Fq ' dev aftr0 '
ip -6 route get fd42:21:40::2 | grep -Fq ' dev aftr0 '
listeners=$(ss -lunp)
grep -Eq ':67[[:space:]].*dnsmasq' <<<"$listeners"
grep -Eq ':547[[:space:]].*dibbler-server' <<<"$listeners"
