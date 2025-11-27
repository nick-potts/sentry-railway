FROM redis:6.2.20-alpine

COPY redis.conf /usr/local/etc/redis/redis.conf

HEALTHCHECK --interval=15s --timeout=5s --retries=5 CMD-SHELL redis-cli ping | grep PONG

CMD ["redis-server", "/usr/local/etc/redis/redis.conf"]
