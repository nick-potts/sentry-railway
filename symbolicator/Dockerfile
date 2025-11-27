ARG SYMBOLICATOR_IMAGE=ghcr.io/getsentry/symbolicator:nightly
FROM ${SYMBOLICATOR_IMAGE}

COPY config.yml /etc/symbolicator/config.yml

ENV SYMBOLICATOR_CONFIG=/etc/symbolicator/config.yml
