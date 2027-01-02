"""Pure-Python in-memory + JSON file TTL cache (zero native sqlite3 dependency).

Works identically on Cloud Run slim python313 images (where libsqlite3.so.0 is absent)
and local dev machines. Keeps a lightweight JSON persistence file for cross-restart reuse.
"""

from __future__ import annotations

import json
import threading
import time
from pathlib import Path
from typing import Any, Optional

CACHE_DB_PATH = Path(__file__).resolve().parent / "data" / "spec_cache.json"

TTL_QUERY_S = 24 * 3600           # 24h for normalized diagnostic queries
TTL_PUBLIC_S = 14 * 24 * 3600     # 14d for Wikimedia, Repair Wiki, EPREL, SoftwareIntel
SW_INTEL_PREFIX = "sw_intel_v87"
QUERY_CACHE_VER = "v871"

_LOCK = threading.Lock()
_MEM: dict[str, tuple[float, Any]] = {}
_LOADED_PATH: Optional[str] = None


def normalize_cache_key(prefix: str, text: str) -> str:
    clean = " ".join((text or "").lower().strip().split())
    return f"{prefix}:{clean}"


def _load_disk_locked() -> dict[str, list[Any]]:
    path = Path(CACHE_DB_PATH)
    if not path.exists():
        return {}
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
        return raw if isinstance(raw, dict) else {}
    except Exception:
        return {}


def _save_disk_locked(data: dict[str, list[Any]]) -> None:
    try:
        path = Path(CACHE_DB_PATH)
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(".tmp")
        tmp.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        tmp.replace(path)
    except Exception:
        pass


def cache_get(key: str) -> Optional[Any]:
    global _LOADED_PATH
    now = time.time()
    with _LOCK:
        hit = _MEM.get(key)
        if hit and hit[0] > now:
            return hit[1]
        if hit:
            _MEM.pop(key, None)

        path_str = str(CACHE_DB_PATH)
        disk = _load_disk_locked()
        _LOADED_PATH = path_str
        entry = disk.get(key)
        if not isinstance(entry, list) or len(entry) != 2:
            return None
        exp, val = float(entry[0]), entry[1]
        if exp <= now:
            disk.pop(key, None)
            _save_disk_locked(disk)
            return None
        _MEM[key] = (exp, val)
        return val


def cache_set(key: str, value: Any, ttl_seconds: int = TTL_PUBLIC_S) -> None:
    if ttl_seconds <= 0:
        return
    exp = time.time() + ttl_seconds
    with _LOCK:
        _MEM[key] = (exp, value)
        now = time.time()
        disk = {
            k: v for k, v in _load_disk_locked().items()
            if isinstance(v, list) and len(v) == 2 and float(v[0]) > now
        }
        disk[key] = [exp, value]
        _save_disk_locked(disk)
