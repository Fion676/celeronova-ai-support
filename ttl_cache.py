"""SQLite + in-memory server-side TTL cache for device & diagnostic lookups."""

from __future__ import annotations

import json
import sqlite3
import threading
import time
from pathlib import Path
from typing import Any, Optional

CACHE_DB_PATH = Path(__file__).resolve().parent / "data" / "spec_cache.db"

TTL_QUERY_S = 24 * 3600           # 24h for normalized diagnostic queries
TTL_PUBLIC_S = 14 * 24 * 3600     # 14d for Wikimedia, Repair Wiki, EPREL

_LOCK = threading.Lock()
_MEM: dict[str, tuple[float, Any]] = {}


def _conn() -> sqlite3.Connection:
    CACHE_DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(str(CACHE_DB_PATH), timeout=5.0)
    con.execute(
        "CREATE TABLE IF NOT EXISTS ttl_cache ("
        "key TEXT PRIMARY KEY, value_json TEXT NOT NULL, expires_at REAL NOT NULL)"
    )
    return con


def normalize_cache_key(prefix: str, text: str) -> str:
    clean = " ".join((text or "").lower().strip().split())
    return f"{prefix}:{clean}"


def cache_get(key: str) -> Optional[Any]:
    now = time.time()
    with _LOCK:
        hit = _MEM.get(key)
        if hit and hit[0] > now:
            return hit[1]
        if hit:
            _MEM.pop(key, None)
        try:
            with _conn() as con:
                row = con.execute(
                    "SELECT value_json, expires_at FROM ttl_cache WHERE key = ?",
                    (key,),
                ).fetchone()
                if not row:
                    return None
                if float(row[1]) <= now:
                    con.execute("DELETE FROM ttl_cache WHERE key = ?", (key,))
                    return None
                val = json.loads(row[0])
                _MEM[key] = (float(row[1]), val)
                return val
        except Exception:
            return None


def cache_set(key: str, value: Any, ttl_seconds: int = TTL_PUBLIC_S) -> None:
    if ttl_seconds <= 0:
        return
    exp = time.time() + ttl_seconds
    payload = json.dumps(value, ensure_ascii=False)
    with _LOCK:
        _MEM[key] = (exp, value)
        try:
            with _conn() as con:
                con.execute(
                    "INSERT INTO ttl_cache (key, value_json, expires_at) VALUES (?, ?, ?) "
                    "ON CONFLICT(key) DO UPDATE SET value_json=excluded.value_json, expires_at=excluded.expires_at",
                    (key, payload, exp),
                )
        except Exception:
            pass
