from __future__ import annotations

from .db import get_inspector
from .db import get_engine


def list_tables() -> list[str]:
    """List all tables in the configured database."""
    inspector = get_inspector()
    return inspector.get_table_names()

def get_database_name() -> str:
    """Get the name of the connected database."""
    engine = get_engine()
    return engine.url.database

def describe_table(table_name: str) -> list[dict[str, str]]:
    """Describe columns for a given table."""
    inspector = get_inspector()
    columns = inspector.get_columns(table_name)
    return [{"name": col["name"], "type": str(col["type"])} for col in columns]
