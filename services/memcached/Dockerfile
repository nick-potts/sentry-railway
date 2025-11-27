FROM memcached:1.6.26-alpine

HEALTHCHECK --interval=20s --timeout=5s --retries=5 CMD echo stats | nc 127.0.0.1 11211 >/dev/null

CMD ["memcached", "-I", "50m"]
