#!/usr/bin/env bash
# Run only on an ephemeral CI runner. No host sockets, ports or production data.
set -euo pipefail
[[ "${GITHUB_ACTIONS:-}" == true ]] || exit 2
prefix="quo-$(openssl rand -hex 8)"
network="$prefix-net"
volume="$prefix-jobs"
cleanup() {
  if [[ "$?" != 0 ]]; then
    # Print bounded classifications only, never raw container logs or payloads.
    docker logs "$prefix-worker" 2>&1 | grep -Eo 'conversion rejected: [A-Za-z]+( errno=[0-9]+)? phase=[a-z_]+' | tail -3 || true
    docker logs "$prefix-api" 2>&1 | grep -Eo 'visual export worker failed [0-9]+ stage=[a-z_]+' | tail -3 || true
  fi
  docker rm -fv "$prefix-client" "$prefix-api" "$prefix-worker" "$prefix-db" >/dev/null 2>&1 || true
  docker volume rm "$volume" >/dev/null
  docker network rm "$network" >/dev/null
}
docker network create --internal "$network" >/dev/null
trap cleanup EXIT
docker volume create "$volume" >/dev/null
export POSTGRES_PASSWORD ADMIN_PASSWORD AUTH_SECRET QUORIVIO_WORKER_TOKEN DATABASE_URL
POSTGRES_PASSWORD="$(openssl rand -hex 32)"
ADMIN_PASSWORD="$(openssl rand -hex 32)"
AUTH_SECRET="$(openssl rand -hex 32)"
QUORIVIO_WORKER_TOKEN="$(openssl rand -hex 32)"
DATABASE_URL="postgres://postgres:$POSTGRES_PASSWORD@db:5432/postgres"
export ADMIN_EMAIL=export-ci@example.invalid
docker run -d --name "$prefix-db" --network "$network" --network-alias db \
  -e POSTGRES_PASSWORD postgres:18-alpine >/dev/null
for _ in {1..60}; do
  if docker exec "$prefix-db" pg_isready -h 127.0.0.1 -U postgres >/dev/null; then break; fi
  sleep 1
done
docker exec "$prefix-db" pg_isready -h 127.0.0.1 -U postgres
isolated=(--read-only --security-opt no-new-privileges --tmpfs /tmp:rw,nosuid,nodev,size=256m)
shared=(--network "$network" --mount "type=volume,src=$volume,dst=/conversions" -e QUORIVIO_WORKER_TOKEN)
# The converter image owns /conversions as UID 1000 and seeds the new volume.
docker run -d --name "$prefix-worker" "${isolated[@]}" "${shared[@]}" \
  --network-alias converter --pids-limit 256 --memory 2g --cpus 2 \
  -e QUORIVIO_CAPTURE_BASE_URL=http://quorivio-api:8080 quorivio-converter:gate >/dev/null
docker run -d --name "$prefix-api" "${isolated[@]}" "${shared[@]}" \
  --network-alias quorivio-api -e ADMIN_EMAIL -e ADMIN_PASSWORD -e AUTH_SECRET -e DATABASE_URL \
  -e PUBLIC_BASE_URL=http://127.0.0.1:8080 -e QUORIVIO_ENABLE_CONVERTER=true \
  -e QUORIVIO_CONVERTER_WORKER_URL=http://converter:8099 \
  -e QUORIVIO_ASSET_DIR=/tmp/assets quorivio:gate >/dev/null
# Independent test client on the API loopback. No DB credentials or worker token.
docker run --rm --name "$prefix-client" "${isolated[@]}" --network "container:$prefix-api" \
  --mount "type=bind,src=$PWD/tools,dst=/checks,readonly" \
  -e ADMIN_EMAIL -e ADMIN_PASSWORD -e QUORIVIO_EXPORT_SMOKE_URL=http://127.0.0.1:8080 \
  quorivio-converter:gate python3 -B /checks/ci_authenticated_exports.py
docker exec "$prefix-worker" python3 -c '
import pathlib, time
for _ in range(50):
    if not any(pathlib.Path("/conversions").iterdir()):
        print("PASS private conversion volume empty")
        break
    time.sleep(.1)
else:
    raise SystemExit("Export workspace leaked")
'
