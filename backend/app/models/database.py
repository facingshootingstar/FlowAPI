"""FlowAPI — In-memory data store (demo; replace with real DB in production)."""

from __future__ import annotations
import hashlib
import secrets
import time
from dataclasses import dataclass, field
from typing import Any


@dataclass
class APIEndpoint:
    id: str
    name: str
    description: str
    method: str  # GET, POST, etc.
    path: str
    response_schema: dict[str, Any]
    rate_limit: int = 100  # per minute
    owner: str = "demo"
    created_at: float = field(default_factory=time.time)
    is_active: bool = True
    category: str = "general"
    version: str = "v1"


@dataclass
class APIKey:
    key: str
    name: str
    owner: str
    api_ids: list[str] = field(default_factory=list)
    rate_limit: int = 100
    created_at: float = field(default_factory=time.time)
    is_active: bool = True
    usage_count: int = 0
    tier: str = "free"  # free, pro, enterprise


@dataclass
class RequestLog:
    api_id: str
    api_key: str
    method: str
    path: str
    status_code: int
    latency_ms: float
    timestamp: float = field(default_factory=time.time)
    ip_address: str = "127.0.0.1"


# ─── In-Memory Store ───

_apis: dict[str, APIEndpoint] = {}
_keys: dict[str, APIKey] = {}
_logs: list[RequestLog] = []


def _seed_data():
    """Seed demo data."""
    demo_apis = [
        APIEndpoint(
            id="weather-v1", name="Weather API", description="Get current weather data for any city worldwide",
            method="GET", path="/weather/{city}", category="data",
            response_schema={"city": "string", "temp_c": "number", "condition": "string", "humidity": "number"},
        ),
        APIEndpoint(
            id="translate-v1", name="Translation API", description="Translate text between 50+ languages using AI",
            method="POST", path="/translate", category="ai", rate_limit=50,
            response_schema={"translated_text": "string", "source_lang": "string", "target_lang": "string"},
        ),
        APIEndpoint(
            id="sentiment-v1", name="Sentiment Analysis", description="Analyze text sentiment (positive/negative/neutral)",
            method="POST", path="/sentiment", category="ai", rate_limit=200,
            response_schema={"sentiment": "string", "confidence": "number", "scores": "object"},
        ),
        APIEndpoint(
            id="qrcode-v1", name="QR Code Generator", description="Generate QR codes from text or URLs",
            method="GET", path="/qr/{text}", category="utility", rate_limit=500,
            response_schema={"image_url": "string", "format": "string"},
        ),
        APIEndpoint(
            id="jokes-v1", name="Random Jokes", description="Get random programming and general jokes",
            method="GET", path="/jokes/random", category="fun", rate_limit=1000,
            response_schema={"joke": "string", "category": "string", "id": "number"},
        ),
    ]
    for api in demo_apis:
        _apis[api.id] = api

    demo_key = APIKey(
        key="fk_demo_" + secrets.token_hex(16),
        name="Demo Key", owner="demo",
        api_ids=[a.id for a in demo_apis],
        tier="pro",
    )
    _keys[demo_key.key] = demo_key

    # Seed some logs
    import random
    for _ in range(50):
        api = random.choice(demo_apis)
        _logs.append(RequestLog(
            api_id=api.id, api_key=demo_key.key, method=api.method, path=api.path,
            status_code=random.choice([200, 200, 200, 200, 429, 500]),
            latency_ms=random.uniform(10, 500),
            timestamp=time.time() - random.uniform(0, 86400),
        ))


_seed_data()


# ─── CRUD Functions ───

def get_all_apis() -> list[APIEndpoint]:
    return list(_apis.values())

def get_api(api_id: str) -> APIEndpoint | None:
    return _apis.get(api_id)

def create_api(api: APIEndpoint) -> APIEndpoint:
    _apis[api.id] = api
    return api

def delete_api(api_id: str) -> bool:
    return _apis.pop(api_id, None) is not None

def get_all_keys() -> list[APIKey]:
    return list(_keys.values())

def create_key(name: str, tier: str = "free") -> APIKey:
    key = APIKey(
        key="fk_" + secrets.token_hex(16),
        name=name, owner="demo", tier=tier,
    )
    _keys[key.key] = key
    return key

def revoke_key(key_str: str) -> bool:
    if key_str in _keys:
        _keys[key_str].is_active = False
        return True
    return False

def get_logs(api_id: str | None = None, limit: int = 100) -> list[RequestLog]:
    filtered = _logs if api_id is None else [l for l in _logs if l.api_id == api_id]
    return sorted(filtered, key=lambda l: l.timestamp, reverse=True)[:limit]

def get_analytics_summary() -> dict:
    total_requests = len(_logs)
    success = sum(1 for l in _logs if l.status_code == 200)
    errors = sum(1 for l in _logs if l.status_code >= 400)
    avg_latency = sum(l.latency_ms for l in _logs) / max(total_requests, 1)

    by_api: dict[str, int] = {}
    for l in _logs:
        by_api[l.api_id] = by_api.get(l.api_id, 0) + 1

    return {
        "total_requests": total_requests,
        "success_rate": round(success / max(total_requests, 1) * 100, 1),
        "error_count": errors,
        "avg_latency_ms": round(avg_latency, 1),
        "requests_by_api": by_api,
        "total_apis": len(_apis),
        "total_keys": len(_keys),
    }
