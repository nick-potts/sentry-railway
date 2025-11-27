FROM altinity/clickhouse-server:25.3.6.10034.altinitystable

# Minimal config tuned for Sentry and env-driven memory cap.
COPY config.xml /etc/clickhouse-server/config.d/sentry.xml
