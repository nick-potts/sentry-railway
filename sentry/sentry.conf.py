import os

from sentry.conf.server import *  # NOQA


def env_or(name: str, default=None):
    return os.environ.get(name, default)


def private_host(service: str, port=None):
    """
    Build an address that prefers Railway's private domain.
    """
    domain = env_or("RAILWAY_PRIVATE_DOMAIN")
    host = f"{service}.{domain}" if domain else service
    return f"{host}:{port}" if port else host


#############
# Database  #
#############

DATABASES = {
    "default": {
        "ENGINE": "sentry.db.postgres",
        "NAME": env_or("POSTGRES_DB", "postgres"),
        "USER": env_or("POSTGRES_USER", "postgres"),
        "PASSWORD": env_or("POSTGRES_PASSWORD", ""),
        "HOST": env_or("POSTGRES_HOST", private_host("postgres")),
        "PORT": env_or("POSTGRES_PORT", "5432"),
    }
}

###########
# General #
###########

SENTRY_SINGLE_ORGANIZATION = True
SENTRY_OPTIONS["system.secret-key"] = env("SENTRY_SECRET_KEY", "")
SENTRY_OPTIONS["system.event-retention-days"] = int(
    env_or("SENTRY_EVENT_RETENTION_DAYS", "90")
)

internal_url = env_or(
    "SENTRY_INTERNAL_URL",
    f"http://{private_host('sentry-web', env_or('SENTRY_WEB_PORT', '9000'))}",
)
SENTRY_OPTIONS["system.internal-url-prefix"] = internal_url.rstrip("/")

public_url = env_or(
    "SENTRY_PUBLIC_URL",
    internal_url.replace("http://", "https://", 1),
)
SENTRY_OPTIONS["system.url-prefix"] = public_url.rstrip("/")

SENTRY_WEB_HOST = "0.0.0.0"
SENTRY_WEB_PORT = int(env_or("SENTRY_WEB_PORT", "9000"))
SENTRY_WEB_OPTIONS["http"] = f"{SENTRY_WEB_HOST}:{SENTRY_WEB_PORT}"

#########
# Redis #
#########

redis_host = env_or("REDIS_HOST", private_host("redis"))
redis_port = env_or("REDIS_PORT", "6379")
SENTRY_OPTIONS["redis.clusters"] = {
    "default": {"hosts": {0: {"host": redis_host, "port": redis_port, "db": "0"}}}
}
SENTRY_CACHE = "sentry.cache.redis.RedisCache"
BROKER_URL = f"redis://{redis_host}:{redis_port}/0"
SENTRY_RATELIMITER = "sentry.ratelimits.redis.RedisRateLimiter"
SENTRY_BUFFER = "sentry.buffer.redis.RedisBuffer"
SENTRY_QUOTAS = "sentry.quotas.redis.RedisQuota"
SENTRY_TSDB = "sentry.tsdb.redissnuba.RedisSnubaTSDB"

#############
# Memcached #
#############

memcached_host = env_or("MEMCACHED_HOST", private_host("memcached"))
memcached_port = env_or("MEMCACHED_PORT", "11211")
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.memcached.PyMemcacheCache",
        "LOCATION": [f"{memcached_host}:{memcached_port}"],
        "TIMEOUT": 3600,
        "OPTIONS": {"ignore_exc": True},
    }
}

#########
# Kafka #
#########

kafka_bootstrap = env_or(
    "KAFKA_BOOTSTRAP_SERVERS", f"{private_host('kafka')}:{env_or('KAFKA_PORT', '9092')}"
)
DEFAULT_KAFKA_OPTIONS = {
    "bootstrap.servers": kafka_bootstrap,
    "message.max.bytes": 50000000,
    "socket.timeout.ms": 1000,
}
SENTRY_EVENTSTREAM = "sentry.eventstream.kafka.KafkaEventStream"
SENTRY_EVENTSTREAM_OPTIONS = {"producer_configuration": DEFAULT_KAFKA_OPTIONS}
KAFKA_CLUSTERS["default"] = DEFAULT_KAFKA_OPTIONS

###########
# Snuba   #
###########

# Snuba API and consumers live behind Railway private networking.
snuba_api_url = env_or(
    "SNUBA_API_URL", f"http://{private_host('snuba-api', '1218')}"
)
SENTRY_OPTIONS["snuba.api.url"] = snuba_api_url
os.environ.setdefault("SNUBA", snuba_api_url)

##############
# Filestores #
##############

s3_endpoint = env_or("S3_ENDPOINT", "")
s3_region = env_or("S3_REGION", "us-east-1")
s3_access_key = env_or("S3_ACCESS_KEY", "")
s3_secret_key = env_or("S3_SECRET_KEY", "")
filestore_bucket = env_or("S3_FILESTORE_BUCKET", env_or("S3_BUCKET", "sentry-filestore"))
nodestore_bucket = env_or("S3_NODESTORE_BUCKET", env_or("S3_BUCKET", "sentry-nodestore"))

SENTRY_OPTIONS["filestore.backend"] = "s3"
SENTRY_OPTIONS["filestore.options"] = {
    "access_key": s3_access_key,
    "secret_key": s3_secret_key,
    "bucket_name": filestore_bucket,
    "region_name": s3_region,
    "endpoint_url": s3_endpoint,
}

SENTRY_NODESTORE = "sentry_nodestore_s3.S3PassthroughDjangoNodeStorage"
SENTRY_NODESTORE_OPTIONS = {
    "compression": True,
    "endpoint_url": s3_endpoint,
    "bucket_path": env_or("S3_NODESTORE_PREFIX", "nodestore"),
    "bucket_name": nodestore_bucket,
    "region_name": s3_region,
    "aws_access_key_id": s3_access_key,
    "aws_secret_access_key": s3_secret_key,
}

#############
# Services  #
#############

SYMBOLICATOR_ENABLED = True
SENTRY_OPTIONS["symbolicator.enabled"] = True
SENTRY_OPTIONS["symbolicator.options"] = {
    "url": env_or(
        "SYMBOLICATOR_URL", f"http://{private_host('symbolicator', '3021')}"
    )
}

########
# Mail #
########

SENTRY_OPTIONS["mail.list-namespace"] = env("SENTRY_MAIL_HOST", "localhost")
SENTRY_OPTIONS["mail.from"] = f"sentry@{SENTRY_OPTIONS['mail.list-namespace']}"

################
# Misc Options #
################

GEOIP_PATH_MMDB = "/geoip/GeoLite2-City.mmdb"

# Enable common features that are expected in self-hosted installs.
SENTRY_FEATURES.update(
    {
        feature: True
        for feature in (
            "organizations:discover",
            "organizations:global-views",
            "organizations:dashboards-mep",
            "organizations:dashboards-rh-widget",
            "organizations:dashboards-edit",
            "organizations:performance-view",
            "organizations:session-replay",
            "organizations:profiling",
            "organizations:monitors",
        )
    }
)
