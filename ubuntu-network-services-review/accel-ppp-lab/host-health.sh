#!/bin/bash
set -euo pipefail

for service in named dnsmasq pppoe-server aftr radvd dibbler-server pptpd; do
    pgrep -x "$service" >/dev/null
done

for ip in 30.0.0.10 30.0.0.20 30.0.0.30 30.0.0.40 2010::1 2010::2 2010::3 2010::4; do
    test "$(dig +short +time=1 +tries=1 "@$ip" aftr.fortest6.com AAAA)" = 2040::2
done

ip -4 route get 30.0.0.50 | grep -Fq ' dev aftr0 '
ip -6 route get 2040::2 | grep -Fq ' dev aftr0 '
listeners=$(ss -lunp)
grep -Eq ':67[[:space:]].*dnsmasq' <<<"$listeners"
grep -Eq ':547[[:space:]].*dibbler-server' <<<"$listeners"
