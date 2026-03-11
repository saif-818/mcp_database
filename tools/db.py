from __future__ import annotations

import os
from pathlib import Path

from sqlalchemy import create_engine, inspect
from sqlalchemy.engine import Engine
from dotenv import load_dotenv

# Always load .env from the project root (regardless of current working dir).
_PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(dotenv_path=_PROJECT_ROOT / ".env")

# 2. Retrieve the URL. 
# We remove the hardcoded string to ensure we only use the environment's value.
DATABASE_URL = os.getenv("DATABASE_URL")

# 3. Optional: Add a safety check
if not DATABASE_URL:
    raise ValueError("DATABASE_URL is not set in the environment or .env file!")

_engine: Engine | None = None


def get_engine() -> Engine:
    global _engine
    if _engine is None:
        _engine = create_engine(DATABASE_URL, pool_pre_ping=True, future=True)
    return _engine

def get_inspector():
    return inspect(get_engine())
