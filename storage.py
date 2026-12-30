from datetime import datetime, timezone
from typing import TypedDict

# Schema matching my future PostgreSQL `urls` table columns
"""
THIS URLrecord is not a normal python class and it doesnt create any object it just 
tells vs code and u how the dictionary should be like and
 what the data type of values be
"""
class URLRecord(TypedDict):
    target_url: str
    clicks: int
    created_at: str  # ISO 8601 UTC string (maps cleanly to TIMESTAMPTZ in Postgres)
    expires_at: str|None

# In-memory store: { short_code: URLRecord }
"""
its a type notattion used in python backend(like fastapi) to tell the user and
VS Code and other developers know the exact shape of the data:
 anything after : is type hint 

 Here
url_store → variable name.

: dict[str, URLRecord] → the type hint. It reads: "This is a dictionary where
 every key is a str (like "aB3x9Q"), and every value matches    . URLRecord blueprint."

= { ... } → the actual dictionary value stored in memory.

"""
url_store: dict[str, URLRecord] = {
    "aB3x9Q": {
        "target_url": "https://example.com/very/long/url",
        "clicks": 0,
        "created_at": "2026-12-20T10:00:00Z",
        "expires_at": None,
    }
}


# --- Repository / Helper Functions ---
# Keep all direct dictionary access inside these functions.
# On Day 8, you only swap out the internals here for SQLAlchemy/asyncpg queries.

"""
Here, the parameters are passed by a caller—most commonly an API route handler (endpoint) in FastAPI
"""

def save_url(short_code: str, target_url: str, expires_at: str|None = None,) -> URLRecord:
    record: URLRecord = {
        "target_url": target_url,
        "clicks": 0,
        "created_at": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "expires_at": expires_at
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