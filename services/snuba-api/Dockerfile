ARG SNUBA_IMAGE=ghcr.io/getsentry/snuba:nightly
FROM ${SNUBA_IMAGE}

COPY entrypoint.sh /entrypoint.sh
ENTRYPOINT ["/entrypoint.sh"]
