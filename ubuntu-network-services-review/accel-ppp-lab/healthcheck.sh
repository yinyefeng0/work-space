#!/bin/sh
set -eu
accel-cmd -H 127.0.0.1 -p 2001 show stat >/dev/null
test "$(dig +short +time=2 +tries=1 @198.18.250.53 probe.lab.test A)" = 198.18.250.1
test "$(dig +short +time=2 +tries=1 @fd42:250:53::1 probe.lab.test AAAA)" = fd42:250::1
test -s /run/dnsmasq.pid
kill -0 "$(cat /run/dnsmasq.pid)"
