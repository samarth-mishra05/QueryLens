import psycopg

from backend.app.core.config import settings

def get_connection() -> psycopg.Connection:

    if (
        not settings.POSTGRES_DB
        or not settings.POSTGRES_USER
        or settings.POSTGRES_PASSWORD is None
    ):
        raise ValueError("PostgreSQL configuration is incomplete.")

    return psycopg.connect(
        host = settings.POSTGRES_HOST,
        port = settings.POSTGRES_PORT,
        dbname = settings.POSTGRES_DB,
        user = settings.POSTGRES_USER,
        password = settings.POSTGRES_PASSWORD.get_secret_value(),
        connect_timeout = 5
    )