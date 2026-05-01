"""FlowAPI — Analytics routes."""

from fastapi import APIRouter
from app.models.database import get_analytics_summary, get_logs

router = APIRouter()


@router.get("/summary")
async def analytics_summary():
    """Get analytics summary."""
    return get_analytics_summary()


@router.get("/logs")
async def request_logs(api_id: str | None = None, limit: int = 50):
    """Get request logs."""
    logs = get_logs(api_id=api_id, limit=limit)
    return [
        {
            "api_id": l.api_id,
            "method": l.method,
            "path": l.path,
            "status_code": l.status_code,
            "latency_ms": round(l.latency_ms, 1),
            "timestamp": l.timestamp,
        }
        for l in logs
    ]
