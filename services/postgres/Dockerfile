FROM postgres:14.19-bookworm

HEALTHCHECK --interval=10s --timeout=5s --retries=5 CMD-SHELL pg_isready -U "${POSTGRES_USER:-postgres}" || exit 1
