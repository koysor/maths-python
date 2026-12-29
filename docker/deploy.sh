#!/usr/bin/env bash
# Run on the EC2 host by .github/workflows/deploy-ec2.yml:
#
#   deploy.sh deploy|check|rollback <commit SHA>
#
# The workflow runs a copy taken from the commit being deployed, so a rollback
# that moves the checkout cannot change the script while it is running.
set -euo pipefail

REPO_DIR=$HOME/maths-python
# "<SHA being deployed> <commit deployed before it>", once containers can change
STATE=$HOME/.deploy-maths-python
IMAGE=ghcr.io/koysor/maths-python

compose() { docker-compose -f docker-compose.prod.yml "$@"; }

# One deploy at a time on this host, whichever repository it comes from, so one
# cannot prune images another has pulled but not yet started
lock() {
    exec 9>"$HOME/.deploy.lock"
    flock -w 900 9
}

deploy() {
    local sha=$1 previous container running="" tag
    lock
    rm -f "$STATE"
    cd "$REPO_DIR"
    previous=$(git rev-parse HEAD)

    # Note the image the app is running, to roll back to
    cd docker
    container=$(compose ps -q maths-python 2>/dev/null) || container=""
    if [ -n "$container" ]; then
        running=$(docker inspect -f '{{.Image}}' "$container")
    fi

    cd "$REPO_DIR"
    git reset --hard "$sha"
    cd docker
    export IMAGE_TAG=$sha

    # The app keeps running until the new image is on the host, so a failed
    # pull leaves it up.  Only containers of the legacy 'docker' project and
    # the standalone container are stopped here, as they would hold the port.
    docker-compose -p docker -f docker-compose.prod.yml down --remove-orphans 2>/dev/null || true

    # Free disk space: drop the tags of earlier deploys (the running image
    # cannot be removed) and anything left dangling
    for tag in $(docker images --format '{{.Tag}}' "$IMAGE"); do
        docker rmi "$IMAGE:$tag" >/dev/null 2>&1 || true
    done
    docker system prune -f || true

    # Tag after cleaning, which would otherwise remove it
    if [ -n "$running" ]; then
        docker tag "$running" "$IMAGE:rollback"
    fi

    docker pull "$IMAGE:$sha"

    # From here the running container changes
    if [ -n "$running" ]; then
        echo "$sha $previous" >"$STATE"
    fi
    compose up -d --remove-orphans
}

check() {
    local attempt
    cd "$REPO_DIR/docker"
    for attempt in $(seq 1 20); do
        if compose exec -T maths-python curl -f http://localhost:8501/maths/_stcore/health >/dev/null 2>&1; then
            echo "Maths Python OK"
            return 0
        fi
        sleep 3
    done
    echo "Unhealthy after $attempt attempts"
    compose logs --tail 50 || true
    return 1
}

rollback() {
    local sha=$1 deployed="" previous=""
    lock
    if [ -f "$STATE" ]; then
        read -r deployed previous <"$STATE"
    fi
    if [ "$deployed" != "$sha" ]; then
        echo "The container was not changed, or there is nothing to roll back to"
        return 0
    fi
    echo "Rolling back to $previous"
    cd "$REPO_DIR"
    git reset --hard "$previous"
    cd docker
    export IMAGE_TAG=rollback
    # An earlier compose file names "latest" rather than IMAGE_TAG
    docker tag "$IMAGE:rollback" "$IMAGE:latest"
    compose up -d --remove-orphans
    check
}

case "${1:-}" in
deploy | check | rollback) "$1" "${2:?commit SHA}" ;;
*)
    echo "usage: $0 deploy|check|rollback <commit SHA>" >&2
    exit 2
    ;;
esac
