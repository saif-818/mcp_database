from __future__ import annotations

from sqlalchemy import text

from .db import get_engine


def ping_db() -> dict[str, str]:
    """Check that the database is reachable."""
    engine = get_engine()
    with engine.connect() as conn:
        conn.execute(text("SELECT 1"))
    return {"status": "ok"}

