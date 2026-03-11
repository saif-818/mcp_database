from __future__ import annotations

import re
from typing import Any

from sqlalchemy import text

from .db import get_engine, get_inspector


_IDENT_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")


def _is_simple_identifier(name: str) -> bool:
    # Conservative: avoids SQL injection for table names.
    return bool(_IDENT_RE.fullmatch(name))


def _require_existing_table(table: str) -> None:
    inspector = get_inspector()
    if table not in set(inspector.get_table_names()):
        raise ValueError(f"Unknown table: {table}")

def query_table(table: str, limit: int = 10) -> list[dict[str, Any]]:
    """Fetch up to `limit` rows from `table`."""
    engine = get_engine()

    if not _is_simple_identifier(table):
        raise ValueError("Invalid table name")
    _require_existing_table(table)

    if limit < 1:
        limit = 1
    if limit > 1000:
        limit = 1000

    query = text(f'SELECT * FROM "{table}" LIMIT :limit')

    with engine.connect() as conn:
        result = conn.execute(query, {"limit": limit})
        return [dict(row._mapping) for row in result]

def run_sql(query: str) -> list[dict[str, Any]]:
    """Run a read-only SQL query (SELECT/WITH only)."""
    # Conservative safety: allow only single-statement SELECT/WITH.
    q = query.strip()
    if not q:
        raise ValueError("Empty query")
    if ";" in q:
        raise ValueError("Multiple statements not allowed")

    head = q.lstrip().split(None, 1)[0].upper()
    if head not in {"SELECT", "WITH"}:
        raise ValueError("Only SELECT queries are allowed")

    engine = get_engine()

    with engine.connect() as conn:
        result = conn.execute(text(query))
        return [dict(row._mapping) for row in result]