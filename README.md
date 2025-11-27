# Sentry Self-Hosted on Railway

This repo packages the minimum Sentry self-hosted stack for Railway with private networking and a native Railway bucket for filestore/nodestore (no shared host volumes or SeaweedFS).

## Services
- Core: `sentry-web`, `sentry-worker`, `sentry-cron`, `relay`, `nginx`
- Data: `postgres`, `redis`, `kafka`, `clickhouse`, `memcached`
- Snuba: `snuba-api`, `snuba-consumers`
- Support: `symbolicator`

Each service has its own `railway.json` and optional volume in `railway.toml`. Private communication uses `${{ RAILWAY_PRIVATE_DOMAIN }}`.

## Storage (Railway bucket)
`railway.toml` maps Sentry S3 settings to the bucket plugin: `${{ Bucket.ENDPOINT }}`, `${{ Bucket.ACCESS_KEY_ID }}`, `${{ Bucket.SECRET_ACCESS_KEY }}`, `${{ Bucket.NAME }}`, `${{ Bucket.REGION }}`. Sentry’s `filestore` and `nodestore` both point at that bucket via `sentry/sentry.conf.py`.

## Deploying as a Railway template
1) Push this repo to GitHub and create a Railway template from it.  
2) Railway will detect each service via `services/*/railway.json`. Set the service root when prompted.  
3) In template variables, wire the bucket plugin and set:
   - `POSTGRES_*` (defaults in `railway.toml`)
   - `SENTRY_SECRET_KEY=${{ secret(64) }}`
   - `SENTRY_PUBLIC_URL` (public URL you will expose on the `nginx` service)
   - Mail host if you plan to send email (`MAIL_DOMAIN` in `railway.toml`).
4) Enable persistent storage for the stateful services listed in `railway.toml` (postgres, redis, kafka data/log, clickhouse data/log, relay creds, symbolicator cache).

## Config baked into images
- `sentry/Dockerfile` + `sentry/sentry.conf.py` (env-driven, S3, private networking)
- `clickhouse/Dockerfile` + `clickhouse/config.xml`
- `symbolicator/Dockerfile` + `symbolicator/config.yml`
- `nginx/Dockerfile` + `nginx/nginx.conf` (envsubst templated)

## Health and runtime notes
- Dockerfile health checks are included for postgres, redis, kafka. Others rely on Railway restart policies in `railway.json`.
- Relay generates credentials on first boot and stores them on its own volume.
- Snuba consumers run errors + outcomes + replacer for a minimal viable ingest/search loop.
