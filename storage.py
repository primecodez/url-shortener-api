from datetime import datetime, timezone
from typing import TypedDict

# Schema matching your future PostgreSQL `urls` table columns
class URLRecord(TypedDict):
    target_url: str
    clicks: int
    created_at: str  # ISO 8601 UTC string (maps cleanly to TIMESTAMPTZ in Postgres)
    expires_at: str|None

# In-memory store: { short_code: URLRecord }
url_store: dict[str, URLRecord] = {
    "aB3x9Q": {
        "target_url": "https://example.com/very/long/url",
        "clicks": 0,
        "created_at": "2026-12-20T10:00:00Z",
    }
}


# --- Repository / Helper Functions ---
# Keep all direct dictionary access inside these functions.
# On Day 8, you only swap out the internals here for SQLAlchemy/asyncpg queries.

def save_url(short_code: str, target_url: str) -> URLRecord:
    record: URLRecord = {
        "target_url": target_url,
        "clicks": 0,
        "created_at": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
    }
    url_store[short_code] = record
    return record


def get_url(short_code: str) -> URLRecord | None:
    return url_store.get(short_code)


def increment_clicks(short_code: str) -> bool:
    record = url_store.get(short_code)
    if not record:
        return False
    record["clicks"] += 1
    return True


def code_exists(short_code: str) -> bool:
    return short_code in url_store