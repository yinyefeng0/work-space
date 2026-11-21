#!/bin/bash
set -Eeuo pipefail

deploy_dir=$(cd -- "$(dirname -- "$0")" && pwd)
image=ubuntu22-network-sync:20261121
active=accel-ppp-lab
previous=ubuntu22
isolated=accel-ppp-lab-isolated
stage=ubuntu22-network-stage
next=ubuntu22-network-next

wait_healthy() {
    local name=$1
    for ((attempt=0; attempt<30; attempt++)); do
        if [[ $(docker inspect -f '{{.State.Running}}' "$name") != true ]]; then
            break
        fi
        if docker exec "$name" /opt/network-migration/host-health.sh; then
            return 0
        fi
        sleep 1
    done
    docker logs --tail 35 "$name" >&2
    return 1
}

create_candidate() {
    docker create --name "$1" --network "$2" --privileged --init \
        --hostname "$(docker inspect -f '{{.Config.Hostname}}' "$previous")" \
        --restart=no --log-opt max-size=10m --log-opt max-file=3 \
        --mount "type=bind,src=$deploy_dir/host-services.sh,dst=/opt/network-migration/host-services.sh,readonly" \
        --mount "type=bind,src=$deploy_dir/host-health.sh,dst=/opt/network-migration/host-health.sh,readonly" \
        --health-cmd=/opt/network-migration/host-health.sh --health-interval=15s \
        --health-timeout=12s --health-start-period=30s \
        --entrypoint /opt/network-migration/host-services.sh "$image" "$3"
    docker cp -a - "$1":/ < "$deploy_dir/network.tar"
}

rollback() {
    local network
    network=$(docker inspect -f '{{.HostConfig.NetworkMode}}' "$active" 2>/dev/null || true)
    if [[ $network == host ]]; then
        docker stop -t 5 "$active" || return 1
        docker rename "$active" "$next" || return 1
    fi
    if [[ $(docker inspect -f '{{.State.Running}}' "$previous") != true ]]; then
        docker start "$previous" || return 1
        docker exec -i "$previous" /bin/bash -s -- rollback < "$deploy_dir/host-services.sh" || return 1
    fi
    docker exec -i "$previous" /bin/bash -s < "$deploy_dir/host-health.sh" || return 1
    if docker inspect "$isolated" >/dev/null 2>&1; then
        docker rename "$isolated" "$active" || return 1
        docker start "$active" || return 1
    fi
    echo "Restored $previous and verified services"
}

case "${1:-}" in
    build)
        umask 077
        context="$deploy_dir/portable-build"
        install -d -m 0700 "$context"
        cat > "$context/Dockerfile" <<'DOCKERFILE'
FROM accel-ppp-lab:1.14.0-20261121
RUN apt-get update && apt-get install -y --no-install-recommends \
    libc6-i386 libstdc++6 radvd pptpd net-tools psmisc kmod && \
    rm -rf /var/lib/apt/lists/* /etc/ppp /etc/bind /etc/dnsmasq.d
DOCKERFILE
        docker build --network=host --tag "$image" "$context"
        ;;
    sync)
        umask 077
        docker exec -i "$previous" /bin/bash -s < "$deploy_dir/host-sync-archive.sh" > "$deploy_dir/network.tar.new"
        mv "$deploy_dir/network.tar.new" "$deploy_dir/network.tar"
        ;;
    stage)
        create_candidate "$stage" none stage
        docker start "$stage"
        wait_healthy "$stage"
        docker exec -i "$stage" /bin/bash -s < "$deploy_dir/host-config-manifest.sh" > "$deploy_dir/stage.manifest"
        docker exec -i "$previous" /bin/bash -s < "$deploy_dir/host-config-manifest.sh" > "$deploy_dir/source.manifest"
        cmp -s "$deploy_dir/source.manifest" "$deploy_dir/stage.manifest"
        docker inspect -f '{{.Image}}' "$stage" > "$deploy_dir/staged-image"
        ;;
    cutover)
        test "$(docker inspect -f '{{.State.Running}}' "$previous")" = true
        test "$(docker inspect -f '{{.HostConfig.NetworkMode}}' "$active")" = none
        test "$(docker image inspect -f '{{.Id}}' "$image")" = "$(cat "$deploy_dir/staged-image")"
        if docker inspect "$isolated" >/dev/null 2>&1; then
            echo "Container name $isolated already exists" >&2
            exit 1
        fi
        docker exec -i "$previous" /bin/bash -s < "$deploy_dir/host-health.sh"
        docker exec -i "$previous" /bin/bash -s < "$deploy_dir/host-config-manifest.sh" > "$deploy_dir/source.manifest"
        if ! cmp -s "$deploy_dir/source.manifest" "$deploy_dir/stage.manifest"; then
            echo "The source configuration changed after staging" >&2
            exit 1
        fi
        create_candidate "$next" host serve
        trap 'result=$?; if [[ $result != 0 ]]; then
            echo "Cutover failed, restoring the previous service" >&2
            rollback || echo "Rollback requires manual attention" >&2
        fi; exit "$result"' EXIT
        docker stop -t 5 "$active"
        docker rename "$active" "$isolated"
        docker rename "$next" "$active"
        docker stop -t 5 "$previous"
        docker start "$active"
        wait_healthy "$active"
        docker update --restart unless-stopped "$active"
        trap - EXIT
        docker ps --format '{{.Names}} {{.Status}}'
        ;;
    rollback)
        rollback
        ;;
    *) echo "Usage: $0 build|sync|stage|cutover|rollback" >&2; exit 2 ;;
esac
