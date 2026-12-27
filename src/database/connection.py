
import sqlite3

from src.core.config import settings


def get_connection() -> sqlite3.Connection:
    """Create and return a database connection."""

    settings.DATABASE_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    connection = sqlite3.connect(settings.DATABASE_PATH)
    connection.row_factory = sqlite3.Row

    return connection
