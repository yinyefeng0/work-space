#!/bin/bash
set -Eeuo pipefail
cd -- "$(dirname -- "$0")"
umask 077

image=accel-ppp-cutover:1.14.0-20261121
live=accel-ppp-lab
legacy=accel-ppp-lab-legacy
stage=accel-ppp-production-stage
next=accel-ppp-production-next
watch=ipv6-dibbler-watch.service

healthy() {
    docker exec "$1" ipv6 all status || return 1
    docker exec "$1" sh -ec '
        ! pgrep -x pppoe-server
        for process in accel-pppd dibbler-server radvd named aftr dnsmasq; do
            pgrep -x "$process" >/dev/null
        done
        accel-cmd show stat | grep -q "^pppoe:"
        test "$(dig +short +time=1 +tries=1 @30.0.0.10 aftr.fortest6.com AAAA)" = 2040::2
        test "$(dig +short +time=1 +tries=1 @2010::1 aftr.fortest6.com AAAA)" = 2040::2
        ip -4 route get 30.0.0.50 | grep -Fq " dev aftr0 "
    '
}

wait_healthy() {
    for ((i=0; i<25; i++)); do
        if healthy "$1"; then
            return 0
        fi
        if [[ $(docker inspect -f '{{.State.Running}}' "$1") != true ]]; then
            break
        fi
        sleep 1
    done
    docker logs --tail 50 "$1" >&2
    return 1
}

create() {
    local name=$1 network=$2 mode=$3
    docker exec -i "$live" /bin/bash -s < host-sync-archive.sh > network.tar.new
    mv network.tar.new network.tar
    docker create --name "$name" --network "$network" --privileged --init \
        --hostname "$(docker inspect -f '{{.Config.Hostname}}' "$live")" \
        --restart=no --log-opt max-size=10m --log-opt max-file=3 \
        --health-cmd='/usr/local/bin/ipv6 all status >/dev/null && pgrep -x accel-pppd >/dev/null' \
        --health-start-period=20s --health-interval=15s --health-timeout=10s \
        "$image" "$mode"
    docker cp -a - "$name":/ < network.tar
    docker cp -a ppp-dns-rotate.py "$name":/usr/local/sbin/ppp-dns-rotate.py
    docker cp -a ipv6 "$name":/usr/local/bin/ipv6
    docker cp -a ipv6_clients.py "$name":/usr/local/lib/ipv6-service-control/ipv6_clients.py
}

rollback() {
    if docker inspect "$legacy" >/dev/null 2>&1; then
        if docker inspect "$live" >/dev/null 2>&1; then
            docker stop -t 5 "$live" || return 1
            docker rename "$live" "$next" || return 1
        fi
        docker rename "$legacy" "$live" || return 1
        docker start "$live" || return 1
        docker exec "$live" ipv6 all status || return 1
    fi
    systemctl start "$watch"
}

case "${1:-}" in
    stage)
        create "$stage" none stage
        docker start "$stage"
        wait_healthy "$stage"
        ;;
    cutover)
        test -f smoke.pass
        test "$(cat smoke.pass)" = "$(docker image inspect -f '{{.Id}}' "$image")"
        test "$(docker inspect -f '{{.State.Running}}' "$live")" = true
        ! docker inspect "$legacy" >/dev/null 2>&1
        docker exec "$live" ipv6 all status
        create "$next" host serve
        trap 'result=$?; if ((result)); then echo "Cutover failed; restoring legacy" >&2; rollback; fi; exit "$result"' EXIT
        systemctl stop "$watch"
        docker rename "$live" "$legacy"
        docker stop -t 7 "$legacy"
        docker rename "$next" "$live"
        docker cp "$legacy":/var/lib/dibbler/ppp-dns-rotation.json - |
            docker cp -a - "$live":/var/lib/dibbler/
        docker start "$live"
        wait_healthy "$live"
        docker update --restart unless-stopped "$live"
        systemctl start "$watch"
        trap - EXIT
        ;;
    rollback)
        systemctl stop "$watch"
        rollback
        ;;
    *) echo "Usage: $0 stage|cutover|rollback" >&2; exit 2 ;;
esac
