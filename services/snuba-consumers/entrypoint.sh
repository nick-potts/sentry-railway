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

snuba consumer --storage errors --consumer-group snuba-consumers --auto-offset-reset=latest --max-batch-time-ms 750 --no-strict-offset-reset --health-check-file /tmp/health.txt &
snuba consumer --storage outcomes_raw --consumer-group snuba-consumers --auto-offset-reset=earliest --max-batch-time-ms 750 --no-strict-offset-reset --health-check-file /tmp/health.txt &
snuba replacer --storage errors --auto-offset-reset=latest --no-strict-offset-reset &

wait -n
