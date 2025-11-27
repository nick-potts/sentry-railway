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

export CLICKHOUSE_HOST="${CLICKHOUSE_HOST:-$(host_from clickhouse)}"
export REDIS_HOST="${REDIS_HOST:-$(host_from redis)}"
export DEFAULT_BROKERS="${DEFAULT_BROKERS:-$(host_from kafka):9092}"
export SNUBA_SETTINGS="${SNUBA_SETTINGS:-self_hosted}"
export UWSGI_DISABLE_LOGGING="${UWSGI_DISABLE_LOGGING:-true}"

exec /docker-entrypoint.sh api
