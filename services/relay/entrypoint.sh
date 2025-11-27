#!/usr/bin/env bash
set -euo pipefail

host_from() {
  local name=$1
  if [[ -n "${RAILWAY_PRIVATE_DOMAIN:-}" ]]; then
    echo "${name}.${RAILWAY_PRIVATE_DOMAIN}"
  else
    echo "${name}"
  fi
}

WORKDIR=${WORKDIR:-/work}
mkdir -p "${WORKDIR}/.relay"
cd "${WORKDIR}"

relay_host="${RELAY_HOST:-0.0.0.0}"
relay_port="${RELAY_PORT:-3000}"
redis_host="${RELAY_REDIS_HOST:-$(host_from redis)}"
redis_port="${RELAY_REDIS_PORT:-6379}"
kafka_brokers="${RELAY_KAFKA_BROKERS:-$(host_from kafka):9092}"
upstream="${RELAY_UPSTREAM_URL:-http://$(host_from sentry-web):9000/}"

# Create credentials on first boot so Relay can register with Sentry.
if [[ ! -f "${WORKDIR}/.relay/credentials.json" ]]; then
  relay credentials generate --stdout > "${WORKDIR}/.relay/credentials.json"
fi

cat > "${WORKDIR}/.relay/config.yml" <<EOF
relay:
  mode: managed
  upstream: "${upstream}"
  host: "${relay_host}"
  port: ${relay_port}
logging:
  level: "${RELAY_LOG_LEVEL:-info}"
processing:
  enabled: ${RELAY_PROCESSING:-true}
  kafka_config:
    - { name: "bootstrap.servers", value: "${kafka_brokers}" }
    - { name: "message.max.bytes", value: ${RELAY_KAFKA_MESSAGE_MAX_BYTES:-50000000} }
  redis: "redis://${redis_host}:${redis_port}"
  geoip_path: "/geoip/GeoLite2-City.mmdb"
EOF

exec /docker-entrypoint.sh run
