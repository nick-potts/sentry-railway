ARG SENTRY_IMAGE=ghcr.io/getsentry/sentry:nightly
FROM ${SENTRY_IMAGE}

# Add S3 nodestore backend used for both filestore and nodestore S3 access.
RUN pip install --no-cache-dir https://github.com/stayallive/sentry-nodestore-s3/archive/main.zip

# Drop in our env-driven config.
COPY sentry.conf.py /etc/sentry/sentry.conf.py

# Keep SENTRY_CONF explicit so downstream services pick up the right path.
ENV SENTRY_CONF=/etc/sentry
