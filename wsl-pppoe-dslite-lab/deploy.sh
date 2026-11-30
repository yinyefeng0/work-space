#!/usr/bin/env bash
set -Eeuo pipefail

mode=${1:-}
case "$mode" in
    stage) network=none ;;
    serve) network=host ;;
    *) echo "Usage: sudo bash deploy.sh stage|serve" >&2; exit 2 ;;
esac

if (( EUID != 0 )); then
    echo "Run this script with sudo inside WSL." >&2
    exit 1
fi

cd -- "$(dirname -- "$0")"
sha256sum --quiet -c SHA256SUMS
[[ $(dpkg --print-architecture) == amd64 ]]

image=ubuntu22-network-sync:20261121
image_id=sha256:c19550c64c07a5569d120c460cdeea6f6503f42d057cd7cb4d8c3e923a5dd90a
name=wsl-pppoe-dslite-$mode
label=org.local.wsl-pppoe-dslite-lab.mode
state_dir=/var/lib/wsl-pppoe-dslite-lab/$mode

if ! command -v docker >/dev/null; then
    DEBIAN_FRONTEND=noninteractive apt-get install -y --no-download --no-install-recommends "$PWD"/offline/*.deb
fi
systemctl enable --now docker
if ! docker image inspect "$image" >/dev/null 2>&1; then
    docker image load --input artifacts/ubuntu22-network-sync-20261121.tar.gz
fi
if [[ $(docker image inspect -f '{{.Id}}' "$image") != "$image_id" ]]; then
    echo "The local image tag points to a different image ID." >&2
    exit 1
fi

if [[ $mode == serve ]]; then
    if [[ $(wslinfo --networking-mode) != bridged ]]; then
        echo "Apply the dedicated Windows bridge configuration before starting serve." >&2
        exit 1
    fi
    for unit in systemd/*.service; do
        target=/etc/systemd/system/${unit##*/}
        if [[ -e $target ]] && ! cmp -s "$unit" "$target"; then
            echo "Review the existing $target before replacing it." >&2
            exit 1
        fi
        if [[ ! -e $target ]]; then
            install -m 0644 "$unit" "$target"
        fi
    done
    systemctl daemon-reload
    systemctl enable --now wsl-server-direct.service wsl-pppoe-windows-forward.service
fi

modprobe pppoe
if docker container inspect "$name" >/dev/null 2>&1; then
    existing=$(docker inspect -f "{{.Image}} {{.HostConfig.NetworkMode}} {{index .Config.Labels \"$label\"}}" "$name")
    if [[ $existing != "$image_id $network $mode" ]]; then
        echo "A different container named $name is already present." >&2
        exit 1
    fi
    docker start "$name"
else
    if [[ $mode == serve ]] && ip link show dev aftr0 >/dev/null 2>&1; then
        echo "aftr0 is already active. Stop the existing local AFTR container before starting a second host deployment." >&2
        exit 1
    fi
    install -d -m 0700 "$state_dir"
    install -m 0755 config/host-services.sh config/host-health.sh "$state_dir/"
    python3 make-secrets.py "$state_dir"
    docker create --name "$name" --hostname tplink-B250-HD3 --label "$label=$mode" \
        --network "$network" --privileged --init \
        --log-opt max-size=10m --log-opt max-file=3 \
        --health-cmd /opt/network-migration/host-health.sh \
        --health-interval 10s --health-timeout 12s --health-start-period 30s \
        --mount "type=bind,src=$state_dir/host-services.sh,dst=/opt/network-migration/host-services.sh,readonly" \
        --mount "type=bind,src=$state_dir/host-health.sh,dst=/opt/network-migration/host-health.sh,readonly" \
        --entrypoint /opt/network-migration/host-services.sh "$image" "$mode"
    if ! (gzip -dc config/runtime.tar.gz | docker cp -a - "$name":/) ||
        ! docker cp -a - "$name":/ < "$state_dir/secrets.tar"; then
        docker rm "$name" >/dev/null
        exit 1
    fi
    docker start "$name"
fi

for ((attempt=0; attempt<55; attempt++)); do
    status=$(docker inspect -f '{{.State.Status}} {{.State.Health.Status}}' "$name")
    if [[ $status == 'running healthy' ]]; then
        if [[ $mode == serve ]]; then
            docker update --restart unless-stopped "$name" >/dev/null
        fi
        echo "$name is healthy. View the lab login with sudo cat $state_dir/pppoe-login.txt"
        exit 0
    fi
    if [[ $status != 'running '* || $status == 'running unhealthy' ]]; then
        break
    fi
    sleep 1
done
docker logs --tail 40 "$name" >&2
exit 1
