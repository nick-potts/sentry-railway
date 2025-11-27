FROM confluentinc/cp-kafka:7.6.6

RUN apt-get update && apt-get install -y --no-install-recommends netcat-openbsd && rm -rf /var/lib/apt/lists/*

COPY entrypoint.sh /entrypoint.sh

HEALTHCHECK --interval=20s --timeout=5s --retries=10 CMD nc -z localhost 9092

ENTRYPOINT ["/entrypoint.sh"]
